package id.skdcpns2026.cat;

import android.content.res.AssetManager;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;
import com.getcapacitor.JSArray;
import com.getcapacitor.JSObject;
import java.io.BufferedInputStream;
import java.io.BufferedOutputStream;
import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.Inet4Address;
import java.net.InetAddress;
import java.net.NetworkInterface;
import java.net.ServerSocket;
import java.net.Socket;
import java.net.URLDecoder;
import java.nio.charset.StandardCharsets;
import java.util.Collections;
import java.util.Enumeration;
import java.util.HashMap;
import java.util.Map;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

@CapacitorPlugin(name = "LanServer")
public class LanServerPlugin extends Plugin {
    private static final int DEFAULT_PORT = 8088;
    private static final String ASSET_ROOT = "public";
    private ServerSocket serverSocket;
    private volatile boolean running = false;
    private int currentPort = DEFAULT_PORT;
    private ExecutorService executor;

    private static final Map<String, String> MIME = new HashMap<>();
    static {
        MIME.put(".html", "text/html; charset=utf-8");
        MIME.put(".htm", "text/html; charset=utf-8");
        MIME.put(".js", "application/javascript; charset=utf-8");
        MIME.put(".mjs", "application/javascript; charset=utf-8");
        MIME.put(".css", "text/css; charset=utf-8");
        MIME.put(".json", "application/json; charset=utf-8");
        MIME.put(".svg", "image/svg+xml");
        MIME.put(".png", "image/png");
        MIME.put(".jpg", "image/jpeg");
        MIME.put(".jpeg", "image/jpeg");
        MIME.put(".webp", "image/webp");
        MIME.put(".ico", "image/x-icon");
        MIME.put(".wasm", "application/wasm");
        MIME.put(".txt", "text/plain; charset=utf-8");
    }

    @PluginMethod
    public void start(PluginCall call) {
        if (running) {
            call.resolve(buildStatus());
            return;
        }
        int requestedPort = call.getInt("port", DEFAULT_PORT);
        try {
            ServerSocket sock = null;
            for (int p = requestedPort; p < requestedPort + 20; p++) {
                try {
                    sock = new ServerSocket(p, 32, InetAddress.getByName("0.0.0.0"));
                    currentPort = p;
                    break;
                } catch (IOException ignored) {
                }
            }
            if (sock == null) {
                call.reject("Tidak ada port kosong di rentang " + requestedPort + "-" + (requestedPort + 19));
                return;
            }
            serverSocket = sock;
            running = true;
            executor = Executors.newCachedThreadPool();
            final ServerSocket activeSocket = sock;
            executor.execute(() -> {
                while (running && !activeSocket.isClosed()) {
                    try {
                        Socket client = activeSocket.accept();
                        executor.execute(() -> handleClient(client));
                    } catch (IOException e) {
                        if (running) break;
                    }
                }
            });
            call.resolve(buildStatus());
        } catch (Exception e) {
            call.reject("Gagal menjalankan server LAN: " + e.getMessage());
        }
    }

    @PluginMethod
    public void stop(PluginCall call) {
        stopInternal();
        call.resolve(buildStatus());
    }

    @PluginMethod
    public void status(PluginCall call) {
        call.resolve(buildStatus());
    }

    @Override
    protected void handleOnDestroy() {
        stopInternal();
        super.handleOnDestroy();
    }

    private void stopInternal() {
        running = false;
        if (serverSocket != null) {
            try {
                serverSocket.close();
            } catch (IOException ignored) {
            }
            serverSocket = null;
        }
        if (executor != null) {
            executor.shutdownNow();
            executor = null;
        }
    }

    private JSObject buildStatus() {
        JSObject res = new JSObject();
        res.put("running", running);
        res.put("port", currentPort);
        JSArray urls = new JSArray();
        JSArray fallbackUrls = new JSArray();
        try {
            Enumeration<NetworkInterface> ifaces = NetworkInterface.getNetworkInterfaces();
            for (NetworkInterface nif : Collections.list(ifaces)) {
                if (!nif.isUp() || nif.isLoopback()) continue;
                String name = nif.getName().toLowerCase();
                boolean isLan = name.startsWith("wlan") || name.startsWith("ap")
                    || name.startsWith("swlan") || name.startsWith("softap")
                    || name.startsWith("eth") || name.startsWith("rndis")
                    || name.startsWith("usb");
                boolean isCell = name.startsWith("ccmni") || name.startsWith("rmnet")
                    || name.startsWith("pdp") || name.startsWith("wwan");
                for (InetAddress addr : Collections.list(nif.getInetAddresses())) {
                    if (addr instanceof Inet4Address && !addr.isLoopbackAddress()) {
                        String url = "http://" + addr.getHostAddress() + ":" + currentPort;
                        if (isLan) {
                            urls.put(url);
                        } else if (!isCell) {
                            fallbackUrls.put(url);
                        }
                    }
                }
            }
            for (int i = 0; i < fallbackUrls.length(); i++) {
                urls.put(fallbackUrls.get(i));
            }
        } catch (Exception ignored) {
        }
        res.put("urls", urls);
        return res;
    }

