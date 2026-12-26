import React, { useEffect, useState } from 'react';
import { CheckCircle2, Clock, Play, RotateCcw, SlidersHorizontal } from 'lucide-react';
import { ACTIVE_REGULATION, COMPETENCY_TAXONOMY } from '../config/regulation';
import {
  getActiveExamSessions,
  getAllExamResults,
  getSetting,
  setSetting,
} from '../db/repositories';
import { BankManifest, Category, ExamResult, ExamSession } from '../types';
import { formatClock, getRemainingSeconds } from '../services/timer';

interface TryoutListPageProps {
  manifest: BankManifest;
  onStartPackage: (packageId: string, trackId: string) => void;
  onResumeSession: (sessionId: string) => void;
  onStartCustomPractice: (opts: {
    title: string;
    category: Category | 'ALL';
    competency: string;
    count: number;
    durationMinutes: number;
    mode: 'custom_practice' | 'remedial';
    onlyWrong?: boolean;
    onlyUnseen?: boolean;
  }) => void;
}

export const TryoutListPage: React.FC<TryoutListPageProps> = ({
  manifest,
  onStartPackage,
  onResumeSession,
  onStartCustomPractice,
}) => {
  const [trackId, setTrackId] = useState('umum');
  const [results, setResults] = useState<ExamResult[]>([]);
  const [activeSessions, setActiveSessions] = useState<ExamSession[]>([]);
  const [showCustom, setShowCustom] = useState(false);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  // Custom practice builder
  const [cCategory, setCCategory] = useState<Category | 'ALL'>('ALL');
  const [cComp, setCComp] = useState<string>('ALL');
  const [cCount, setCCount] = useState<number>(20);
  const [cDur, setCDur] = useState<number>(20);

  useEffect(() => {
    let mounted = true;
    (async () => {
      try {
        const [tr, rs, act] = await Promise.all([
          getSetting('selected_track', 'umum'),
          getAllExamResults(),
          getActiveExamSessions(),
        ]);
        if (!mounted) return;
        setTrackId(tr);
        setResults(rs);
        setActiveSessions(act);
      } catch (e) {
        if (mounted) {
          setErrorMsg('Gagal memuat daftar tryout: ' + (e instanceof Error ? e.message : String(e)));
        }
      }
    })();
    return () => {
      mounted = false;
    };
  }, []);

  const handleTrackChange = async (newTrack: string) => {
    const prev = trackId;
    setTrackId(newTrack);
    try {
      await setSetting('selected_track', newTrack);
      setErrorMsg(null);
    } catch (e) {
      setTrackId(prev);
      setErrorMsg('Gagal menyimpan jalur: ' + (e instanceof Error ? e.message : String(e)));
    }
  };

  const bestByPkg = new Map<string, ExamResult>();
  for (const r of results) {
    if (r.mode !== 'tryout') continue;
    const prev = bestByPkg.get(r.package_id);
    if (!prev || r.total_score > prev.total_score) {
      bestByPkg.set(r.package_id, r);
    }
  }

  const activeByPkg = new Map<string, ExamSession>();
  for (const s of activeSessions) {
    if (s.mode === 'tryout') activeByPkg.set(s.package_id, s);
  }

  const availableComps =
    cCategory === 'ALL'
      ? []
      : COMPETENCY_TAXONOMY[cCategory].map((c) => c.name);

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col gap-3 sm:flex-row sm:items-end sm:justify-between">
        <div className="min-w-0">
          <h1 className="text-xl sm:text-2xl font-medium tracking-tight text-md-on-surface">
            Tryout CAT SKD 2026
          </h1>
          <p className="mt-1 text-sm text-md-on-surface-variant">
            {manifest.packages.length} paket lengkap · 110 soal/paket (30 TWK · 35 TIU · 45 TKP) · 100 menit.
          </p>
        </div>
        <button
          type="button"
          onClick={() => setShowCustom((v) => !v)}
          className="md-state inline-flex h-10 shrink-0 items-center justify-center gap-2 rounded-full border border-md-outline bg-md-surface-container-lowest px-5 text-sm font-medium text-md-primary hover:bg-md-primary-container/40"
        >
          <SlidersHorizontal className="h-4 w-4" />
          Latihan Khusus
        </button>
      </div>

      {errorMsg && (
        <div className="rounded-xl border border-rose-200 bg-rose-50 px-4 py-3 text-xs text-rose-900">
          {errorMsg}
        </div>
      )}

      {/* Track Selector */}
      <div className="rounded-2xl border border-md-outline-variant/70 bg-md-surface-container-lowest p-4 shadow-soft">
        <div className="flex flex-col gap-2.5 sm:flex-row sm:items-center sm:justify-between">
          <div className="min-w-0">
            <div className="text-xs font-semibold text-md-on-surface">Jalur Kebutuhan (Ambang Batas)</div>
            <div className="text-xs text-md-on-surface-variant">
              {ACTIVE_REGULATION.tracks.find((t) => t.id === trackId)?.description}
            </div>
          </div>
          <select
            value={trackId}
            onChange={(e) => void handleTrackChange(e.target.value)}
            className="h-11 w-full sm:w-auto sm:min-w-[200px] rounded-xl border border-md-outline-variant bg-md-surface-container-low px-3 text-sm font-medium text-md-on-surface focus:border-md-primary focus:outline-none"
          >
            {ACTIVE_REGULATION.tracks.map((t) => (
              <option key={t.id} value={t.id}>
                {t.label}
              </option>
            ))}
          </select>
        </div>
      </div>

      {/* Custom Practice Panel */}
      {showCustom && (
        <div className="rounded-2xl border border-md-outline-variant bg-md-surface-container-low p-4 sm:p-5 space-y-4">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <h2 className="text-sm font-semibold text-md-on-surface">Buat Sesi Latihan Khusus</h2>
            <span className="text-xs text-md-on-surface-variant">Tersimpan terpisah dari riwayat tryout</span>
          </div>
          <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
            <label className="block text-xs font-medium text-md-on-surface">
              Kategori
              <select
                value={cCategory}
                onChange={(e) => {
                  setCCategory(e.target.value as Category | 'ALL');
                  setCComp('ALL');
                }}
                className="mt-1 h-11 w-full rounded-xl border border-md-outline-variant bg-md-surface-container-lowest px-3 text-sm text-md-on-surface"
              >
                <option value="ALL">Semua (Campuran)</option>
                <option value="TWK">TWK</option>
                <option value="TIU">TIU</option>
                <option value="TKP">TKP</option>
              </select>
            </label>
            <label className="block text-xs font-medium text-md-on-surface">
              Kompetensi
              <select
                value={cComp}
                onChange={(e) => setCComp(e.target.value)}
                disabled={cCategory === 'ALL'}
                className="mt-1 h-11 w-full rounded-xl border border-md-outline-variant bg-md-surface-container-lowest px-3 text-sm text-md-on-surface disabled:opacity-60"
              >
                <option value="ALL">Semua Kompetensi</option>
                {availableComps.map((name) => (
                  <option key={name} value={name}>
                    {name}
                  </option>
                ))}
              </select>
            </label>
            <label className="block text-xs font-medium text-md-on-surface">
              Jumlah Soal
              <select
                value={cCount}
                onChange={(e) => setCCount(Number(e.target.value))}
                className="mt-1 h-11 w-full rounded-xl border border-md-outline-variant bg-md-surface-container-lowest px-3 text-sm text-md-on-surface"
              >
                {[10, 15, 20, 30, 35, 45, 50].map((n) => (
                  <option key={n} value={n}>
                    {n} soal
                  </option>
                ))}
              </select>
            </label>
            <label className="block text-xs font-medium text-md-on-surface">
              Durasi (menit)
              <select
                value={cDur}
                onChange={(e) => setCDur(Number(e.target.value))}
                className="mt-1 h-11 w-full rounded-xl border border-md-outline-variant bg-md-surface-container-lowest px-3 text-sm text-md-on-surface"
              >
                {[10, 15, 20, 30, 45, 60].map((m) => (
                  <option key={m} value={m}>
                    {m} menit
                  </option>
                ))}
              </select>
            </label>
          </div>
          <div className="flex flex-wrap gap-2">
            <button
              type="button"
              onClick={() =>
                onStartCustomPractice({
                  title: `Latihan ${cCategory === 'ALL' ? 'Campuran' : cCategory}${cComp !== 'ALL' ? ` · ${cComp}` : ''} (${cCount} soal)`,
                  category: cCategory,
                  competency: cComp,
                  count: cCount,
                  durationMinutes: cDur,
                  mode: 'custom_practice',
                })
              }
              className="md-state h-10 rounded-full bg-md-primary px-5 text-sm font-medium text-md-on-primary hover:brightness-110"
            >
              Mulai Latihan Khusus
            </button>
            <button
              type="button"
              onClick={() =>
                onStartCustomPractice({
                  title: 'Latihan Soal Belum Dikerjakan',
                  category: cCategory,
                  competency: cComp,
                  count: cCount,
                  durationMinutes: cDur,
                  mode: 'custom_practice',
                  onlyUnseen: true,
                })
              }
              className="md-state h-10 rounded-full border border-md-outline bg-md-surface-container-lowest px-4 text-sm font-medium text-md-primary hover:bg-md-primary-container/40"
            >
              Soal Belum Pernah Dikerjakan
            </button>
            <button
              type="button"
              onClick={() =>
                onStartCustomPractice({
                  title: 'Remedial Soal Salah',
                  category: cCategory,
                  competency: cComp,
                  count: cCount,
                  durationMinutes: cDur,
                  mode: 'remedial',
                  onlyWrong: true,
                })
              }
              className="md-state inline-flex h-10 items-center gap-1.5 rounded-full bg-md-tertiary-container px-4 text-sm font-medium text-md-on-tertiary-container hover:brightness-95"
            >
              <RotateCcw className="h-3.5 w-3.5" />
              Remedial Soal Salah
            </button>
          </div>
        </div>
      )}

      {/* 30 Tryout Packages Grid */}
      <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">
        {manifest.packages.map((pkg) => {
          const best = bestByPkg.get(pkg.id);
          const active = activeByPkg.get(pkg.id);
          return (
            <div
              key={pkg.id}
              className="flex min-w-0 flex-col rounded-2xl border border-md-outline-variant/70 bg-md-surface-container-lowest p-4 shadow-soft hover:border-md-primary/50 transition-colors"
            >
              <div className="flex items-start justify-between gap-2">
                <div className="min-w-0">
                  <div className="text-[11px] font-mono text-md-on-surface-variant">{pkg.id}</div>
                  <h3 className="mt-0.5 text-base font-medium text-md-on-surface truncate">{pkg.title}</h3>
                </div>
                {best && (
                  <span
                    className={`inline-flex shrink-0 items-center gap-1 rounded-full px-2.5 py-0.5 text-[11px] font-semibold ${
                      best.passed_overall
                        ? 'bg-emerald-50 text-emerald-800 border border-emerald-200'
                        : 'bg-md-tertiary-container text-md-on-tertiary-container'
                    }`}
                  >
                    <CheckCircle2 className="h-3 w-3" />
                    {best.total_score}
                  </span>
                )}
              </div>

              <div className="mt-2.5 flex flex-wrap items-center gap-x-3 gap-y-1 text-xs text-md-on-surface-variant">
                <span>TWK {pkg.twkCount}</span>
                <span>TIU {pkg.tiuCount}</span>
                <span>TKP {pkg.tkpCount}</span>
                <span className="inline-flex items-center gap-1">
                  <Clock className="h-3 w-3" />
                  {pkg.durationMinutes} mnt
                </span>
              </div>

              <div className="mt-auto pt-3 border-t border-md-outline-variant/60 flex items-center justify-between gap-2">
                {active ? (
                  <button
                    type="button"
                    onClick={() => onResumeSession(active.id)}
                    className="md-state inline-flex h-10 w-full items-center justify-center gap-1.5 rounded-full bg-md-tertiary px-4 text-xs font-semibold text-md-on-tertiary hover:brightness-110"
                  >
                    <Play className="h-3.5 w-3.5" />
                    Lanjutkan ({formatClock(getRemainingSeconds(active.deadline_at))})
                  </button>
                ) : (
                  <button
                    type="button"
                    onClick={() => onStartPackage(pkg.id, trackId)}
                    className="md-state inline-flex h-10 w-full items-center justify-center gap-1.5 rounded-full bg-md-primary px-4 text-xs font-semibold text-md-on-primary hover:brightness-110"
                  >
                    <Play className="h-3.5 w-3.5" />
                    {best ? 'Kerjakan Ulang' : 'Mulai Tryout'}
                  </button>
                )}
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
};
