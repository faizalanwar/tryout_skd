import React, { useCallback, useEffect, useRef, useState } from 'react';
import { App } from '@capacitor/app';
import {
  ChevronLeft,
  ChevronRight,
  Clock,
  Grid,
  Send,
  X,
} from 'lucide-react';
import { QuestionView } from '../components/QuestionView';
import {
  finalizeExamAndSaveResult,
  getAllBookmarkIds,
  getExamAnswers,
  getExamSession,
  toggleBookmark,
  updateExamSessionIndex,
  upsertExamAnswer,
} from '../db/repositories';
import { getQuestionsByIds } from '../services/bankLoader';
import { calculateExamResult } from '../services/scoring';
import { formatClock, getRemainingSeconds, isExpired } from '../services/timer';
import { focusFirstInScope } from '../services/tv';
import { ExamAnswer, ExamSession, Question } from '../types';

interface ExamRunnerPageProps {
  sessionId: string;
  onExit: () => void;
  onFinished: (resultId: string) => void;
}

export const ExamRunnerPage: React.FC<ExamRunnerPageProps> = ({
  sessionId,
  onExit,
  onFinished,
}) => {
  const [session, setSession] = useState<ExamSession | null>(null);
  const [questions, setQuestions] = useState<Question[]>([]);
  const [answers, setAnswers] = useState<Map<string, ExamAnswer>>(new Map());
  const [bookmarks, setBookmarks] = useState<Set<string>>(new Set());
  const [currentIdx, setCurrentIdx] = useState(0);
  const [remainingSec, setRemainingSec] = useState(0);
  const [loading, setLoading] = useState(true);
  const [showGrid, setShowGrid] = useState(false);
  const [showSummary, setShowSummary] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const [autoSubmitError, setAutoSubmitError] = useState<string | null>(null);
  const [saveError, setSaveError] = useState<string | null>(null);

  const questionStartRef = useRef<number>(Date.now());
  const submittedRef = useRef(false);
  const autoSubmitFailedRef = useRef(false);
  const currentIdxRef = useRef(0);
  const sessionRef = useRef<ExamSession | null>(null);
  const questionsRef = useRef<Question[]>([]);
  const answersRef = useRef<Map<string, ExamAnswer>>(new Map());
  const onExitRef = useRef(onExit);
  const onFinishedRef = useRef(onFinished);

  onExitRef.current = onExit;
  onFinishedRef.current = onFinished;
  sessionRef.current = session;
  questionsRef.current = questions;
  currentIdxRef.current = currentIdx;

  const flushTimeForCurrent = useCallback(() => {
    const now = Date.now();
    const spent = Math.max(0, Math.round((now - questionStartRef.current) / 1000));
    questionStartRef.current = now;
    return spent;
  }, []);

  const performSubmit = useCallback(
    async (status: 'submitted' | 'expired', manualRetry = false) => {
      if (submittedRef.current && !manualRetry) return;
      const sess = sessionRef.current;
      const qs = questionsRef.current;
      if (!sess || qs.length === 0 || sess.status !== 'in_progress') return;
      submittedRef.current = true;
      autoSubmitFailedRef.current = false;
      setAutoSubmitError(null);
      setSubmitting(true);
      try {
        // Flush elapsed time for currently active question before scoring
        const curQ = qs[currentIdxRef.current];
        const spent = flushTimeForCurrent();
        if (curQ && spent > 0) {
          const prev = answersRef.current.get(curQ.id);
          const merged: ExamAnswer = {
            id: prev?.id ?? 0,
            session_id: sess.id,
            question_id: curQ.id,
            selected_option: prev?.selected_option ?? null,
            is_doubtful: prev?.is_doubtful ?? 0,
            time_spent_seconds: (prev?.time_spent_seconds ?? 0) + spent,
            answered_at: Date.now(),
          };
          const nextMap = new Map(answersRef.current);
          nextMap.set(curQ.id, merged);
          answersRef.current = nextMap;
          setAnswers(nextMap);
          await upsertExamAnswer(
            sess.id,
            curQ.id,
            merged.selected_option,
            merged.is_doubtful === 1,
            spent
          );
        }

        const now = Date.now();
        const endedAt = status === 'expired' ? Math.min(now, sess.deadline_at) : now;
        const { result, attempts } = calculateExamResult({
          sessionId: sess.id,
          mode: sess.mode,
          packageId: sess.package_id,
          title: sess.title,
          trackId: sess.track_id,
          questions: qs,
          answersMap: answersRef.current,
          startedAt: sess.started_at,
          endedAt,
        });
        await finalizeExamAndSaveResult(
          sess.id,
          status,
          result,
          attempts,
          result.duration_used_seconds / 60
        );
        onFinishedRef.current(result.id);
      } catch (e) {
        const msg = e instanceof Error ? e.message : String(e);
        setSubmitting(false);
        if (status === 'expired') {
          // Stop automatic retry loop on timer tick; user can retry manually
          autoSubmitFailedRef.current = true;
          setAutoSubmitError('Gagal mengirim hasil ujian otomatis: ' + msg);
        } else {
          submittedRef.current = false;
          setSaveError('Gagal menyimpan hasil ujian: ' + msg);
        }
      }
    },
    [flushTimeForCurrent]
  );

  // Load session, questions, saved answers, bookmarks
  useEffect(() => {
    let alive = true;
    (async () => {
      try {
        const sess = await getExamSession(sessionId);
        if (!sess || sess.status !== 'in_progress') {
          onExitRef.current();
          return;
        }
        const qIds = JSON.parse(sess.question_ids_json) as string[];
        const [qs, savedAns, bmSet] = await Promise.all([
          getQuestionsByIds(qIds),
          getExamAnswers(sess.id),
          getAllBookmarkIds(),
        ]);
        if (!alive) return;
        const map = new Map<string, ExamAnswer>();
        for (const a of savedAns) map.set(a.question_id, a);
        const startIdx = Math.min(Math.max(0, sess.current_index), Math.max(0, qs.length - 1));
        sessionRef.current = sess;
        questionsRef.current = qs;
        answersRef.current = map;
        currentIdxRef.current = startIdx;
        setSession(sess);
        setQuestions(qs);
        setAnswers(map);
        setBookmarks(bmSet);
        setCurrentIdx(startIdx);
        const rem = getRemainingSeconds(sess.deadline_at);
        setRemainingSec(rem);
        questionStartRef.current = Date.now();
        setLoading(false);

        if (isExpired(sess.deadline_at) && sess.status === 'in_progress') {
          await performSubmit('expired');
        }
      } catch (e) {
        if (alive) {
          alert('Gagal memuat sesi ujian: ' + String(e));
          onExitRef.current();
        }
      }
    })();
    return () => {
      alive = false;
    };
  }, [sessionId, performSubmit]);

  // Persistent timestamp timer — recalculates from deadline_at on resume/visibility change
  useEffect(() => {
    if (!session || loading) return;
    const syncClock = () => {
      if (sessionRef.current?.status !== 'in_progress') return;
      const rem = getRemainingSeconds(session.deadline_at);
      setRemainingSec(rem);
      if (rem <= 0 && !submittedRef.current && !autoSubmitFailedRef.current) {
        void performSubmit('expired');
      }
    };
    const interval = window.setInterval(syncClock, 1000);
    const onVis = () => {
      if (document.visibilityState === 'visible') syncClock();
    };
    document.addEventListener('visibilitychange', onVis);
    const appListenerPromise = App.addListener('appStateChange', (state) => {
      if (state.isActive) syncClock();
    }).catch(() => null);

    return () => {
      window.clearInterval(interval);
      document.removeEventListener('visibilitychange', onVis);
      void appListenerPromise.then((h) => h?.remove?.());
    };
  }, [session, loading, performSubmit]);

  // Close dialogs on Escape & move remote focus inside dialog on TV
  useEffect(() => {
    if (!showGrid && !showSummary) return;
    if (document.documentElement.classList.contains('is-tv')) {
      window.requestAnimationFrame(() => focusFirstInScope());
    }
    const onKey = (e: KeyboardEvent) => {
      if (e.key !== 'Escape') return;
      if (showSummary && !submitting) setShowSummary(false);
      else if (showGrid) setShowGrid(false);
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [showGrid, showSummary, submitting]);

  const goToIndex = async (idx: number) => {
    const sess = sessionRef.current;
    const qs = questionsRef.current;
    if (!sess || submitting || idx < 0 || idx >= qs.length) return;
    const prevIdx = currentIdxRef.current;
    const curQ = qs[prevIdx];
    const spent = flushTimeForCurrent();

    // Optimistic navigation
    currentIdxRef.current = idx;
    setCurrentIdx(idx);
    setShowGrid(false);

    try {
      if (curQ && spent > 0) {
        const prev = answersRef.current.get(curQ.id);
        const updated: ExamAnswer = {
          id: prev?.id ?? 0,
          session_id: sess.id,
          question_id: curQ.id,
          selected_option: prev?.selected_option ?? null,
          is_doubtful: prev?.is_doubtful ?? 0,
          time_spent_seconds: (prev?.time_spent_seconds ?? 0) + spent,
          answered_at: Date.now(),
        };
        const nextMap = new Map(answersRef.current);
        nextMap.set(curQ.id, updated);
        answersRef.current = nextMap;
        setAnswers(nextMap);
        await upsertExamAnswer(
          sess.id,
          curQ.id,
          updated.selected_option,
          updated.is_doubtful === 1,
          spent
        );
      }
      await updateExamSessionIndex(sess.id, idx);
      setSaveError(null);
    } catch (e) {
      setSaveError('Gagal menyimpan progres navigasi: ' + String(e));
    }
  };

  const handleSelectOption = async (optId: 'A' | 'B' | 'C' | 'D' | 'E') => {
    const sess = sessionRef.current;
    const q = questionsRef.current[currentIdxRef.current];
    if (!sess || !q || submitting) return;
    const spent = flushTimeForCurrent();
    const prev = answersRef.current.get(q.id);
    const updated: ExamAnswer = {
      id: prev?.id ?? 0,
      session_id: sess.id,
      question_id: q.id,
      selected_option: optId,
      is_doubtful: prev?.is_doubtful ?? 0,
      time_spent_seconds: (prev?.time_spent_seconds ?? 0) + spent,
      answered_at: Date.now(),
    };
    const nextRef = new Map(answersRef.current);
    nextRef.set(q.id, updated);
    answersRef.current = nextRef;
    setAnswers((curr) => {
      const m = new Map(curr);
      m.set(q.id, updated);
      return m;
    });
    try {
      await upsertExamAnswer(sess.id, q.id, optId, updated.is_doubtful === 1, spent);
      setSaveError(null);
    } catch (e) {
      setSaveError('Gagal menyimpan jawaban ke database lokal: ' + String(e));
    }
  };

  const handleToggleDoubtful = async () => {
    const sess = sessionRef.current;
    const q = questionsRef.current[currentIdxRef.current];
    if (!sess || !q || submitting) return;
    const prev = answersRef.current.get(q.id);
    const nextDoubt = !(prev?.is_doubtful === 1);
    const updated: ExamAnswer = {
      id: prev?.id ?? 0,
      session_id: sess.id,
      question_id: q.id,
      selected_option: prev?.selected_option ?? null,
      is_doubtful: nextDoubt ? 1 : 0,
      time_spent_seconds: prev?.time_spent_seconds ?? 0,
      answered_at: Date.now(),
    };
    const nextRef = new Map(answersRef.current);
    nextRef.set(q.id, updated);
    answersRef.current = nextRef;
    setAnswers((curr) => {
      const m = new Map(curr);
      m.set(q.id, updated);
      return m;
    });
    try {
      await upsertExamAnswer(sess.id, q.id, updated.selected_option, nextDoubt, 0);
      setSaveError(null);
    } catch (e) {
      setSaveError('Gagal menyimpan status ragu-ragu: ' + String(e));
    }
  };

  const handleToggleBookmark = async () => {
    const q = questionsRef.current[currentIdxRef.current];
    if (!q || submitting) return;
    try {
      const saved = await toggleBookmark(q);
      setBookmarks((curr) => {
        const next = new Set(curr);
        if (saved) next.add(q.id);
        else next.delete(q.id);
        return next;
      });
      setSaveError(null);
    } catch (e) {
      setSaveError('Gagal menyimpan bookmark: ' + String(e));
    }
  };

  if (loading || !session) {
    return (
      <div className="flex min-h-screen items-center justify-center bg-canvas p-6">
        <div className="text-sm text-muted">Menyiapkan ruang ujian CAT...</div>
      </div>
    );
  }

  const currentQ = questions[currentIdx];
  const currentAns = currentQ ? answers.get(currentQ.id) : undefined;
  let answeredCount = 0;
  let doubtfulCount = 0;
  for (const q of questions) {
    const a = answers.get(q.id);
    if (a?.selected_option) answeredCount++;
    if (a?.is_doubtful === 1) doubtfulCount++;
  }
  const unansweredCount = questions.length - answeredCount;
  const lowTime = remainingSec <= 300;

  return (
    <div className="flex min-h-screen w-full flex-col bg-md-surface overflow-x-clip">
      {/* MD3 Small Top App Bar — strictly NO scores/hints shown */}
      <header className="sticky top-0 z-30 border-b border-md-outline-variant/60 bg-md-surface-container px-2 py-2 sm:px-4 safe-top">
        <div className="tv-overscan mx-auto flex max-w-6xl lg:max-w-[1600px] items-center justify-between gap-2">
          <div className="flex items-center gap-1.5 sm:gap-2 min-w-0 flex-1">
            <button
              type="button"
              onClick={onExit}
              className="md-state flex h-10 w-10 shrink-0 items-center justify-center rounded-full text-md-on-surface hover:bg-md-surface-container-highest"
              title="Simpan & keluar sementara (timer tetap berjalan)"
              aria-label="Keluar sementara"
            >
              <X className="h-5 w-5" />
            </button>
            <div className="min-w-0 flex-1">
              <div className="truncate text-sm font-medium text-md-on-surface">{session.title}</div>
              <div className="truncate text-[11px] text-md-on-surface-variant">
                Terjawab {answeredCount}/{questions.length}
                {doubtfulCount > 0 ? ` · Ragu ${doubtfulCount}` : ''}
                <span className="hidden sm:inline"> · Timer tetap jalan jika keluar</span>
              </div>
            </div>
          </div>

          <div className="flex items-center gap-1.5 sm:gap-2 shrink-0">
            <div
              className={`inline-flex h-9 items-center gap-1 rounded-full px-2.5 sm:px-3 font-mono text-xs sm:text-sm font-semibold whitespace-nowrap ${
                lowTime
                  ? 'bg-md-error-container text-md-on-error-container'
                  : 'bg-md-primary-container text-md-on-primary-container'
              }`}
            >
              <Clock className="h-3.5 w-3.5 shrink-0" />
              {formatClock(remainingSec)}
            </div>
            <button
              type="button"
              disabled={submitting}
              onClick={() => setShowGrid(true)}
              aria-label="Daftar nomor soal"
              className="md-state inline-flex h-9 items-center justify-center gap-1 rounded-full border border-md-outline-variant bg-md-surface-container-lowest px-2.5 sm:px-3 text-xs font-medium text-md-on-surface hover:bg-md-surface-container-high disabled:opacity-50 lg:hidden"
            >
              <Grid className="h-4 w-4 shrink-0" />
              <span className="hidden sm:inline">Nomor</span>
            </button>
            <button
              type="button"
              disabled={submitting}
              onClick={() => setShowSummary(true)}
              className="md-state inline-flex h-9 items-center justify-center gap-1 rounded-full bg-md-primary px-3 sm:px-4 text-xs font-semibold text-md-on-primary hover:brightness-110 disabled:opacity-50 whitespace-nowrap"
            >
              <Send className="h-3.5 w-3.5 shrink-0" />
              <span className="hidden min-[380px]:inline">Selesai</span>
            </button>
          </div>
        </div>
      </header>

      {(autoSubmitError || saveError) && (
        <div className="tv-overscan mx-auto w-full max-w-6xl lg:max-w-[1600px] px-3 pt-3 sm:px-5 space-y-2">
          {autoSubmitError && (
            <div className="flex flex-wrap items-center justify-between gap-2 rounded-xl border border-rose-300 bg-rose-50 px-4 py-3 text-xs text-rose-900">
              <span>{autoSubmitError}</span>
              <button
                type="button"
                disabled={submitting}
                onClick={() => void performSubmit('expired', true)}
                className="rounded-lg bg-rose-700 px-3 py-1.5 text-xs font-semibold text-white hover:bg-rose-800 disabled:opacity-50"
              >
                {submitting ? 'Mengirim...' : 'Coba Kirim Lagi'}
              </button>
            </div>
          )}
          {saveError && (
            <div className="rounded-xl border border-amber-300 bg-amber-50 px-4 py-2.5 text-xs text-amber-950">
              {saveError}
            </div>
          )}
        </div>
      )}

        {/* Main Content */}
      <div className="tv-overscan mx-auto flex w-full max-w-6xl lg:max-w-[1600px] flex-1 gap-5 lg:gap-6 px-3 py-4 sm:px-5 pb-[calc(88px+var(--safe-bottom))]">
        {/* Question Card */}
        <div className="flex-1 min-w-0">
          {currentQ && (
            <div className="rounded-2xl border border-md-outline-variant/70 bg-md-surface-container-lowest p-4 sm:p-6 shadow-soft">
              <QuestionView
                question={currentQ}
                displayNumber={currentIdx + 1}
                selectedOption={currentAns?.selected_option ?? null}
                onSelectOption={(opt) => void handleSelectOption(opt)}
                bookmarked={bookmarks.has(currentQ.id)}
                onToggleBookmark={() => void handleToggleBookmark()}
                isDoubtful={currentAns?.is_doubtful === 1}
                onToggleDoubtful={() => void handleToggleDoubtful()}
                revealAnswer={false}
                showExplanation={false}
                readOnly={submitting}
              />
            </div>
          )}
        </div>

        {/* Desktop Number Grid Sidebar */}
        <aside className="hidden lg:block lg:w-80 xl:w-96 shrink-0">
          <div className="sticky top-[74px] rounded-2xl border border-md-outline-variant/70 bg-md-surface-container-lowest p-4 shadow-soft">
            <div className="text-xs font-semibold text-md-on-surface mb-2.5">Navigasi Nomor Soal</div>
            <div className="mb-3 flex flex-wrap gap-2 text-[11px] text-md-on-surface-variant">
              <span className="inline-flex items-center gap-1">
                <span className="h-2.5 w-2.5 rounded-full bg-md-primary" /> Dijawab ({answeredCount})
              </span>
              <span className="inline-flex items-center gap-1">
                <span className="h-2.5 w-2.5 rounded-full bg-amber-400" /> Ragu ({doubtfulCount})
              </span>
              <span className="inline-flex items-center gap-1">
                <span className="h-2.5 w-2.5 rounded-full border border-md-outline-variant bg-md-surface-container-lowest" /> Kosong ({unansweredCount})
              </span>
            </div>
            <div className="grid max-h-[60vh] grid-cols-5 gap-1.5 overflow-y-auto thin-scroll pr-1">
              {questions.map((q, idx) => {
                const a = answers.get(q.id);
                const isCur = idx === currentIdx;
                const isDoubt = a?.is_doubtful === 1;
                const isAns = Boolean(a?.selected_option);
                let cls = 'border-md-outline-variant bg-md-surface-container-lowest text-md-on-surface hover:bg-md-surface-container';
                if (isDoubt) cls = 'border-amber-500 bg-amber-400 text-md-on-surface font-semibold';
                else if (isAns) cls = 'border-md-primary bg-md-primary text-md-on-primary font-semibold';
                if (isCur) cls += ' ring-2 ring-md-on-surface ring-offset-1';
                return (
                  <button
                    key={q.id}
                    type="button"
                    disabled={submitting}
                    onClick={() => void goToIndex(idx)}
                    className={`md-state h-9 rounded-xl border text-xs disabled:opacity-50 ${cls}`}
                  >
                    {idx + 1}
                  </button>
                );
              })}
            </div>
          </div>
        </aside>
      </div>

      {/* MD3 Bottom Action Bar */}
      <footer className="fixed inset-x-0 bottom-0 z-20 border-t border-md-outline-variant/60 bg-md-surface-container px-3 py-2.5 sm:px-5 safe-bottom">
        <div className="tv-overscan mx-auto flex max-w-6xl lg:max-w-[1600px] items-center justify-between gap-2">
          <button
            type="button"
            disabled={currentIdx === 0 || submitting}
            onClick={() => void goToIndex(currentIdx - 1)}
            className="md-state inline-flex h-11 min-w-0 items-center justify-center gap-1 rounded-full border border-md-outline-variant bg-md-surface-container-lowest px-3 sm:px-5 text-xs sm:text-sm font-medium text-md-on-surface disabled:opacity-40 hover:bg-md-surface-container-high whitespace-nowrap"
          >
            <ChevronLeft className="h-4 w-4 shrink-0" />
            <span className="truncate">Sebelumnya</span>
          </button>
          <span className="shrink-0 text-xs font-medium text-md-on-surface-variant tabular-nums">
            {currentIdx + 1} / {questions.length}
          </span>
          {currentIdx < questions.length - 1 ? (
            <button
              type="button"
              disabled={submitting}
              onClick={() => void goToIndex(currentIdx + 1)}
              className="md-state inline-flex h-11 min-w-0 items-center justify-center gap-1 rounded-full bg-md-primary px-3 sm:px-5 text-xs sm:text-sm font-medium text-md-on-primary hover:brightness-110 disabled:opacity-50 whitespace-nowrap"
            >
              <span className="truncate">Berikutnya</span>
              <ChevronRight className="h-4 w-4 shrink-0" />
            </button>
          ) : (
            <button
              type="button"
              disabled={submitting}
              onClick={() => setShowSummary(true)}
              className="md-state inline-flex h-11 min-w-0 items-center justify-center gap-1 rounded-full bg-md-primary px-3 sm:px-5 text-xs sm:text-sm font-medium text-md-on-primary hover:brightness-110 disabled:opacity-50 whitespace-nowrap"
            >
              <Send className="h-4 w-4 shrink-0" />
              <span>Kumpulkan</span>
            </button>
          )}
        </div>
      </footer>

      {/* Mobile Number Grid Drawer */}
      {showGrid && (
        <div
          className="fixed inset-0 z-40 flex items-end bg-ink/40 lg:hidden"
          role="dialog"
          aria-modal="true"
          aria-label="Daftar nomor soal"
          onClick={() => setShowGrid(false)}
        >
          <div
            className="w-full max-h-[75vh] overflow-y-auto rounded-t-[28px] bg-md-surface-container-low p-5 safe-bottom shadow-card"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="mx-auto mb-3 h-1 w-8 rounded-full bg-md-outline-variant" />
            <div className="flex items-center justify-between mb-3">
              <div className="text-base font-medium text-md-on-surface">Daftar Nomor Soal</div>
              <button
                type="button"
                aria-label="Tutup daftar nomor soal"
                onClick={() => setShowGrid(false)}
                className="flex h-10 w-10 items-center justify-center rounded-full text-md-on-surface-variant hover:bg-md-surface-container-highest"
              >
                <X className="h-5 w-5" />
              </button>
            </div>
            <div className="mb-3 flex flex-wrap gap-3 text-xs text-md-on-surface-variant">
              <span className="inline-flex items-center gap-1.5">
                <span className="h-2.5 w-2.5 rounded-full bg-md-primary" /> Dijawab ({answeredCount})
              </span>
              <span className="inline-flex items-center gap-1.5">
                <span className="h-2.5 w-2.5 rounded-full bg-amber-400" /> Ragu ({doubtfulCount})
              </span>
              <span className="inline-flex items-center gap-1.5">
                <span className="h-2.5 w-2.5 rounded-full border border-md-outline-variant bg-md-surface-container-lowest" /> Kosong ({unansweredCount})
              </span>
            </div>
            <div className="grid grid-cols-5 min-[400px]:grid-cols-6 sm:grid-cols-8 gap-2">
              {questions.map((q, idx) => {
                const a = answers.get(q.id);
                const isCur = idx === currentIdx;
                const isDoubt = a?.is_doubtful === 1;
                const isAns = Boolean(a?.selected_option);
                let cls = 'border-md-outline-variant bg-md-surface-container-lowest text-md-on-surface';
                if (isDoubt) cls = 'border-amber-500 bg-amber-400 text-md-on-surface font-semibold';
                else if (isAns) cls = 'border-md-primary bg-md-primary text-md-on-primary font-semibold';
                if (isCur) cls += ' ring-2 ring-md-on-surface ring-offset-1';
                return (
                  <button
                    key={q.id}
                    type="button"
                    disabled={submitting}
                    onClick={() => void goToIndex(idx)}
                    className={`md-state h-10 rounded-xl border text-xs disabled:opacity-50 ${cls}`}
                  >
                    {idx + 1}
                  </button>
                );
              })}
            </div>
          </div>
        </div>
      )}

      {/* Pre-Submit Summary Modal */}
      {showSummary && (
        <div
          className="fixed inset-0 z-50 flex items-center justify-center bg-ink/50 p-4"
          role="dialog"
          aria-modal="true"
          aria-label="Ringkasan sebelum pengumpulan"
        >
          <div className="w-full max-w-md rounded-[28px] bg-md-surface-container-high p-6 shadow-card space-y-4">
            <h2 className="text-lg font-medium text-md-on-surface">Ringkasan Sebelum Pengumpulan</h2>
            <div className="grid grid-cols-3 gap-2 text-center">
              <div className="rounded-2xl bg-md-primary-container p-3">
                <div className="text-xl font-bold text-md-on-primary-container">{answeredCount}</div>
                <div className="text-[11px] font-medium text-md-on-primary-container">Dijawab</div>
              </div>
              <div className="rounded-2xl bg-md-tertiary-container p-3">
                <div className="text-xl font-bold text-md-on-tertiary-container">{doubtfulCount}</div>
                <div className="text-[11px] font-medium text-md-on-tertiary-container">Ragu-ragu</div>
              </div>
              <div className="rounded-2xl bg-md-surface-container-lowest p-3 border border-md-outline-variant/60">
                <div className="text-xl font-bold text-md-on-surface">{unansweredCount}</div>
                <div className="text-[11px] text-md-on-surface-variant">Kosong</div>
              </div>
            </div>
            <p className="text-xs leading-relaxed text-md-on-surface-variant">
              Sisa waktu: <strong className="text-md-on-surface">{formatClock(remainingSec)}</strong>. Setelah dikumpulkan, jawaban akan dinilai secara permanen dan pembahasan lengkap akan ditampilkan.
            </p>
            <div className="flex flex-wrap items-center justify-end gap-2 pt-1">
              <button
                type="button"
                data-tv-autofocus
                disabled={submitting}
                onClick={() => setShowSummary(false)}
                className="md-state h-10 rounded-full px-4 text-sm font-medium text-md-primary hover:bg-md-primary-container/50"
              >
                Kembali ke Soal
              </button>
              <button
                type="button"
                disabled={submitting}
                onClick={() => void performSubmit('submitted')}
                className="md-state h-10 rounded-full bg-md-primary px-5 text-sm font-medium text-md-on-primary hover:brightness-110 disabled:opacity-60"
              >
                {submitting ? 'Memproses...' : 'Kumpulkan Sekarang'}
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