    private void handleClient(Socket socket) {
        try (Socket s = socket;
             InputStream in = new BufferedInputStream(s.getInputStream());
             OutputStream out = new BufferedOutputStream(s.getOutputStream())) {
            s.setSoTimeout(8000);
            ByteArrayOutputStream lineBuf = new ByteArrayOutputStream();
            int b;
            while ((b = in.read()) != -1) {
                if (b == '\n') break;
                if (b != '\r') lineBuf.write(b);
                if (lineBuf.size() > 8192) return;
            }
            String requestLine = lineBuf.toString(StandardCharsets.UTF_8.name());
            if (requestLine.isEmpty()) return;

            // Drain headers
            int prev = 0;
            int headerBytes = 0;
            while ((b = in.read()) != -1) {
                headerBytes++;
                if (headerBytes > 32768) return;
                if (prev == '\n' && b == '\n') break;
                if (b != '\r') prev = b;
            }

            String[] parts = requestLine.split(" ");
            if (parts.length < 2) {
                sendText(out, 400, "Bad Request", "Bad Request");
                return;
            }
            String method = parts[0].toUpperCase();
            if (!method.equals("GET") && !method.equals("HEAD")) {
                sendText(out, 405, "Method Not Allowed", "Method Not Allowed");
                return;
            }

            String rawPath = parts[1];
            int qIdx = rawPath.indexOf('?');
            if (qIdx >= 0) rawPath = rawPath.substring(0, qIdx);
            rawPath = URLDecoder.decode(rawPath, "UTF-8");

            // Block path traversal
            if (rawPath.contains("..") || rawPath.contains("\\")) {
                sendText(out, 403, "Forbidden", "Forbidden");
                return;
            }

            if (rawPath.equals("/") || rawPath.isEmpty()) {
                rawPath = "/cbt.html";
            }

            String assetPath = ASSET_ROOT + (rawPath.startsWith("/") ? rawPath : "/" + rawPath);
            AssetManager am = getContext().getAssets();
            InputStream assetStream = null;
            try {
                assetStream = am.open(assetPath);
            } catch (IOException notFound) {
                sendText(out, 404, "Not Found", "File not found: " + rawPath);
                return;
            }

            try (InputStream is = assetStream) {
                ByteArrayOutputStream content = new ByteArrayOutputStream();
                byte[] buf = new byte[16384];
                int n;
                while ((n = is.read(buf)) != -1) {
                    content.write(buf, 0, n);
                }
                byte[] data = content.toByteArray();
                String mime = guessMime(rawPath);
                String headers = "HTTP/1.1 200 OK\r\n"
                    + "Content-Type: " + mime + "\r\n"
                    + "Content-Length: " + data.length + "\r\n"
                    + "Cache-Control: no-store\r\n"
                    + "Connection: close\r\n\r\n";
                out.write(headers.getBytes(StandardCharsets.UTF_8));
                if (!method.equals("HEAD")) {
                    out.write(data);
                }
                out.flush();
            }
        } catch (Exception ignored) {
        }
    }

    private void sendText(OutputStream out, int code, String reason, String body) throws IOException {
        byte[] bytes = body.getBytes(StandardCharsets.UTF_8);
        String headers = "HTTP/1.1 " + code + " " + reason + "\r\n"
            + "Content-Type: text/plain; charset=utf-8\r\n"
            + "Content-Length: " + bytes.length + "\r\n"
            + "Connection: close\r\n\r\n";
        out.write(headers.getBytes(StandardCharsets.UTF_8));
        out.write(bytes);
        out.flush();
    }

    private String guessMime(String path) {
        int dot = path.lastIndexOf('.');
        if (dot >= 0) {
            String ext = path.substring(dot).toLowerCase();
            String m = MIME.get(ext);
            if (m != null) return m;
        }
        return "application/octet-stream";
    }
}
