import React, { useEffect, useState } from 'react';
import {
  ArrowRight,
  BarChart3,
  BookOpen,
  ClipboardList,
  Layers,
  Play,
  RotateCcw,
  Target,
} from 'lucide-react';
import { NavRoute } from '../components/Layout';
import { StatCard } from '../components/StatCard';
import {
  getActiveExamSessions,
  getDailyGoal,
  getDashboardStats,
} from '../db/repositories';
import { DailyGoal, ExamSession } from '../types';
import { formatClock, getRemainingSeconds } from '../services/timer';

interface HomePageProps {
  onNavigate: (route: NavRoute) => void;
  onResumeSession: (sessionId: string) => void;
  onStartRemedial: () => void;
  totalBankQuestions: number;
}

export const HomePage: React.FC<HomePageProps> = ({
  onNavigate,
  onResumeSession,
  onStartRemedial,
  totalBankQuestions,
}) => {
  const [loading, setLoading] = useState(true);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);
  const [stats, setStats] = useState<Awaited<ReturnType<typeof getDashboardStats>> | null>(null);
  const [goal, setGoal] = useState<DailyGoal | null>(null);
  const [activeSessions, setActiveSessions] = useState<ExamSession[]>([]);
  const [, setTick] = useState(0);

  useEffect(() => {
    let mounted = true;
    (async () => {
      try {
        const [st, gl, act] = await Promise.all([
          getDashboardStats(),
          getDailyGoal(),
          getActiveExamSessions(),
        ]);
        if (!mounted) return;
        setStats(st);
        setGoal(gl);
        setActiveSessions(act);
      } catch (e) {
        if (mounted) {
          setErrorMsg('Gagal memuat ringkasan beranda: ' + (e instanceof Error ? e.message : String(e)));
        }
      } finally {
        if (mounted) setLoading(false);
      }
    })();
    return () => {
      mounted = false;
    };
  }, []);

  useEffect(() => {
    if (activeSessions.length === 0) return;
    const id = window.setInterval(() => setTick((t) => t + 1), 1000);
    return () => window.clearInterval(id);
  }, [activeSessions.length]);

  if (loading) {
    return (
      <div className="space-y-4">
        <div className="h-8 w-56 rounded-lg bg-warm-100" />
        <div className="grid grid-cols-2 gap-3 lg:grid-cols-4">
          {[1, 2, 3, 4].map((i) => (
            <div key={i} className="h-24 rounded-xl bg-warm-100" />
          ))}
        </div>
      </div>
    );
  }

  const today = stats?.todayActivity;
  const qGoal = goal?.target_questions ?? 30;
  const qPct = Math.min(100, Math.round(((today?.questions_answered ?? 0) / Math.max(1, qGoal)) * 100));
  const isNewUser = (stats?.totalQuestionsPracticed ?? 0) === 0 && (stats?.totalTryoutsCompleted ?? 0) === 0;
  const showWeakest = Boolean(
    stats?.weakestCompetency &&
      stats?.strongestCompetency &&
      (stats.weakestCompetency.category !== stats.strongestCompetency.category ||
        stats.weakestCompetency.competency !== stats.strongestCompetency.competency)
  );

  return (
    <div className="space-y-6">
      {errorMsg && (
        <div className="rounded-xl border border-rose-200 bg-rose-50 px-4 py-3 text-xs text-rose-900">
          {errorMsg}
        </div>
      )}

      {/* Desktop Header */}
      <div className="flex flex-col gap-3 sm:flex-row sm:items-end sm:justify-between">
        <div className="min-w-0">
          <h1 className="text-xl sm:text-2xl font-medium tracking-tight text-md-on-surface">
            Beranda Persiapan SKD 2026
          </h1>
          <p className="mt-1 text-sm text-md-on-surface-variant leading-relaxed">
            30 paket tryout CAT offline · {totalBankQuestions.toLocaleString('id-ID')} soal latihan (parameter mengacu sumber publik sekunder KepmenPANRB No. 674/2026).
          </p>
        </div>
        <button
          type="button"
          onClick={() => onNavigate('tryout')}
          className="md-state inline-flex h-11 shrink-0 items-center justify-center gap-2 rounded-full bg-md-primary px-6 text-sm font-medium text-md-on-primary shadow-soft hover:brightness-110"
        >
          <ClipboardList className="h-4 w-4" />
          Mulai Tryout CAT
        </button>
      </div>

      {/* Active Session Resume Banners */}
      {activeSessions.length > 0 && (
        <div className="space-y-2.5">
          {activeSessions.map((sess) => (
            <div
              key={sess.id}
              className="flex flex-col gap-3 rounded-xl border border-amber-300 bg-amber-50/80 p-4 sm:flex-row sm:items-center sm:justify-between"
            >
              <div>
                <div className="text-xs font-semibold uppercase tracking-wide text-amber-800">
                  Sesi Ujian Sedang Berjalan
                </div>
                <div className="mt-0.5 text-sm font-semibold text-ink">{sess.title}</div>
                <div className="mt-0.5 text-xs text-muted">
                  Sisa waktu: {formatClock(getRemainingSeconds(sess.deadline_at))} · Autosave aktif
                </div>
              </div>
              <button
                type="button"
                onClick={() => onResumeSession(sess.id)}
                className="md-state inline-flex h-10 shrink-0 items-center justify-center gap-1.5 rounded-full bg-md-tertiary px-5 text-sm font-medium text-md-on-tertiary hover:brightness-110"
              >
                <Play className="h-4 w-4" />
                Lanjutkan
              </button>
            </div>
          ))}
        </div>
      )}

      {/* KPI Row — 100% Real SQLite Data */}
      <div className="grid grid-cols-2 gap-3 lg:grid-cols-4">
        <StatCard
          label="Soal Dikerjakan"
          value={stats?.totalQuestionsPracticed ?? 0}
          helper={`dari ${totalBankQuestions.toLocaleString('id-ID')} soal tersedia`}
          accent="teal"
        />
        <StatCard
          label="Tryout Selesai"
          value={stats?.totalTryoutsCompleted ?? 0}
          helper="Target 30 paket"
        />
        <StatCard
          label="Skor Terakhir"
          value={stats?.lastScore != null ? `${stats.lastScore}` : '—'}
          helper={stats?.lastScore != null ? 'skala maksimum 550' : 'Belum ada tryout'}
          accent={stats?.lastScore != null ? 'teal' : 'neutral'}
        />
        <StatCard
          label="Skor Tertinggi"
          value={stats?.highestScore != null ? `${stats.highestScore}` : '—'}
          helper={
            stats?.avgScore != null ? `Rata-rata: ${stats.avgScore}` : 'Belum ada data'
          }
          accent={stats?.highestScore != null ? 'emerald' : 'neutral'}
        />
      </div>

      {/* Empty State for Brand-new User */}
      {isNewUser ? (
        <div className="rounded-xl border border-border bg-surface p-6 shadow-soft">
          <h2 className="text-base font-semibold text-ink">Mulai langkah pertama Anda</h2>
          <p className="mt-1.5 max-w-2xl text-sm leading-relaxed text-muted">
            Statistik belajar, kompetensi terkuat, dan rekomendasi remedial akan terisi otomatis dari aktivitas asli Anda di perangkat ini. Semua data tersimpan lokal di SQLite tanpa perlu koneksi internet.
          </p>
          <div className="mt-5 grid gap-3 sm:grid-cols-3">
        <button
          type="button"
          onClick={() => onNavigate('tryout')}
          className="md-state flex flex-col items-start rounded-2xl border border-md-outline-variant/70 bg-md-surface-container-low p-4 text-left hover:border-md-primary/60 transition-colors"
        >
          <ClipboardList className="h-5 w-5 text-md-primary" />
          <div className="mt-2.5 text-sm font-semibold text-md-on-surface">Simulasi Tryout #1</div>
          <div className="mt-0.5 text-xs text-md-on-surface-variant">110 soal · 100 menit CAT</div>
        </button>
            <button
              type="button"
              onClick={() => onNavigate('learn')}
              className="flex flex-col items-start rounded-xl border border-border bg-warm-50 p-4 text-left hover:border-teal-400 transition-colors"
            >
              <BookOpen className="h-5 w-5 text-teal-700" />
              <div className="mt-2.5 text-sm font-semibold text-ink">Mode Belajar</div>
              <div className="mt-0.5 text-xs text-muted">Pembahasan langsung per soal</div>
            </button>
            <button
              type="button"
              onClick={() => onNavigate('flashcards')}
              className="flex flex-col items-start rounded-xl border border-border bg-warm-50 p-4 text-left hover:border-teal-400 transition-colors"
            >
              <Layers className="h-5 w-5 text-teal-700" />
              <div className="mt-2.5 text-sm font-semibold text-ink">Flashcard Kisi-Kisi</div>
              <div className="mt-0.5 text-xs text-muted">Penguatan konsep cepat</div>
            </button>
          </div>
        </div>
      ) : (
        <div className="grid gap-4 lg:grid-cols-3">
          {/* Daily Goal Progress */}
          <div className="rounded-2xl border border-md-outline-variant/70 bg-md-surface-container-lowest p-5 shadow-soft lg:col-span-2">
            <div className="flex items-center justify-between gap-2">
              <div className="flex items-center gap-2 min-w-0">
                <Target className="h-4 w-4 text-md-primary shrink-0" />
                <h2 className="text-sm font-semibold text-md-on-surface truncate">Target Belajar Hari Ini</h2>
              </div>
              <button
                type="button"
                onClick={() => onNavigate('goals')}
                className="inline-flex shrink-0 items-center gap-1 text-xs font-medium text-md-primary hover:underline"
              >
                Atur target
                <ArrowRight className="h-3 w-3" />
              </button>
            </div>
            <div className="mt-4">
              <div className="flex items-baseline justify-between text-sm">
                <span className="font-medium text-md-on-surface">
                  {today?.questions_answered ?? 0} / {qGoal} soal dijawab
                </span>
                <span className="text-xs font-semibold text-md-primary tabular-nums">{qPct}%</span>
              </div>
              <div className="mt-2 h-2.5 w-full overflow-hidden rounded-full bg-md-surface-container-highest">
                <div
                  className="h-full rounded-full bg-md-primary transition-all"
                  style={{ width: `${qPct}%` }}
                />
              </div>
              <div className="mt-3 flex flex-wrap gap-x-4 gap-y-1 text-xs text-md-on-surface-variant">
                <span>Durasi: {today?.study_minutes ?? 0} / {goal?.target_minutes ?? 45} mnt</span>
                <span>Flashcard: {today?.flashcards_reviewed ?? 0} / {goal?.target_flashcards ?? 15} kartu</span>
                <span>Ditandai: {stats?.bookmarksCount ?? 0} soal</span>
              </div>
            </div>
          </div>

          {/* Competency Strength/Weakness */}
          <div className="rounded-xl border border-border bg-surface p-5 shadow-soft space-y-3">
            <h2 className="text-sm font-semibold text-ink">Ringkasan Kompetensi</h2>
            {stats?.strongestCompetency && (
              <div className="rounded-lg border border-emerald-200 bg-emerald-50/60 p-3">
                <div className="text-[11px] font-medium text-emerald-800">Terkuat</div>
                <div className="mt-0.5 text-sm font-semibold text-ink">
                  {stats.strongestCompetency.category} · {stats.strongestCompetency.competency}
                </div>
                <div className="text-xs text-emerald-700">
                  Akurasi {stats.strongestCompetency.accuracy}%
                </div>
              </div>
            )}
            {showWeakest && stats?.weakestCompetency && (
              <div className="rounded-lg border border-amber-200 bg-amber-50/60 p-3">
                <div className="text-[11px] font-medium text-amber-900">Perlu Diperkuat</div>
                <div className="mt-0.5 text-sm font-semibold text-ink">
                  {stats.weakestCompetency.category} · {stats.weakestCompetency.competency}
                </div>
                <div className="text-xs text-amber-800">
                  Akurasi {stats.weakestCompetency.accuracy}%
                </div>
              </div>
            )}
            <button
              type="button"
              onClick={onStartRemedial}
              className="md-state inline-flex h-10 w-full items-center justify-center gap-1.5 rounded-full border border-md-outline bg-md-surface-container-lowest px-4 text-xs font-semibold text-md-primary hover:bg-md-primary-container/40"
            >
              <RotateCcw className="h-3.5 w-3.5" />
              Latihan Remedial Otomatis
            </button>
          </div>
        </div>
      )}

      {/* Quick Actions & Recent Activity */}
      <div className="grid gap-4 lg:grid-cols-2">
        <div className="rounded-xl border border-border bg-surface p-5 shadow-soft">
          <h2 className="text-sm font-semibold text-ink">Akses Cepat</h2>
          <div className="mt-3 grid grid-cols-2 gap-2.5">
            <button
              type="button"
              onClick={() => onNavigate('learn')}
              className="flex items-center gap-2.5 rounded-lg border border-border px-3.5 py-3 text-left text-sm font-medium text-ink hover:border-teal-300 hover:bg-warm-50"
            >
              <BookOpen className="h-4 w-4 text-teal-700 shrink-0" />
              <span>Mode Belajar</span>
            </button>
            <button
              type="button"
              onClick={() => onNavigate('flashcards')}
              className="flex items-center gap-2.5 rounded-lg border border-border px-3.5 py-3 text-left text-sm font-medium text-ink hover:border-teal-300 hover:bg-warm-50"
            >
              <Layers className="h-4 w-4 text-teal-700 shrink-0" />
              <span>Flashcard</span>
            </button>
            <button
              type="button"
              onClick={() => onNavigate('analytics')}
              className="flex items-center gap-2.5 rounded-lg border border-border px-3.5 py-3 text-left text-sm font-medium text-ink hover:border-teal-300 hover:bg-warm-50"
            >
              <BarChart3 className="h-4 w-4 text-teal-700 shrink-0" />
              <span>Analisis Skor</span>
            </button>
            <button
              type="button"
              onClick={() => onNavigate('goals')}
              className="flex items-center gap-2.5 rounded-lg border border-border px-3.5 py-3 text-left text-sm font-medium text-ink hover:border-teal-300 hover:bg-warm-50"
            >
              <Target className="h-4 w-4 text-teal-700 shrink-0" />
              <span>Target Harian</span>
            </button>
          </div>
        </div>

        <div className="rounded-xl border border-border bg-surface p-5 shadow-soft">
          <h2 className="text-sm font-semibold text-ink">Aktivitas Terbaru</h2>
          {!stats?.recentLogs || stats.recentLogs.length === 0 ? (
            <p className="mt-3 text-sm text-muted">
              Belum ada aktivitas tercatat. Setiap sesi tryout dan latihan akan muncul di sini.
            </p>
          ) : (
            <ul className="mt-3 divide-y divide-border">
              {stats.recentLogs.map((log) => (
                <li key={log.id} className="flex items-start justify-between gap-3 py-2 text-xs">
                  <span className="text-ink leading-relaxed">{log.detail}</span>
                  <span className="shrink-0 text-muted">
                    {new Date(log.created_at).toLocaleDateString('id-ID', {
                      day: '2-digit',
                      month: 'short',
                    })}
                  </span>
                </li>
              ))}
            </ul>
          )}
        </div>
      </div>
    </div>
  );
};
