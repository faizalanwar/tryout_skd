import React, { useEffect, useRef, useState } from 'react';
import {
  ChevronLeft,
  ChevronRight,
  RotateCcw,
  Search,
  SlidersHorizontal,
} from 'lucide-react';
import { QuestionView } from '../components/QuestionView';
import { COMPETENCY_TAXONOMY } from '../config/regulation';
import {
  getAllBookmarkIds,
  getLearningProgressMap,
  recordLearningAttempt,
  resetLearningProgress,
  toggleBookmark,
} from '../db/repositories';
import { filterQuestions, getQuestionsByIds } from '../services/bankLoader';
import { Category, Difficulty, LearningProgress, Question } from '../types';

interface LearnPageProps {
  initialQuestionIds?: string[] | null;
  initialTitle?: string;
  onClearInitial?: () => void;
}

export const LearnPage: React.FC<LearnPageProps> = ({
  initialQuestionIds,
  initialTitle,
  onClearInitial,
}) => {
  const [category, setCategory] = useState<Category | 'ALL'>('ALL');
  const [competency, setCompetency] = useState<string>('ALL');
  const [subcompetency, setSubcompetency] = useState<string>('ALL');
  const [difficulty, setDifficulty] = useState<Difficulty | 'ALL'>('ALL');
  const [statusFilter, setStatusFilter] = useState<'ALL' | 'UNSEEN' | 'WRONG' | 'FREQUENT_WRONG'>('ALL');
  const [search, setSearch] = useState('');
  const [showFilters, setShowFilters] = useState(false);

  const [questions, setQuestions] = useState<Question[]>([]);
  const [progressMap, setProgressMap] = useState<Map<string, LearningProgress>>(new Map());
  const [bookmarks, setBookmarks] = useState<Set<string>>(new Set());
  const [idx, setIdx] = useState(0);
  const [selected, setSelected] = useState<string | null>(null);
  const [revealed, setRevealed] = useState(false);
  const [loading, setLoading] = useState(true);
  const [resetting, setResetting] = useState(false);
  const [noticeMsg, setNoticeMsg] = useState<string | null>(null);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);
  const startRef = useRef<number>(Date.now());
  const reqIdRef = useRef(0);
  const mountedRef = useRef(true);

  useEffect(() => {
    mountedRef.current = true;
    return () => {
      mountedRef.current = false;
    };
  }, []);

  const loadList = async (overrideSearch?: string) => {
    const reqId = ++reqIdRef.current;
    const querySearch = overrideSearch !== undefined ? overrideSearch : search;
    setLoading(true);
    setErrorMsg(null);
    try {
      const [pm, bm] = await Promise.all([
        getLearningProgressMap(),
        getAllBookmarkIds(),
      ]);
      if (!mountedRef.current || reqId !== reqIdRef.current) return;
      setProgressMap(pm);
      setBookmarks(bm);

      let qs: Question[];
      if (initialQuestionIds && initialQuestionIds.length > 0) {
        qs = await getQuestionsByIds(initialQuestionIds);
      } else {
        const all = await filterQuestions({
          category,
          competency,
          subcompetency,
          difficulty,
          search: querySearch,
        });
        qs = all.filter((q) => {
          const p = pm.get(q.id);
          if (statusFilter === 'UNSEEN') return !p;
          if (statusFilter === 'WRONG') return Boolean(p && p.wrong_count > 0);
          if (statusFilter === 'FREQUENT_WRONG') return Boolean(p && p.wrong_count >= 2);
          return true;
        });
      }
      if (!mountedRef.current || reqId !== reqIdRef.current) return;
      setQuestions(qs);
      setIdx(0);
      setSelected(null);
      setRevealed(false);
      startRef.current = Date.now();
    } catch (e) {
      if (mountedRef.current && reqId === reqIdRef.current) {
        setErrorMsg('Gagal memuat soal: ' + (e instanceof Error ? e.message : String(e)));
      }
    } finally {
      if (mountedRef.current && reqId === reqIdRef.current) {
        setLoading(false);
      }
    }
  };

  useEffect(() => {
    void loadList();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [category, competency, subcompetency, difficulty, statusFilter, initialQuestionIds]);

  const handleChipClick = (next: {
    cat: Category | 'ALL';
    comp: string;
    sub: string;
    q: string;
  }) => {
    setCategory(next.cat);
    setCompetency(next.comp);
    setSubcompetency(next.sub);
    setSearch(next.q);
    if (
      next.cat === category &&
      next.comp === competency &&
      next.sub === subcompetency &&
      next.q !== search
    ) {
      void loadList(next.q);
    }
  };

  const currentQ = questions[idx];

  const handleSelect = async (opt: 'A' | 'B' | 'C' | 'D' | 'E') => {
    if (!currentQ || revealed) return;
    const spent = Math.max(1, Math.round((Date.now() - startRef.current) / 1000));
    setErrorMsg(null);
    setSelected(opt);
    setRevealed(true);
    try {
      await recordLearningAttempt(
        currentQ,
        opt,
        initialQuestionIds ? 'bookmark' : 'learn',
        spent
      );
      const pm = await getLearningProgressMap();
      if (mountedRef.current) setProgressMap(pm);
    } catch (e) {
      if (mountedRef.current) {
        setSelected(null);
        setRevealed(false);
        setErrorMsg('Gagal menyimpan jawaban: ' + (e instanceof Error ? e.message : String(e)));
      }
    }
  };

  const handleRepeat = () => {
    setSelected(null);
    setRevealed(false);
    startRef.current = Date.now();
  };

  const handleResetProgress = async () => {
    if (resetting) return;
    const confirmed = window.confirm(
      'Reset semua progres & riwayat sesi belajar (benar/salah & penanda salah otomatis)?\n\nSoal yang ditandai (Bookmark) dan riwayat Tryout TIDAK akan dihapus.'
    );
    if (!confirmed) return;
    setResetting(true);
    setErrorMsg(null);
    setNoticeMsg(null);
    try {
      await resetLearningProgress();
      await loadList();
      if (mountedRef.current) {
        setNoticeMsg('Progres belajar direset. Bookmark & riwayat Tryout tetap aman.');
      }
    } catch (e) {
      if (mountedRef.current) {
        setErrorMsg('Gagal mereset progres: ' + (e instanceof Error ? e.message : String(e)));
      }
    } finally {
      if (mountedRef.current) setResetting(false);
    }
  };

  const go = (nextIdx: number) => {
    if (nextIdx < 0 || nextIdx >= questions.length) return;
    setIdx(nextIdx);
    setSelected(null);
    setRevealed(false);
    startRef.current = Date.now();
  };

  const handleToggleBookmark = async () => {
    if (!currentQ) return;
    try {
      const saved = await toggleBookmark(currentQ);
      if (!mountedRef.current) return;
      setBookmarks((curr) => {
        const next = new Set(curr);
        if (saved) next.add(currentQ.id);
        else next.delete(currentQ.id);
        return next;
      });
      setErrorMsg(null);
    } catch (e) {
      if (mountedRef.current) {
        setErrorMsg('Gagal memperbarui bookmark: ' + (e instanceof Error ? e.message : String(e)));
      }
    }
  };

  const compOptions = category === 'ALL' ? [] : COMPETENCY_TAXONOMY[category].map((c) => c.name);
  const subcompOptions =
    category === 'ALL'
      ? []
      : category === 'TIU' && competency === 'Numerik'
        ? ['Berhitung', 'Deret Angka', 'Perbandingan Kuantitatif', 'Soal Cerita']
        : category === 'TIU' && competency === 'Verbal'
          ? ['Silogisme', 'Penalaran Induktif', 'Penalaran Analitis']
          : category === 'TIU' && competency === 'Figural'
            ? ['Analogi Gambar', 'Serial Gambar', 'Penalaran Matriks']
            : category === 'TWK' && competency === 'Empat Konsensus Kebangsaan'
              ? ['Pancasila', 'UUD Negara Republik Indonesia Tahun 1945', 'NKRI', 'Bhinneka Tunggal Ika']
              : [];
  const currentProg = currentQ ? progressMap.get(currentQ.id) : undefined;

  return (
    <div className="space-y-4">
      <div className="flex flex-col gap-2 sm:flex-row sm:items-end sm:justify-between">
        <div>
          <h1 className="text-2xl font-semibold tracking-tight text-ink">
            {initialTitle || 'Mode Belajar Interaktif'}
          </h1>
          <p className="mt-1 text-sm text-muted">
            Pilih jawaban untuk langsung melihat kunci, skor TKP, dan pembahasan lengkap.
          </p>
        </div>
        <div className="flex flex-wrap items-center gap-2">
          {initialQuestionIds && onClearInitial && (
            <button
              type="button"
              onClick={onClearInitial}
              className="md-state h-10 rounded-full border border-md-outline-variant bg-md-surface-container-lowest px-4 text-xs font-medium text-md-on-surface hover:bg-md-surface-container"
            >
              Semua Soal
            </button>
          )}
          <button
            type="button"
            disabled={resetting}
            onClick={() => void handleResetProgress()}
            className="md-state inline-flex h-10 items-center gap-1.5 rounded-full border border-rose-300 bg-rose-50 px-3.5 text-xs font-medium text-rose-800 hover:bg-rose-100 disabled:opacity-50"
          >
            <RotateCcw className="h-3.5 w-3.5" />
            {resetting ? 'Mereset...' : 'Reset Progress'}
          </button>
          {!initialQuestionIds && (
            <button
              type="button"
              onClick={() => setShowFilters((v) => !v)}
              className="md-state inline-flex h-10 items-center gap-1.5 rounded-full border border-md-outline-variant bg-md-surface-container-lowest px-4 text-xs font-medium text-md-on-surface hover:bg-md-surface-container"
            >
              <SlidersHorizontal className="h-3.5 w-3.5" />
              Filter Soal
            </button>
          )}
        </div>
      </div>

      {/* Filters */}
      {!initialQuestionIds && showFilters && (
        <div className="rounded-2xl border border-md-outline-variant/70 bg-md-surface-container-lowest p-4 shadow-soft space-y-3">
          <div className="grid gap-2.5 sm:grid-cols-2 lg:grid-cols-4">
            <select
              value={category}
              onChange={(e) => {
                setCategory(e.target.value as Category | 'ALL');
                setCompetency('ALL');
                setSubcompetency('ALL');
              }}
              className="h-11 rounded-xl border border-md-outline-variant bg-md-surface-container-low px-3 text-sm text-md-on-surface"
            >
              <option value="ALL">Semua Kategori</option>
              <option value="TWK">TWK</option>
              <option value="TIU">TIU</option>
              <option value="TKP">TKP</option>
            </select>

            <select
              value={competency}
              disabled={category === 'ALL'}
              onChange={(e) => {
                setCompetency(e.target.value);
                setSubcompetency('ALL');
              }}
              className="h-11 rounded-xl border border-md-outline-variant bg-md-surface-container-low px-3 text-sm text-md-on-surface disabled:opacity-60"
            >
              <option value="ALL">Semua Kompetensi</option>
              {compOptions.map((c) => (
                <option key={c} value={c}>
                  {c}
                </option>
              ))}
            </select>

            {subcompOptions.length > 0 && (
              <select
                value={subcompetency}
                onChange={(e) => setSubcompetency(e.target.value)}
                className="h-11 rounded-xl border border-md-outline-variant bg-md-surface-container-low px-3 text-sm text-md-on-surface"
              >
                <option value="ALL">Semua Subtopik</option>
                {subcompOptions.map((sc) => (
                  <option key={sc} value={sc}>
                    {sc}
                  </option>
                ))}
              </select>
            )}

            <select
              value={difficulty}
              onChange={(e) => setDifficulty(e.target.value as Difficulty | 'ALL')}
              className="h-11 rounded-xl border border-md-outline-variant bg-md-surface-container-low px-3 text-sm text-md-on-surface"
            >
              <option value="ALL">Semua Kesulitan</option>
              <option value="easy">Mudah</option>
              <option value="medium">Sedang</option>
              <option value="hard">Sulit (HOTS)</option>
            </select>

            <select
              value={statusFilter}
              onChange={(e) =>
                setStatusFilter(e.target.value as 'ALL' | 'UNSEEN' | 'WRONG' | 'FREQUENT_WRONG')
              }
              className="h-11 rounded-xl border border-md-outline-variant bg-md-surface-container-low px-3 text-sm text-md-on-surface"
            >
              <option value="ALL">Semua Status</option>
              <option value="UNSEEN">Belum Pernah Dikerjakan</option>
              <option value="WRONG">Pernah Dijawab Salah</option>
              <option value="FREQUENT_WRONG">Sering Salah (≥ 2×)</option>
            </select>
          </div>
          <div className="flex flex-wrap gap-1.5">
            {[
              { label: 'Pembagian Senilai', cat: 'TIU' as const, comp: 'Numerik', sub: 'Berhitung', q: 'Pasangan Pembagian' },
              { label: 'Induktif', cat: 'TIU' as const, comp: 'Verbal', sub: 'Penalaran Induktif', q: '' },
              { label: 'Deret Tabel', cat: 'TIU' as const, comp: 'Numerik', sub: 'Deret Angka', q: 'Deret Angka Bentuk Tabel' },
              { label: 'Optimalisasi', cat: 'TIU' as const, comp: 'Numerik', sub: 'Soal Cerita', q: 'Optimalisasi Biaya' },
              { label: 'Kecukupan Data', cat: 'TIU' as const, comp: 'Numerik', sub: 'Soal Cerita', q: 'Kecukupan Data' },
              { label: 'Silogisme', cat: 'TIU' as const, comp: 'Verbal', sub: 'Silogisme', q: '' },
              { label: 'Analitis', cat: 'TIU' as const, comp: 'Verbal', sub: 'Penalaran Analitis', q: '' },
              { label: 'Bhinneka', cat: 'TWK' as const, comp: 'Empat Konsensus Kebangsaan', sub: 'Bhinneka Tunggal Ika', q: '' },
              { label: 'Pancasila', cat: 'TWK' as const, comp: 'Empat Konsensus Kebangsaan', sub: 'Pancasila', q: '' },
            ].map((chip) => {
              const active =
                category === chip.cat &&
                competency === chip.comp &&
                subcompetency === chip.sub &&
                search === chip.q;
              return (
                <button
                  key={chip.label}
                  type="button"
                  onClick={() => {
                    if (active) {
                      handleChipClick({ cat: 'ALL', comp: 'ALL', sub: 'ALL', q: '' });
                    } else {
                      handleChipClick({ cat: chip.cat, comp: chip.comp, sub: chip.sub, q: chip.q });
                    }
                  }}
                  className={`md-state h-8 rounded-full border px-3 text-xs font-medium transition-colors ${
                    active
                      ? 'border-md-primary bg-md-secondary-container text-md-on-secondary-container font-semibold'
                      : 'border-md-outline-variant bg-md-surface-container-low text-md-on-surface-variant'
                  }`}
                >
                  {chip.label}
                </button>
              );
            })}
          </div>
          <div className="flex gap-2">
            <div className="relative flex-1 min-w-0">
              <Search className="absolute left-3.5 top-3.5 h-4 w-4 text-md-on-surface-variant" />
              <input
                type="text"
                value={search}
                onChange={(e) => {
                  const val = e.target.value;
                  setSearch(val);
                  if (val === '') void loadList('');
                }}
                onKeyDown={(e) => e.key === 'Enter' && void loadList()}
                placeholder="Cari kata kunci, indikator, atau ID soal..."
                className="h-11 w-full rounded-full border border-md-outline-variant bg-md-surface-container-low pl-10 pr-4 text-sm text-md-on-surface focus:border-md-primary focus:outline-none"
              />
            </div>
            <button
              type="button"
              onClick={() => void loadList()}
              className="md-state h-11 shrink-0 rounded-full bg-md-primary px-5 text-sm font-medium text-md-on-primary hover:brightness-110"
            >
              Cari
            </button>
          </div>
        </div>
      )}

      {noticeMsg && (
        <div className="rounded-xl border border-emerald-300 bg-emerald-50 px-4 py-3 text-xs font-medium text-emerald-900">
          {noticeMsg}
        </div>
      )}

      {errorMsg && (
        <div className="rounded-xl border border-rose-200 bg-rose-50 px-4 py-3 text-xs text-rose-900">
          {errorMsg}
        </div>
      )}

      {loading ? (
        <div className="rounded-xl border border-border bg-surface p-8 text-center text-sm text-muted">
          Memuat soal dari penyimpanan lokal...
        </div>
      ) : questions.length === 0 ? (
        <div className="rounded-xl border border-border bg-surface p-8 text-center text-sm text-muted">
          Tidak ada soal yang cocok dengan filter yang dipilih.
        </div>
      ) : (
        <>
          <div className="flex items-center justify-between text-xs text-muted">
            <span>
              Soal {idx + 1} dari {questions.length.toLocaleString('id-ID')}
            </span>
            {currentProg && (
              <span>
                Riwayat: {currentProg.correct_count} benar · {currentProg.wrong_count} salah
              </span>
            )}
          </div>

          <div className="rounded-2xl border border-md-outline-variant/70 bg-md-surface-container-lowest p-4 sm:p-6 shadow-soft">
            <QuestionView
              question={currentQ}
              displayNumber={idx + 1}
              selectedOption={selected}
              onSelectOption={(opt) => void handleSelect(opt)}
              bookmarked={bookmarks.has(currentQ.id)}
              onToggleBookmark={() => void handleToggleBookmark()}
              revealAnswer={revealed}
              showExplanation={revealed}
              readOnly={revealed}
              betweenOptionsAndExplanation={
                <div className="flex flex-nowrap items-center justify-between gap-2 pt-1">
                  <button
                    type="button"
                    disabled={idx === 0}
                    onClick={() => go(idx - 1)}
                    className="md-state inline-flex min-w-0 flex-1 h-11 items-center justify-center gap-0.5 sm:gap-1 whitespace-nowrap rounded-full border border-md-outline-variant bg-md-surface-container-lowest px-2.5 sm:px-4 text-xs sm:text-sm font-medium text-md-on-surface disabled:opacity-40 hover:bg-md-surface-container"
                  >
                    <ChevronLeft className="h-4 w-4 shrink-0" />
                    <span className="truncate">Sebelumnya</span>
                  </button>

                  {revealed && (
                    <button
                      type="button"
                      onClick={handleRepeat}
                      className="md-state inline-flex shrink-0 h-11 items-center justify-center gap-1 whitespace-nowrap rounded-full bg-md-secondary-container px-3 sm:px-4 text-xs sm:text-sm font-medium text-md-on-secondary-container hover:brightness-95"
                    >
                      <RotateCcw className="h-3.5 w-3.5 shrink-0" />
                      <span>Ulangi</span>
                    </button>
                  )}

                  <button
                    type="button"
                    disabled={idx >= questions.length - 1}
                    onClick={() => go(idx + 1)}
                    className="md-state inline-flex min-w-0 flex-1 h-11 items-center justify-center gap-0.5 sm:gap-1 whitespace-nowrap rounded-full bg-md-primary px-2.5 sm:px-4 text-xs sm:text-sm font-medium text-md-on-primary disabled:opacity-40 hover:brightness-110"
                  >
                    <span className="truncate">Berikutnya</span>
                    <ChevronRight className="h-4 w-4 shrink-0" />
                  </button>
                </div>
              }
            />
          </div>
        </>
      )}
    </div>
  );
};
