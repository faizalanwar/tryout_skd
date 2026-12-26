# SKD CPNS 2026 - CAT Tryout

Aplikasi tryout dan belajar SKD CPNS 2026 offline untuk Android (React, TypeScript, Tailwind CSS, Capacitor 6, SQLite). Bisa dipakai langsung di HP tanpa internet, atau dibuka lewat browser laptop dalam satu jaringan Wi-Fi/hotspot memakai server lokal bawaan di aplikasi.

## Tampilan

<p align="center">
  <img src="docs/screenshots/app-home.png" alt="Beranda aplikasi Android" width="260" />
  &nbsp;&nbsp;
  <img src="docs/screenshots/app-more.png" alt="Menu Lainnya dan server CBT LAN" width="260" />
</p>

Mode CBT lewat browser laptop (1 Wi-Fi / hotspot HP, port `8088`):

![Mode CBT browser laptop](docs/screenshots/cbt-desktop.png)

## Fitur

- **30 paket tryout (3.300 soal)** — 900 TWK, 1.050 TIU, dan 1.350 TKP (110 soal/paket, durasi 100 menit, bank soal `v2026.2.0`).
- **Gambar soal lokal (SVG)** — 1.680 SVG figural dan 35 SVG diagram numerik tersimpan di aplikasi, bisa di-zoom, tetap di atas latar putih saat mode gelap aktif.
- **Simulasi CAT** — satu soal per layar, timer berbasis timestamp (`deadline_at`) yang tetap jalan saat aplikasi diminimalkan, autosave ke SQLite, tanda ragu-ragu, navigasi nomor, dan auto-submit saat waktu habis.
- **Pembahasan dan filter hasil** — filter `Semua`, `Benar` (termasuk skor 5 untuk TKP), `Salah / Kurang Optimal`, `Kosong`, `TWK`, `TIU`, dan `TKP`.
- **Mode browser laptop (LAN CBT)** — aktifkan dari **Lainnya -> Buka di Browser Laptop -> Mulai**, lalu buka alamat IP Wi-Fi/hotspot HP (default port `8088`) di browser laptop. Ada shortcut keyboard (`A`-`E`, panah kiri/kanan, `R` untuk ragu), mode gelap, dan pembahasan setelah selesai.
- **Jalur passing grade** — Umum, Cum Laude, Diaspora, Penyandang Disabilitas, dan Putra/Putri Papua (konfigurasi terpisah di `src/config/regulation.ts`).
- **Mode belajar, bookmark, dan bank soal** — filter kategori/kompetensi/status, pencarian soal, 90 flashcard (30 TWK, 30 TIU, 30 TKP), serta target harian.
- **Riwayat dan analisis SQLite lokal** — hasil tryout bersifat immutable, grafik skor/akurasi, dan ekspor laporan PDF offline (`jsPDF`).
- **Backup dan restore JSON** — validasi skema dan checksum, plus snapshot otomatis sebelum restore.
- **Mode gelap dan mode Smart TV (remote)** — bisa dinyalakan dari menu **Lainnya**.

## Struktur Folder

```
tryout_skd/
├── android/          Proyek Android (Capacitor 6 + plugin LanServerPlugin.java)
├── docs/             Catatan regulasi, validasi bank soal, panduan install, screenshot
├── public/
│   ├── assets/       1.680 SVG figural + 35 SVG diagram numerik
│   ├── bank/         manifest.json, flashcards.json, tryout-01.json..tryout-30.json
│   ├── cbt.html      Halaman CBT standalone untuk browser laptop
│   └── wasm/         sql-wasm.wasm untuk preview di browser
├── scripts/          Script penyusunan bank soal, validasi, dan self-test
└── src/
    ├── components/   Layout, QuestionView, ContentRenderer, ImageZoomModal, StatCard
    ├── config/       regulation.ts, appInfo.ts
    ├── db/           schema.ts, migrations.ts, sqliteService.ts, repositories.ts
    ├── pages/        Halaman aplikasi (Home, Tryout, Exam, Result, Learn, More, dll.)
    ├── services/     bankLoader, scoring, timer, backup, pdfExport, lanServer, theme, tv
    └── types/        Definisi tipe TypeScript
```

## Menjalankan dan Build

```powershell
# Install dependensi
npm install

# Jalankan versi web lokal
npm run dev

# Cek logika inti, offline audit, dan integritas bank soal
node scripts/test_core_logic.mjs

# Build APK debug Android
$env:JAVA_HOME = 'C:\Program Files\Java\jdk-17'
$env:ANDROID_HOME = 'D:\AndroidSdk'
$env:ANDROID_SDK_ROOT = 'D:\AndroidSdk'
npm run build
npx cap sync android
cd android
.\gradlew.bat assembleDebug
```

Hasil build APK: `android/app/build/outputs/apk/debug/app-debug.apk`.

Install ke HP via ADB:

```powershell
D:\AndroidSdk\platform-tools\adb.exe install -r android\app\build\outputs\apk\debug\app-debug.apk
```

## Catatan

- Tidak ada API eksternal, CDN, atau login. Izin `INTERNET` dan `ACCESS_NETWORK_STATE` di `AndroidManifest.xml` dipakai untuk menjalankan server HTTP lokal (LAN CBT) dari HP.
- Mode browser laptop saat ini bersifat read-only: nilai dan pembahasan tampil di browser, belum disinkronkan balik ke riwayat SQLite di HP.
- Parameter ambang batas di `src/config/regulation.ts` mengacu pada sumber publik sekunder KepmenPANRB No. 674/2026 karena tautan dokumen resmi sebelumnya tidak bisa diakses.
