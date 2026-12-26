import React, { useEffect, useState } from 'react';
import {
  BarChart3,
  ChevronRight,
  Clock,
  Copy,
  Database,
  Layers,
  Moon,
  Settings,
  ShieldCheck,
  Sun,
  Target,
  Tv,
  Wifi,
} from 'lucide-react';
import { NavRoute } from '../components/Layout';
import {
  getLanServerStatus,
  LanServerStatus,
  startLanServer,
  stopLanServer,
} from '../services/lanServer';
import { getThemeMode, resolveIsDark, setThemeMode, subscribeTheme } from '../services/theme';
import { isTvDevice, setTvModeOverride } from '../services/tv';

interface MorePageProps {
  onNavigate: (route: NavRoute) => void;
}

const ITEMS: {
  id: NavRoute;
  label: string;
  desc: string;
  icon: React.ComponentType<{ className?: string }>;
}[] = [
  { id: 'history', label: 'Riwayat', desc: 'Hasil tryout & review pembahasan', icon: Clock },
  { id: 'analytics', label: 'Analisis', desc: 'Grafik skor & akurasi per kompetensi', icon: BarChart3 },
  { id: 'flashcards', label: 'Flashcard', desc: 'Kisi-kisi cepat TWK, TIU, dan TKP', icon: Layers },
  { id: 'bank', label: 'Bank Soal', desc: 'Filter 3.300 soal & lihat kunci langsung', icon: Database },
  { id: 'goals', label: 'Target Harian', desc: 'Atur target soal, durasi, & flashcard', icon: Target },
  { id: 'settings', label: 'Pengaturan', desc: 'Backup, restore, & info regulasi', icon: Settings },
];

