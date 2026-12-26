import React, { useEffect, useRef, useState } from 'react';
import {
  AlertTriangle,
  BookOpen,
  ChevronRight,
  Database,
  Download,
  Monitor,
  Moon,
  RotateCcw,
  ShieldCheck,
  Sun,
  Upload,
} from 'lucide-react';
import { APP_INFO } from '../config/appInfo';
import { ACTIVE_REGULATION } from '../config/regulation';
import { getBankVersions, getSetting, resetLearningProgress, setSetting } from '../db/repositories';
import { getDatabaseEngineLabel } from '../db/sqliteService';
import {
  exportBackupToDevice,
  hasSafetySnapshot,
  restoreBackupSafely,
  restoreLastSafetySnapshot,
} from '../services/backup';
import { getThemeMode, setThemeMode, subscribeTheme, ThemeMode } from '../services/theme';

interface SettingsPageProps {
  onOpenBank?: () => void;
}

export const SettingsPage: React.FC<SettingsPageProps> = ({ onOpenBank }) => {
  const [trackId, setTrackId] = useState('umum');
  const [themeMode, setThemeModeState] = useState<ThemeMode>(() => getThemeMode());
  const [statusMsg, setStatusMsg] = useState<{ type: 'ok' | 'err'; text: string } | null>(null);
  const [restoreMode, setRestoreMode] = useState<'merge' | 'replace'>('merge');
  const [versions, setVersions] = useState<Awaited<ReturnType<typeof getBankVersions>>>([]);
  const [hasSnapshot, setHasSnapshot] = useState(false);
  const [busy, setBusy] = useState(false);
  const fileRef = useRef<HTMLInputElement | null>(null);
  const mountedRef = useRef(true);

  const reloadMeta = async () => {
    const [tr, vs, snap] = await Promise.all([
      getSetting('selected_track', 'umum'),
      getBankVersions(),
      hasSafetySnapshot().catch(() => false),
    ]);
    if (!mountedRef.current) return;
    setTrackId(tr);
    setVersions(vs);
    setHasSnapshot(snap);
  };

  useEffect(() => {
    mountedRef.current = true;
    const unsub = subscribeTheme((m) => {
      if (mountedRef.current) setThemeModeState(m);
    });
    (async () => {
      try {
        await reloadMeta();
      } catch (e) {
        if (mountedRef.current) {
          setStatusMsg({ type: 'err', text: 'Gagal memuat pengaturan: ' + String(e) });
        }
      }
    })();
    return () => {
      mountedRef.current = false;
      unsub();
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const handleTrack = async (id: string) => {
    const prev = trackId;
    setTrackId(id);
    try {
      await setSetting('selected_track', id);
      if (mountedRef.current) {
        setStatusMsg({ type: 'ok', text: 'Jalur ambang batas diperbarui.' });
      }
    } catch (e) {
      if (mountedRef.current) {
        setTrackId(prev);
        setStatusMsg({ type: 'err', text: 'Gagal menyimpan jalur: ' + String(e) });
      }
    }
  };

  const handleExport = async () => {
    if (busy) return;
    setBusy(true);
    try {
      const res = await exportBackupToDevice();
      if (mountedRef.current) {
        setStatusMsg({ type: 'ok', text: `Backup berhasil dibuat: ${res.location}` });
      }
    } catch (e) {
      if (mountedRef.current) {
        setStatusMsg({ type: 'err', text: 'Gagal export backup: ' + String(e) });
      }
    } finally {
      if (mountedRef.current) setBusy(false);
    }
  };

  const handleFileChange = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    if (restoreMode === 'replace') {
      const confirmed = window.confirm(
        'Mode Ganti Penuh akan menimpa seluruh data lokal (riwayat tryout, bookmark, progres belajar, target harian, pengaturan) dengan isi file backup. Lanjutkan?'
      );
      if (!confirmed) {
        if (fileRef.current) fileRef.current.value = '';
        return;
      }
    }
    setBusy(true);
    try {
      const text = await file.text();
      const res = await restoreBackupSafely(text, restoreMode);
      await reloadMeta();
      if (mountedRef.current) {
        setStatusMsg({
          type: 'ok',
          text: `Restore berhasil (${restoreMode === 'merge' ? 'gabung' : 'ganti penuh'}). Riwayat: ${res.importedCounts.exam_results ?? 0}, Bookmark: ${res.importedCounts.bookmarks ?? 0}. Cadangan pengaman otomatis disimpan (${res.safetyBackupSaved}).`,
        });
      }
    } catch (err) {
      if (mountedRef.current) {
        setStatusMsg({
          type: 'err',
          text: 'Restore gagal: ' + (err instanceof Error ? err.message : String(err)),
        });
      }
    } finally {
      if (fileRef.current) fileRef.current.value = '';
      if (mountedRef.current) setBusy(false);
    }
  };

  const handleRestoreSnapshot = async () => {
    if (busy) return;
    const confirmed = window.confirm(
      'Pulihkan snapshot pengaman terakhir? Data lokal saat ini akan diganti dengan kondisi sebelum restore terakhir.'
    );
    if (!confirmed) return;
    setBusy(true);
    try {
      const res = await restoreLastSafetySnapshot();
      await reloadMeta();
      if (mountedRef.current) {
        setStatusMsg({
          type: 'ok',
          text: `Snapshot pengaman berhasil dipulihkan. Riwayat: ${res.importedCounts.exam_results ?? 0}, Bookmark: ${res.importedCounts.bookmarks ?? 0}.`,
        });
      }
    } catch (err) {
      if (mountedRef.current) {
        setStatusMsg({
          type: 'err',
          text: 'Gagal memulihkan snapshot pengaman: ' + (err instanceof Error ? err.message : String(err)),
        });
      }
    } finally {
      if (mountedRef.current) setBusy(false);
    }
  };

  const handleResetLearningProgress = async () => {
    if (busy) return;
    const confirmed = window.confirm(
      'Reset semua progres & riwayat sesi belajar (benar/salah & penanda salah otomatis)?\n\nSoal yang ditandai (Bookmark) dan riwayat Tryout TIDAK akan dihapus.'
    );
    if (!confirmed) return;
    setBusy(true);
    try {
      await resetLearningProgress();
      if (mountedRef.current) {
        setStatusMsg({
          type: 'ok',
          text: 'Progres belajar berhasil direset. Soal yang ditandai (Bookmark) & riwayat Tryout tetap aman.',
        });
      }
    } catch (err) {
      if (mountedRef.current) {
        setStatusMsg({
          type: 'err',
          text: 'Gagal mereset progres belajar: ' + (err instanceof Error ? err.message : String(err)),
        });
      }
    } finally {
      if (mountedRef.current) setBusy(false);
    }
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-semibold tracking-tight text-ink">
          Pengaturan, Backup &amp; Regulasi
        </h1>
        <p className="mt-1 text-sm text-muted">
          Kelola cadangan data lokal, konfigurasi ambang batas, dan informasi versi aplikasi.
        </p>
      </div>

      {statusMsg && (
        <div
          className={`rounded-xl border px-4 py-3 text-xs font-medium ${
            statusMsg.type === 'ok'
              ? 'border-emerald-300 bg-emerald-50 text-emerald-900'
              : 'border-rose-300 bg-rose-50 text-rose-900'
          }`}
        >
          {statusMsg.text}
        </div>
      )}

      {/* Theme / Dark Mode */}
      <div className="rounded-xl border border-border bg-surface p-5 shadow-soft space-y-3">
        <div className="flex items-center gap-2">
          <Moon className="h-4 w-4 text-md-primary" />
          <h2 className="text-sm font-semibold text-ink">Tampilan</h2>
        </div>
        <div className="grid grid-cols-3 gap-2">
          {(
            [
              { id: 'light', label: 'Terang', Icon: Sun },
              { id: 'dark', label: 'Gelap', Icon: Moon },
              { id: 'system', label: 'Sistem', Icon: Monitor },
            ] as const
          ).map(({ id, label, Icon }) => {
            const active = themeMode === id;
            return (
              <button
                key={id}
                type="button"
                aria-pressed={active}
                onClick={() => {
                  setThemeMode(id);
                  setThemeModeState(id);
                }}
                className={`md-state flex h-11 items-center justify-center gap-1.5 rounded-xl border text-xs font-medium transition-colors ${
                  active
                    ? 'border-md-primary bg-md-secondary-container text-md-on-secondary-container font-semibold'
                    : 'border-md-outline-variant bg-md-surface-container-low text-md-on-surface-variant'
                }`}
              >
                <Icon className="h-4 w-4 shrink-0" />
                <span>{label}</span>
              </button>
            );
          })}
        </div>
      </div>

      {/* Backup & Restore */}
      <div className="rounded-xl border border-border bg-surface p-5 shadow-soft space-y-4">
        <div className="flex items-center gap-2">
          <Database className="h-4 w-4 text-teal-700" />
          <h2 className="text-sm font-semibold text-ink">Backup &amp; Restore Lokal</h2>
        </div>
        <p className="text-xs text-muted leading-relaxed">
          Mencakup seluruh riwayat tryout, jawaban, hasil ujian, bookmark, progress belajar, data remedial, target harian, flashcard, dan pengaturan. Sistem otomatis membuat snapshot pengaman sebelum proses restore dijalankan.
        </p>

        <div className="flex flex-wrap items-center gap-2.5">
          <button
            type="button"
            disabled={busy}
            onClick={() => void handleExport()}
            className="md-state inline-flex h-10 items-center gap-2 rounded-full bg-md-primary px-5 text-sm font-medium text-md-on-primary hover:brightness-110 disabled:opacity-50"
          >
            <Download className="h-4 w-4" />
            Export Backup JSON
          </button>

          <div className="flex items-center gap-2">
            <label htmlFor="restore-mode-select" className="text-xs font-medium text-md-on-surface-variant whitespace-nowrap">
              Mode Restore:
            </label>
            <select
              id="restore-mode-select"
              disabled={busy}
              value={restoreMode}
              onChange={(e) => setRestoreMode(e.target.value as 'merge' | 'replace')}
              className="h-10 rounded-xl border border-md-outline-variant bg-md-surface-container-low px-3 text-xs font-medium text-md-on-surface disabled:opacity-50"
            >
              <option value="merge">Gabung (aman, tanpa hapus)</option>
              <option value="replace">Ganti Penuh</option>
            </select>
          </div>

          <button
            type="button"
            disabled={busy}
            onClick={() => fileRef.current?.click()}
            className="md-state inline-flex h-10 items-center gap-2 rounded-full border border-md-outline bg-md-surface-container-lowest px-5 text-sm font-medium text-md-primary hover:bg-md-primary-container/40 disabled:opacity-50"
          >
            <Upload className="h-4 w-4" />
            Import Backup JSON
          </button>
          <input
            ref={fileRef}
            type="file"
            accept="application/json,.json"
            onChange={(e) => void handleFileChange(e)}
            className="hidden"
          />
        </div>

        {hasSnapshot && (
          <div className="pt-1">
            <button
              type="button"
              disabled={busy}
              onClick={() => void handleRestoreSnapshot()}
              className="inline-flex items-center gap-2 rounded-lg border border-amber-300 bg-amber-50 px-3.5 py-2 text-xs font-medium text-amber-900 hover:bg-amber-100 disabled:opacity-50"
            >
              Pulihkan Snapshot Pengaman Terakhir
            </button>
          </div>
        )}
      </div>

      {/* Reset Learning Progress (keep bookmarks & tryout history) */}
      <div className="rounded-xl border border-rose-200 bg-rose-50/40 p-5 shadow-soft space-y-3">
        <div className="flex items-center gap-2">
          <RotateCcw className="h-4 w-4 text-rose-700" />
          <h2 className="text-sm font-semibold text-ink">Reset Progress Belajar</h2>
        </div>
        <p className="text-xs text-muted leading-relaxed">
          Menghapus riwayat benar/salah, progres sesi belajar, dan penanda salah otomatis. <strong className="text-ink">Soal yang ditandai (Bookmark)</strong> dan <strong className="text-ink">riwayat Tryout</strong> tetap tersimpan.
        </p>
        <button
          type="button"
          disabled={busy}
          onClick={() => void handleResetLearningProgress()}
          className="md-state inline-flex h-10 items-center gap-2 rounded-full border border-rose-300 bg-white px-4 text-xs font-medium text-rose-800 hover:bg-rose-50 disabled:opacity-50"
        >
          <RotateCcw className="h-3.5 w-3.5" />
          Reset Progress Belajar
        </button>
      </div>

      {/* Regulation Config */}
      <div className="rounded-xl border border-border bg-surface p-5 shadow-soft space-y-3">
        <div className="flex items-center gap-2">
          <ShieldCheck className="h-4 w-4 text-teal-700" />
          <h2 className="text-sm font-semibold text-ink">Konfigurasi Regulasi &amp; Ambang Batas</h2>
        </div>
        <div className="text-xs text-ink space-y-1">
          <div>
            <strong>Dasar hukum:</strong> {ACTIVE_REGULATION.regulationName} (v{ACTIVE_REGULATION.version})
          </div>
          <div>
            <strong>Ditetapkan:</strong> {ACTIVE_REGULATION.enactedDate} · Total soal: {ACTIVE_REGULATION.totalQuestions} · Maksimum skor: {ACTIVE_REGULATION.totalMaxScore}
          </div>
          <div className="break-all text-muted">
            <strong className="text-ink">Referensi PDF resmi:</strong>{' '}
            <code className="text-[11px]">{ACTIVE_REGULATION.sourceUrl}</code> (verifikasi manual bila tersedia koneksi)
          </div>
        </div>
        <div className="flex items-start gap-2 rounded-lg border border-amber-200 bg-amber-50/70 p-3 text-xs text-amber-950">
          <AlertTriangle className="mt-0.5 h-4 w-4 shrink-0 text-amber-700" />
          <div>
            <strong>Status verifikasi:</strong> {ACTIVE_REGULATION.verificationNote}
          </div>
        </div>

        <label className="block text-xs font-medium text-ink pt-1">
          Jalur Kebutuhan Default
          <select
            value={trackId}
            onChange={(e) => void handleTrack(e.target.value)}
            className="mt-1 w-full max-w-md rounded-lg border border-border bg-warm-50 px-3 py-2 text-sm"
          >
            {ACTIVE_REGULATION.tracks.map((t) => (
              <option key={t.id} value={t.id}>
                {t.label} — {t.description}
              </option>
            ))}
          </select>
        </label>
      </div>

      {/* Bank Soal Browser Entry */}
      {onOpenBank && (
        <button
          type="button"
          onClick={onOpenBank}
          className="md-state flex w-full items-center gap-3 rounded-xl border border-border bg-surface p-4 text-left shadow-soft transition-colors hover:bg-surface-2"
        >
          <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-teal-50 text-teal-800">
            <BookOpen className="h-5 w-5" />
          </div>
          <div className="min-w-0 flex-1">
            <div className="text-sm font-semibold text-ink">Bank Soal (3.300 Soal)</div>
            <div className="text-xs text-muted">
              Filter kategori &amp; subtopik, buka kunci &amp; pembahasan seperti mode belajar.
            </div>
          </div>
          <ChevronRight className="h-4 w-4 shrink-0 text-muted" />
        </button>
      )}

      {/* Version & Engine Info */}
      <div className="rounded-xl border border-border bg-surface p-5 shadow-soft space-y-2 text-xs">
        <h2 className="text-sm font-semibold text-ink">Informasi Aplikasi &amp; Penyimpanan</h2>
        <div className="grid gap-1.5 sm:grid-cols-2 pt-1 text-muted">
          <div>Aplikasi: <strong className="text-ink">{APP_INFO.name}</strong></div>
          <div>Versi Aplikasi: <strong className="text-ink">v{APP_INFO.appVersion}</strong></div>
          <div>Versi Skema DB: <strong className="text-ink">v{APP_INFO.dbVersion}</strong></div>
          <div>Versi Bank Soal: <strong className="text-ink">v{APP_INFO.bankVersion}</strong></div>
          <div className="sm:col-span-2">Mesin Database Aktif: <strong className="text-ink">{getDatabaseEngineLabel()}</strong></div>
        </div>
        {versions.length > 0 && (
          <div className="pt-2 text-[11px] text-muted">
            Riwayat bank soal terpasang: {versions.map((v) => `v${v.version} (${v.total_questions} soal)`).join(', ')}
          </div>
        )}
        <div className="pt-2 border-t border-border text-[11px] text-muted">
          Catatan: Seluruh soal merupakan latihan orisinal (<code>derived_practice</code>), bukan soal resmi BKN dan tidak disalin dari sumber berhak cipta.
        </div>
      </div>
    </div>
  );
};
