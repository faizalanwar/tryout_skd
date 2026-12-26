import React, { useCallback, useEffect, useRef, useState } from 'react';
import { App as CapApp } from '@capacitor/app';
import { Layout, NavRoute } from './components/Layout';
import { applyTheme, getThemeMode } from './services/theme';
import { focusFirstInScope, initTvNavigation } from './services/tv';
import { getPassingTrack } from './config/regulation';
import {
  createExamSession,
  getLearningProgressMap,
  getSetting,
  getWrongQuestionIds,
} from './db/repositories';
import { getDB } from './db/sqliteService';
import { AnalyticsPage } from './pages/AnalyticsPage';
import { BookmarksPage } from './pages/BookmarksPage';
import { ExamResultPage } from './pages/ExamResultPage';
import { ExamRunnerPage } from './pages/ExamRunnerPage';
import { FlashcardsPage } from './pages/FlashcardsPage';
import { GoalsPage } from './pages/GoalsPage';
import { HistoryPage } from './pages/HistoryPage';
import { HomePage } from './pages/HomePage';
import { LearnPage } from './pages/LearnPage';
import { MorePage } from './pages/MorePage';
import { QuestionBankPage } from './pages/QuestionBankPage';
import { SettingsPage } from './pages/SettingsPage';
import { TryoutListPage } from './pages/TryoutListPage';
import { filterQuestions, loadManifest, loadPackage } from './services/bankLoader';
import { BankManifest, Category } from './types';

type ScreenState =
  | { type: 'nav'; route: NavRoute }
  | { type: 'exam'; sessionId: string }
  | { type: 'result'; resultId: string; returnRoute: NavRoute };