export const MorePage: React.FC<MorePageProps> = ({ onNavigate }) => {
  const [isDark, setIsDark] = useState(() => resolveIsDark(getThemeMode()));
  const [tvMode, setTvMode] = useState(() => isTvDevice());
  const [lanStatus, setLanStatus] = useState<LanServerStatus>({
    running: false,
    port: 8088,
    urls: [],
  });
  const [lanBusy, setLanBusy] = useState(false);
  const [lanMsg, setLanMsg] = useState<{ type: 'ok' | 'err'; text: string } | null>(null);

  useEffect(() => {
    const unsub = subscribeTheme((_m, d) => setIsDark(d));
    getLanServerStatus()
      .then((s) => setLanStatus(s))
      .catch(() => {});
    return unsub;
  }, []);

  const handleToggleLan = async () => {
    if (lanBusy) return;
    setLanBusy(true);
    setLanMsg(null);
    try {
      const next = lanStatus.running ? await stopLanServer() : await startLanServer(8088);
      setLanStatus(next);
      setLanMsg({
        type: 'ok',
        text: next.running
          ? 'Server aktif. Buka alamat di browser laptop (1 Wi-Fi / hotspot HP).'
          : 'Server dimatikan.',
      });
    } catch (e) {
      setLanMsg({
        type: 'err',
        text: 'Hanya tersedia di aplikasi Android (APK): ' + (e instanceof Error ? e.message : String(e)),
      });
    } finally {
      setLanBusy(false);
    }
  };

  const handleCopyUrl = async (url: string) => {
    try {
      await navigator.clipboard.writeText(url);
      setLanMsg({ type: 'ok', text: `Alamat disalin: ${url}` });
    } catch {
      setLanMsg({ type: 'ok', text: `Ketik di browser laptop: ${url}` });
    }
  };

  return (
    <div className="space-y-4">
      <div>
        <h1 className="text-[22px] font-semibold tracking-tight text-md-on-surface leading-tight">
          Lainnya
        </h1>
        <p className="mt-1 text-sm text-md-on-surface-variant">
          Menu tambahan belajar dan pengaturan aplikasi.
        </p>
      </div>

      {/* Buka di Browser Laptop (Mode CBT LAN) */}
      <div className="rounded-2xl border border-md-outline-variant/70 bg-md-surface-container-lowest p-4 shadow-soft space-y-3">
        <div className="flex items-center gap-3">
          <Wifi className="h-5 w-5 shrink-0 text-md-primary" />
          <div className="min-w-0 flex-1">
            <div className="flex items-center gap-2">
              <span className="text-sm font-medium text-md-on-surface">
                Buka di Browser Laptop
              </span>
              <span
                className={`rounded-full px-2 py-0.5 text-[10px] font-semibold ${
                  lanStatus.running
                    ? 'bg-emerald-100 text-emerald-800'
                    : 'bg-md-surface-container text-md-on-surface-variant'
                }`}
              >
                {lanStatus.running ? 'Aktif' : 'Mati'}
              </span>
            </div>
            <div className="text-xs text-md-on-surface-variant">
              Ujian mode CBT langsung lewat Wi-Fi / hotspot HP
            </div>
          </div>
          <button
            type="button"
            disabled={lanBusy}
            onClick={() => void handleToggleLan()}
            className={`md-state shrink-0 rounded-full px-3.5 py-2 text-xs font-semibold disabled:opacity-50 ${
              lanStatus.running
                ? 'border border-rose-300 bg-rose-50 text-rose-800'
                : 'bg-md-primary text-md-on-primary'
            }`}
          >
            {lanStatus.running ? 'Matikan' : 'Mulai'}
          </button>
        </div>

        {lanStatus.running && (
          <div className="space-y-1.5">
            {lanStatus.urls.length === 0 ? (
              <div className="rounded-xl border border-amber-200 bg-amber-50 px-3 py-2 text-xs text-amber-900">
                Server berjalan di port {lanStatus.port}, tapi IP Wi-Fi/hotspot belum terdeteksi. Sambungkan HP &amp; laptop ke 1 jaringan Wi-Fi atau nyalakan hotspot HP.
              </div>
            ) : (
              lanStatus.urls.map((url) => (
                <div
                  key={url}
                  className="flex items-center justify-between gap-2 rounded-xl border border-md-outline-variant bg-md-surface-container-low px-3 py-2"
                >
                  <code className="text-xs font-semibold text-md-on-surface break-all">
                    {url}
                  </code>
                  <button
                    type="button"
                    onClick={() => void handleCopyUrl(url)}
                    className="inline-flex shrink-0 items-center gap-1 rounded-lg border border-md-outline-variant bg-md-surface-container-lowest px-2.5 py-1 text-[11px] font-medium text-md-on-surface"
                  >
                    <Copy className="h-3 w-3" />
                    Salin
                  </button>
                </div>
              ))
            )}
          </div>
        )}

        {lanMsg && (
          <div
            className={`rounded-xl px-3 py-2 text-xs ${
              lanMsg.type === 'ok'
                ? 'bg-emerald-50 text-emerald-900'
                : 'bg-rose-50 text-rose-900'
            }`}
          >
            {lanMsg.text}
          </div>
        )}
      </div>

      <div className="rounded-2xl border border-md-outline-variant/70 bg-md-surface-container-lowest shadow-soft divide-y divide-md-outline-variant/50 overflow-hidden">
        {ITEMS.map((item) => {
          const Icon = item.icon;
          return (
            <button
              key={item.id}
              type="button"
              onClick={() => {
                window.scrollTo(0, 0);
                onNavigate(item.id);
              }}
              className="md-state flex w-full items-center gap-3.5 px-4 py-3.5 text-left"
            >
              <Icon className="h-5 w-5 shrink-0 text-md-primary" />
              <div className="min-w-0 flex-1">
                <div className="text-sm font-medium text-md-on-surface">{item.label}</div>
                <div className="text-xs text-md-on-surface-variant">{item.desc}</div>
              </div>
              <ChevronRight className="h-4 w-4 shrink-0 text-md-on-surface-variant" />
            </button>
          );
        })}

        <button
          type="button"
          onClick={() => setThemeMode(isDark ? 'light' : 'dark')}
          className="md-state flex w-full items-center gap-3.5 px-4 py-3.5 text-left"
        >
          {isDark ? (
            <Sun className="h-5 w-5 shrink-0 text-md-primary" />
          ) : (
            <Moon className="h-5 w-5 shrink-0 text-md-primary" />
          )}
          <div className="min-w-0 flex-1">
            <div className="text-sm font-medium text-md-on-surface">Mode Gelap</div>
            <div className="text-xs text-md-on-surface-variant">
              {isDark ? 'Aktif — ketuk untuk mode terang' : 'Nonaktif — ketuk untuk mode gelap'}
            </div>
          </div>
          <span
            className={`inline-flex h-6 w-11 shrink-0 items-center rounded-full p-0.5 transition-colors ${
              isDark ? 'bg-md-primary justify-end' : 'bg-md-outline-variant justify-start'
            }`}
          >
            <span className="h-5 w-5 rounded-full bg-md-surface-container-lowest shadow-soft" />
          </span>
        </button>

        <button
          type="button"
          onClick={() => {
            const next = !tvMode;
            setTvMode(next);
            setTvModeOverride(next);
          }}
          className="md-state flex w-full items-center gap-3.5 px-4 py-3.5 text-left"
        >
          <Tv className="h-5 w-5 shrink-0 text-md-primary" />
          <div className="min-w-0 flex-1">
            <div className="text-sm font-medium text-md-on-surface">Mode Smart TV (Remote)</div>
            <div className="text-xs text-md-on-surface-variant">
              {tvMode
                ? 'Aktif — sidebar kiri, font besar, & fokus D-pad remote'
                : 'Otomatis aktif di TV; ketuk untuk mengaktifkan manual'}
            </div>
          </div>
          <span
            className={`inline-flex h-6 w-11 shrink-0 items-center rounded-full p-0.5 transition-colors ${
              tvMode ? 'bg-md-primary justify-end' : 'bg-md-outline-variant justify-start'
            }`}
          >
            <span className="h-5 w-5 rounded-full bg-md-surface-container-lowest shadow-soft" />
          </span>
        </button>
      </div>

      <div className="flex items-center justify-center gap-1.5 pt-2 text-xs text-md-on-surface-variant">
        <ShieldCheck className="h-4 w-4 text-md-primary shrink-0" />
        <span>100% Lokal &amp; Offline</span>
      </div>
    </div>
  );
};