export function App() {
  const [ready, setReady] = useState(false);
  const [initError, setInitError] = useState<string | null>(null);
  const [manifest, setManifest] = useState<BankManifest | null>(null);
  const [screen, setScreen] = useState<ScreenState>({ type: 'nav', route: 'home' });

  // Optional contextual learn queue (from Bookmarks / single question open)
  const [learnOverride, setLearnOverride] = useState<{ ids: string[]; title: string } | null>(null);

  const screenRef = useRef<ScreenState>(screen);
  screenRef.current = screen;

  useEffect(() => {
    applyTheme(getThemeMode());
    const stopTvNav = initTvNavigation();
    const mq = window.matchMedia?.('(prefers-color-scheme: dark)');
    const onChange = () => {
      if (getThemeMode() === 'system') applyTheme('system');
    };
    mq?.addEventListener?.('change', onChange);

    const backPromise = CapApp.addListener('backButton', () => {
      // First give open dialogs a chance to close via Escape
      if (document.querySelector('[role="dialog"]')) {
        window.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape' }));
        return;
      }
      const cur = screenRef.current;
      if (cur.type === 'exam') {
        setScreen({ type: 'nav', route: 'tryout' });
      } else if (cur.type === 'result') {
        setScreen({ type: 'nav', route: cur.returnRoute });
      } else if (['history', 'analytics', 'flashcards', 'bank', 'goals', 'settings'].includes(cur.route)) {
        setScreen({ type: 'nav', route: 'more' });
      } else if (cur.route !== 'home') {
        setScreen({ type: 'nav', route: 'home' });
      } else {
        void CapApp.exitApp();
      }
    }).catch(() => null);

    (async () => {
      try {
        await getDB();
        const mf = await loadManifest();
        setManifest(mf);
        setReady(true);
      } catch (e) {
        setInitError(e instanceof Error ? e.message : String(e));
      }
    })();

    return () => {
      stopTvNav();
      mq?.removeEventListener?.('change', onChange);
      void backPromise.then((h) => h?.remove?.());
    };
  }, []);

  useEffect(() => {
    if (!ready || !document.documentElement.classList.contains('is-tv')) return;
    const id = window.requestAnimationFrame(() => focusFirstInScope());
    return () => window.cancelAnimationFrame(id);
  }, [ready, screen]);

  const navigate = useCallback((route: NavRoute) => {
    if (route !== 'learn') setLearnOverride(null);
    setScreen({ type: 'nav', route });
  }, []);

  const handleExamExit = useCallback(() => navigate('tryout'), [navigate]);
  const handleExamFinished = useCallback((resultId: string) => {
    setScreen({ type: 'result', resultId, returnRoute: 'history' });
  }, []);

  const handleStartPackage = async (packageId: string, trackId: string) => {
    try {
      const pkg = await loadPackage(packageId);
      const track = getPassingTrack(trackId);
      const now = Date.now();
      const durationSec = track.durationMinutes * 60;
      const sessionId = `SES-${packageId}-${now}`;
      await createExamSession({
        id: sessionId,
        mode: 'tryout',
        package_id: packageId,
        title: pkg.title,
        track_id: track.id,
        question_ids_json: JSON.stringify(pkg.questions.map((q) => q.id)),
        total_questions: pkg.questions.length,
        duration_seconds: durationSec,
        started_at: now,
        deadline_at: now + durationSec * 1000,
        submitted_at: null,
        status: 'in_progress',
        current_index: 0,
        created_at: now,
        updated_at: now,
      });
      setScreen({ type: 'exam', sessionId });
    } catch (e) {
      alert('Gagal memulai tryout: ' + String(e));
    }
  };

  const handleStartCustomPractice = async (opts: {
    title: string;
    category: Category | 'ALL';
    competency: string;
    count: number;
    durationMinutes: number;
    mode: 'custom_practice' | 'remedial';
    onlyWrong?: boolean;
    onlyUnseen?: boolean;
  }) => {
    try {
      let poolIds: string[] = [];
      if (opts.onlyWrong) {
        let wrongIds = await getWrongQuestionIds(false);
        if (opts.category !== 'ALL' || opts.competency !== 'ALL') {
          const candidates = await filterQuestions({
            category: opts.category,
            competency: opts.competency,
          });
          const candidateSet = new Set(candidates.map((q) => q.id));
          wrongIds = wrongIds.filter((id) => candidateSet.has(id));
        }
        if (wrongIds.length === 0) {
          alert(
            opts.category !== 'ALL' || opts.competency !== 'ALL'
              ? 'Belum ada soal salah pada filter kategori/kompetensi yang dipilih.'
              : 'Belum ada soal salah yang perlu diremedial. Selesaikan latihan atau tryout terlebih dahulu.'
          );
          return;
        }
        poolIds = wrongIds.slice(0, opts.count);
      } else {
        const pm = opts.onlyUnseen ? await getLearningProgressMap() : null;
        const candidates = await filterQuestions({
          category: opts.category,
          competency: opts.competency,
        });
        const filtered = pm ? candidates.filter((q) => !pm.has(q.id)) : candidates;
        if (filtered.length === 0) {
          alert('Tidak ada soal yang tersedia untuk filter latihan tersebut.');
          return;
        }
        // Shuffle cleanly
        const copy = [...filtered];
        for (let i = copy.length - 1; i > 0; i--) {
          const j = Math.floor(Math.random() * (i + 1));
          [copy[i], copy[j]] = [copy[j], copy[i]];
        }
        poolIds = copy.slice(0, opts.count).map((q) => q.id);
      }

      const selectedTrack = await getSetting('selected_track', 'umum');
      const track = getPassingTrack(selectedTrack);
      const now = Date.now();
      const durationSec = Math.max(60, opts.durationMinutes * 60);
      const sessionId = `SES-PRAC-${now}`;
      await createExamSession({
        id: sessionId,
        mode: opts.mode,
        package_id: opts.mode === 'remedial' ? 'REMEDIAL' : 'CUSTOM',
        title: opts.title,
        track_id: track.id,
        question_ids_json: JSON.stringify(poolIds),
        total_questions: poolIds.length,
        duration_seconds: durationSec,
        started_at: now,
        deadline_at: now + durationSec * 1000,
        submitted_at: null,
        status: 'in_progress',
        current_index: 0,
        created_at: now,
        updated_at: now,
      });
      setScreen({ type: 'exam', sessionId });
    } catch (e) {
      alert('Gagal membuat sesi latihan: ' + String(e));
    }
  };

  const handleStartRemedial = async () => {
    await handleStartCustomPractice({
      title: 'Latihan Remedial Otomatis',
      category: 'ALL',
      competency: 'ALL',
      count: 20,
      durationMinutes: 20,
      mode: 'remedial',
      onlyWrong: true,
    });
  };

  if (initError) {
    return (
      <div className="flex min-h-screen items-center justify-center bg-md-surface p-6">
        <div className="w-full max-w-md rounded-[28px] bg-md-error-container p-6 text-sm text-md-on-error-container space-y-2 shadow-soft">
          <div className="text-base font-medium">Gagal Memuat Aplikasi</div>
          <div className="text-xs leading-relaxed break-words">{initError}</div>
        </div>
      </div>
    );
  }

  if (!ready || !manifest) {
    return (
      <div className="flex min-h-screen flex-col items-center justify-center bg-md-surface p-6 gap-2">
        <div className="text-lg font-semibold text-md-on-surface tracking-tight">SKD CPNS 2026</div>
        <div className="text-xs text-md-on-surface-variant text-center">
          Menyiapkan database SQLite &amp; bank soal lokal...
        </div>
      </div>
    );
  }

  if (screen.type === 'exam') {
    return (
      <ExamRunnerPage
        sessionId={screen.sessionId}
        onExit={handleExamExit}
        onFinished={handleExamFinished}
      />
    );
  }

  if (screen.type === 'result') {
    return (
      <Layout activeRoute={screen.returnRoute} onNavigate={navigate}>
        <ExamResultPage
          resultId={screen.resultId}
          onBack={() => navigate(screen.returnRoute)}
        />
      </Layout>
    );
  }

  return (
    <Layout activeRoute={screen.route} onNavigate={navigate}>
      {screen.route === 'home' && (
        <HomePage
          onNavigate={navigate}
          onResumeSession={(sessionId) => setScreen({ type: 'exam', sessionId })}
          onStartRemedial={() => void handleStartRemedial()}
          totalBankQuestions={manifest.totalQuestions}
        />
      )}
      {screen.route === 'tryout' && (
        <TryoutListPage
          manifest={manifest}
          onStartPackage={(pkgId, tr) => void handleStartPackage(pkgId, tr)}
          onResumeSession={(sessionId) => setScreen({ type: 'exam', sessionId })}
          onStartCustomPractice={(opts) => void handleStartCustomPractice(opts)}
        />
      )}
      {screen.route === 'learn' && (
        <LearnPage
          initialQuestionIds={learnOverride?.ids ?? null}
          initialTitle={learnOverride?.title}
          onClearInitial={() => setLearnOverride(null)}
        />
      )}
      {screen.route === 'bookmarks' && (
        <BookmarksPage
          onOpenQuestion={(qId) => {
            setLearnOverride({ ids: [qId], title: 'Detail Soal Ditandai' });
            setScreen({ type: 'nav', route: 'learn' });
          }}
          onPracticeBookmarks={(ids) => {
            setLearnOverride({ ids, title: `Latihan Soal Bookmark (${ids.length} soal)` });
            setScreen({ type: 'nav', route: 'learn' });
          }}
        />
      )}
      {screen.route === 'more' && <MorePage onNavigate={navigate} />}
      {screen.route === 'history' && (
        <HistoryPage
          onOpenResult={(resultId) =>
            setScreen({ type: 'result', resultId, returnRoute: 'history' })
          }
        />
      )}
      {screen.route === 'analytics' && (
        <AnalyticsPage onStartRemedial={() => void handleStartRemedial()} />
      )}
      {screen.route === 'flashcards' && <FlashcardsPage />}
      {screen.route === 'bank' && <QuestionBankPage />}
      {screen.route === 'goals' && <GoalsPage />}
      {screen.route === 'settings' && <SettingsPage onOpenBank={() => navigate('bank')} />}
    </Layout>
  );
}

export default App;
