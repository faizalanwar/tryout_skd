import React, { useEffect, useMemo, useRef, useState } from 'react';
import {
  ChevronLeft,
  ChevronRight,
  Eye,
  EyeOff,
  RotateCcw,
  Search,
} from 'lucide-react';
import { QuestionView } from '../components/QuestionView';
import { COMPETENCY_TAXONOMY } from '../config/regulation';
import {
  getAllBookmarkIds,
  recordLearningAttempt,
  toggleBookmark,
} from '../db/repositories';
import { filterQuestions } from '../services/bankLoader';
import { Category, Difficulty, Question } from '../types';

const PAGE_SIZE = 15;

const QUICK_CHIPS: {
  label: string;
  cat: Category | 'ALL';
  comp: string;
  sub: string;
  q: string;
}[] = [
  { label: 'Pembagian Senilai', cat: 'TIU', comp: 'Numerik', sub: 'Berhitung', q: 'Pasangan Pembagian' },
  { label: 'Bagi = Kali', cat: 'TIU', comp: 'Numerik', sub: 'Berhitung', q: 'Pasangan Operasi Campuran' },
  { label: 'Kesamaan Kali', cat: 'TIU', comp: 'Numerik', sub: 'Berhitung', q: 'Kesamaan Perkalian' },
  { label: 'Pangkat', cat: 'TIU', comp: 'Numerik', sub: 'Berhitung', q: 'Pangkat' },
  { label: 'Estimasi', cat: 'TIU', comp: 'Numerik', sub: 'Berhitung', q: 'Estimasi' },
  { label: 'Deret Tabel', cat: 'TIU', comp: 'Numerik', sub: 'Deret Angka', q: 'Deret Angka Bentuk Tabel' },
  { label: 'Cari Suku', cat: 'TIU', comp: 'Numerik', sub: 'Deret Angka', q: 'Cari Suku dari Tabel' },
  { label: 'Optimalisasi', cat: 'TIU', comp: 'Numerik', sub: 'Soal Cerita', q: 'Optimalisasi Biaya' },
  { label: 'Kecukupan Data', cat: 'TIU', comp: 'Numerik', sub: 'Soal Cerita', q: 'Kecukupan Data' },
  { label: 'Pekerja & Hari', cat: 'TIU', comp: 'Numerik', sub: 'Soal Cerita', q: 'Perbandingan Berbalik Nilai' },
  { label: 'Berpapasan', cat: 'TIU', comp: 'Numerik', sub: 'Soal Cerita', q: 'Jarak, Kecepatan' },
  { label: 'Rasio & Usia', cat: 'TIU', comp: 'Numerik', sub: 'Perbandingan Kuantitatif', q: 'Rasio & Rata-rata' },
  { label: 'P vs Q', cat: 'TIU', comp: 'Numerik', sub: 'Perbandingan Kuantitatif', q: 'P vs Q' },
  { label: 'Silogisme', cat: 'TIU', comp: 'Verbal', sub: 'Silogisme', q: '' },
  { label: 'Induktif', cat: 'TIU', comp: 'Verbal', sub: 'Penalaran Induktif', q: '' },
  { label: 'Analitis', cat: 'TIU', comp: 'Verbal', sub: 'Penalaran Analitis', q: '' },
  { label: 'Figural', cat: 'TIU', comp: 'Figural', sub: 'ALL', q: '' },
  { label: 'Nasionalisme', cat: 'TWK', comp: 'Nasionalisme', sub: 'ALL', q: '' },
  { label: 'Integritas', cat: 'TWK', comp: 'Integritas', sub: 'ALL', q: '' },
  { label: 'Bela Negara', cat: 'TWK', comp: 'Bela Negara', sub: 'ALL', q: '' },
  { label: 'Pancasila', cat: 'TWK', comp: 'Empat Konsensus Kebangsaan', sub: 'Pancasila', q: '' },
  { label: 'UUD 1945', cat: 'TWK', comp: 'Empat Konsensus Kebangsaan', sub: 'UUD Negara Republik Indonesia Tahun 1945', q: '' },
  { label: 'NKRI', cat: 'TWK', comp: 'Empat Konsensus Kebangsaan', sub: 'NKRI', q: '' },
  { label: 'Bhinneka', cat: 'TWK', comp: 'Empat Konsensus Kebangsaan', sub: 'Bhinneka Tunggal Ika', q: '' },
  { label: 'Bahasa Indonesia', cat: 'TWK', comp: 'Bahasa Indonesia', sub: 'ALL', q: '' },
  { label: 'Pelayanan Publik', cat: 'TKP', comp: 'Pelayanan Publik', sub: 'ALL', q: '' },
  { label: 'Jejaring Kerja', cat: 'TKP', comp: 'Jejaring Kerja', sub: 'ALL', q: '' },
  { label: 'Sosial Budaya', cat: 'TKP', comp: 'Sosial Budaya', sub: 'ALL', q: '' },
  { label: 'TIK', cat: 'TKP', comp: 'Adaptasi terhadap Perkembangan TIK', sub: 'ALL', q: '' },
  { label: 'Profesionalisme', cat: 'TKP', comp: 'Profesionalisme', sub: 'ALL', q: '' },
  { label: 'Anti Radikalisme', cat: 'TKP', comp: 'Anti Radikalisme', sub: 'ALL', q: '' },
];

export const QuestionBankPage: React.FC = () => {
  const [category, setCategory] = useState<Category | 'ALL'>('ALL');
  const [competency, setCompetency] = useState<string>('ALL');
  const [subcompetency, setSubcompetency] = useState<string>('ALL');
  const [difficulty, setDifficulty] = useState<Difficulty | 'ALL'>('ALL');
  const [search, setSearch] = useState('');
  const [showAllAnswers, setShowAllAnswers] = useState(false);

  const [questions, setQuestions] = useState<Question[]>([]);
  const [bookmarks, setBookmarks] = useState<Set<string>>(new Set());
  const [page, setPage] = useState(0);
  const [loading, setLoading] = useState(true);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  const [selectedMap, setSelectedMap] = useState<Record<string, string | null>>({});
  const [revealedMap, setRevealedMap] = useState<Record<string, boolean>>({});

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
    const qStr = overrideSearch !== undefined ? overrideSearch : search;
    setLoading(true);
    setErrorMsg(null);
    try {
      const [list, bm] = await Promise.all([
        filterQuestions({ category, competency, subcompetency, difficulty, search: qStr }),
        getAllBookmarkIds(),
      ]);
      if (!mountedRef.current || reqId !== reqIdRef.current) return;
      setQuestions(list);
      setBookmarks(bm);
      setPage(0);
    } catch (e) {
      if (mountedRef.current && reqId === reqIdRef.current) {
        setErrorMsg('Gagal memuat bank soal: ' + (e instanceof Error ? e.message : String(e)));
      }
    } finally {
      if (mountedRef.current && reqId === reqIdRef.current) setLoading(false);
    }
  };

  useEffect(() => {
    void loadList();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [category, competency, subcompetency, difficulty]);

  const compOptions = category === 'ALL' ? [] : COMPETENCY_TAXONOMY[category].map((c) => c.name);
  const subcompOptions =
    category === 'ALL' || competency === 'ALL'
      ? []
      : COMPETENCY_TAXONOMY[category].find((c) => c.name === competency)?.subcompetencies ?? [];
  const visibleChips = useMemo(
    () => (category === 'ALL' ? QUICK_CHIPS : QUICK_CHIPS.filter((chip) => chip.cat === category)),
    [category]
  );

  const totalPages = Math.max(1, Math.ceil(questions.length / PAGE_SIZE));
  const slice = useMemo(
    () => questions.slice(page * PAGE_SIZE, (page + 1) * PAGE_SIZE),
    [questions, page]
  );

  const handleSelectOption = async (q: Question, opt: 'A' | 'B' | 'C' | 'D' | 'E') => {
    if (revealedMap[q.id] || showAllAnswers) return;
    setSelectedMap((m) => ({ ...m, [q.id]: opt }));
    setRevealedMap((m) => ({ ...m, [q.id]: true }));
    try {
      await recordLearningAttempt(q, opt, 'learn', 1);
    } catch {
      // non-fatal for bank browser
    }
  };

  const handleToggleBookmark = async (q: Question) => {
    try {
      const saved = await toggleBookmark(q);
      if (!mountedRef.current) return;
      setBookmarks((curr) => {
        const next = new Set(curr);
        if (saved) next.add(q.id);
        else next.delete(q.id);
        return next;
      });
    } catch (e) {
      if (mountedRef.current) {
        setErrorMsg('Gagal memperbarui bookmark: ' + (e instanceof Error ? e.message : String(e)));
      }
    }
  };

  const handleChip = (chip: (typeof QUICK_CHIPS)[number]) => {
    const isSame =
      category === chip.cat &&
      competency === chip.comp &&
      subcompetency === chip.sub &&
      search === chip.q;
    if (isSame) {
      setCategory('ALL');
      setCompetency('ALL');
      setSubcompetency('ALL');
      setSearch('');
      void loadList('');
    } else {
      setCategory(chip.cat);
      setCompetency(chip.comp);
      setSubcompetency(chip.sub);
      setSearch(chip.q);
      if (category === chip.cat && competency === chip.comp && subcompetency === chip.sub) {
        void loadList(chip.q);
      }
    }
  };

  const resetAll = () => {
    setCategory('ALL');
    setCompetency('ALL');
    setSubcompetency('ALL');
    setDifficulty('ALL');
    setSearch('');
    setSelectedMap({});
    setRevealedMap({});
    void loadList('');
  };

  return (
    <div className="space-y-4">
      <div className="flex flex-wrap items-end justify-between gap-2">
        <div>
          <h1 className="text-[22px] font-semibold tracking-tight text-md-on-surface leading-tight">
            Bank Soal
          </h1>
          <p className="mt-1 text-sm text-md-on-surface-variant">
            Filter seluruh soal, pilih jawaban interaktif, atau buka kunci &amp; pembahasan langsung.
          </p>
        </div>
        <button
          type="button"
          onClick={() => setShowAllAnswers((v) => !v)}
          className={`md-state inline-flex h-10 items-center gap-1.5 rounded-full border px-4 text-xs font-medium transition-colors ${
            showAllAnswers
              ? 'border-md-primary bg-md-primary text-md-on-primary'
              : 'border-md-outline-variant bg-md-surface-container-lowest text-md-on-surface'
          }`}
        >
          {showAllAnswers ? <EyeOff className="h-3.5 w-3.5" /> : <Eye className="h-3.5 w-3.5" />}
          {showAllAnswers ? 'Sembunyikan Kunci' : 'Tampilkan Semua Kunci'}
        </button>
      </div>

      {/* Filters */}
      <div className="rounded-2xl border border-md-outline-variant/70 bg-md-surface-container-lowest p-3.5 shadow-soft space-y-3">
        <div className="grid grid-cols-4 gap-1.5 sm:flex sm:flex-wrap">
          {(['ALL', 'TWK', 'TIU', 'TKP'] as const).map((cat) => (
            <button
              key={cat}
              type="button"
              onClick={() => {
                setCategory(cat);
                setCompetency('ALL');
                setSubcompetency('ALL');
                setSearch('');
              }}
              className={`h-9 rounded-full border px-3 text-xs font-medium transition-colors ${
                category === cat
                  ? 'border-md-primary bg-md-secondary-container text-md-on-secondary-container'
                  : 'border-md-outline-variant bg-md-surface-container-low text-md-on-surface-variant'
              }`}
            >
              {cat === 'ALL' ? 'Semua' : cat}
            </button>
          ))}
        </div>

        <div className="grid gap-2 sm:grid-cols-3">
          <select
            value={competency}
            disabled={category === 'ALL'}
            onChange={(e) => {
              setCompetency(e.target.value);
              setSubcompetency('ALL');
            }}
            className="h-10 rounded-xl border border-md-outline-variant bg-md-surface-container-low px-3 text-xs text-md-on-surface disabled:opacity-60"
          >
            <option value="ALL">Semua Kompetensi</option>
            {compOptions.map((c) => (
              <option key={c} value={c}>
                {c}
              </option>
            ))}
          </select>

          <select
            value={subcompetency}
            disabled={subcompOptions.length === 0}
            onChange={(e) => setSubcompetency(e.target.value)}
            className="h-10 rounded-xl border border-md-outline-variant bg-md-surface-container-low px-3 text-xs text-md-on-surface disabled:opacity-60"
          >
            <option value="ALL">Semua Subtopik</option>
            {subcompOptions.map((sc) => (
              <option key={sc} value={sc}>
                {sc}
              </option>
            ))}
          </select>

          <select
            value={difficulty}
            onChange={(e) => setDifficulty(e.target.value as Difficulty | 'ALL')}
            className="h-10 rounded-xl border border-md-outline-variant bg-md-surface-container-low px-3 text-xs text-md-on-surface"
          >
            <option value="ALL">Semua Kesulitan</option>
            <option value="easy">Mudah</option>
            <option value="medium">Sedang</option>
            <option value="hard">Sulit (HOTS)</option>
          </select>
        </div>

        <div className="flex flex-wrap gap-1.5">
          {visibleChips.map((chip) => {
            const active =
              category === chip.cat &&
              competency === chip.comp &&
              subcompetency === chip.sub &&
              search === chip.q;
            return (
              <button
                key={chip.label}
                type="button"
                onClick={() => handleChip(chip)}
                className={`rounded-full border px-2.5 py-1 text-[11px] font-medium transition-colors ${
                  active
                    ? 'border-md-primary bg-md-primary text-md-on-primary'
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
            <Search className="pointer-events-none absolute left-3 top-1/2 h-3.5 w-3.5 -translate-y-1/2 text-md-on-surface-variant" />
            <input
              type="text"
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              onKeyDown={(e) => {
                if (e.key === 'Enter') void loadList();
              }}
              placeholder="Cari teks soal, topik, atau ID..."
              className="h-10 w-full rounded-xl border border-md-outline-variant bg-md-surface-container-low pl-8 pr-3 text-xs text-md-on-surface"
            />
          </div>
          <button
            type="button"
            onClick={() => void loadList()}
            className="h-10 shrink-0 rounded-full bg-md-primary px-4 text-xs font-medium text-md-on-primary"
          >
            Cari
          </button>
          <button
            type="button"
            onClick={resetAll}
            title="Reset filter"
            className="flex h-10 w-10 shrink-0 items-center justify-center rounded-full border border-md-outline-variant bg-md-surface-container-low text-md-on-surface-variant"
          >
            <RotateCcw className="h-3.5 w-3.5" />
          </button>
        </div>
      </div>

      {errorMsg && (
        <div className="rounded-xl border border-red-200 bg-red-50 px-3 py-2 text-xs text-red-700">
          {errorMsg}
        </div>
      )}

      <div className="flex items-center justify-between text-xs text-md-on-surface-variant px-0.5">
        <span>
          {loading
            ? 'Memuat soal...'
            : `${questions.length.toLocaleString('id-ID')} soal ditemukan`}
        </span>
        {!loading && questions.length > 0 && (
          <span>
            Halaman {page + 1} / {totalPages}
          </span>
        )}
      </div>

      {!loading && slice.length === 0 && (
        <div className="rounded-2xl border border-md-outline-variant/70 bg-md-surface-container-lowest p-8 text-center text-sm text-md-on-surface-variant">
          Tidak ada soal yang cocok dengan filter ini.
        </div>
      )}

      {!loading && slice.length > 0 && (
        <div className="space-y-4">
          {slice.map((q, i) => {
            const isRevealed = showAllAnswers || Boolean(revealedMap[q.id]);
            const selected = selectedMap[q.id] ?? null;
            const isBookmarked = bookmarks.has(q.id);
            const globalNum = page * PAGE_SIZE + i + 1;
            return (
              <div key={q.id} className="space-y-2">
                <QuestionView
                  question={q}
                  displayNumber={globalNum}
                  selectedOption={selected}
                  bookmarked={isBookmarked}
                  onToggleBookmark={() => void handleToggleBookmark(q)}
                  revealAnswer={isRevealed}
                  showExplanation={isRevealed}
                  onSelectOption={(opt) => void handleSelectOption(q, opt)}
                />
                <div className="flex items-center justify-between gap-2 px-1">
                  <button
                    type="button"
                    onClick={() => {
                      if (showAllAnswers) return;
                      setRevealedMap((m) => ({ ...m, [q.id]: !m[q.id] }));
                    }}
                    disabled={showAllAnswers}
                    className="inline-flex h-8 items-center gap-1.5 rounded-full border border-md-outline-variant bg-md-surface-container-lowest px-3 text-[11px] font-medium text-md-primary disabled:opacity-60"
                  >
                    {isRevealed ? <EyeOff className="h-3.5 w-3.5" /> : <Eye className="h-3.5 w-3.5" />}
                    {showAllAnswers
                      ? 'Kunci Aktif (Global)'
                      : isRevealed
                        ? 'Sembunyikan Kunci'
                        : 'Lihat Kunci & Pembahasan'}
                  </button>
                  {isRevealed && selected && (
                    <button
                      type="button"
                      onClick={() => {
                        setSelectedMap((m) => ({ ...m, [q.id]: null }));
                        setRevealedMap((m) => ({ ...m, [q.id]: false }));
                      }}
                      className="inline-flex h-8 items-center gap-1 rounded-full border border-md-outline-variant px-2.5 text-[11px] text-md-on-surface-variant"
                    >
                      <RotateCcw className="h-3 w-3" />
                      Ulang
                    </button>
                  )}
                </div>
              </div>
            );
          })}

          {totalPages > 1 && (
            <div className="flex items-center justify-between gap-2 pt-2">
              <button
                type="button"
                disabled={page === 0}
                onClick={() => {
                  setPage((p) => Math.max(0, p - 1));
                  window.scrollTo(0, 0);
                }}
                className="inline-flex h-10 items-center gap-1 rounded-full border border-md-outline-variant bg-md-surface-container-lowest px-4 text-xs font-medium disabled:opacity-40"
              >
                <ChevronLeft className="h-4 w-4" />
                Sebelumnya
              </button>
              <span className="text-xs text-md-on-surface-variant">
                {page + 1} / {totalPages}
              </span>
              <button
                type="button"
                disabled={page >= totalPages - 1}
                onClick={() => {
                  setPage((p) => Math.min(totalPages - 1, p + 1));
                  window.scrollTo(0, 0);
                }}
                className="inline-flex h-10 items-center gap-1 rounded-full border border-md-outline-variant bg-md-surface-container-lowest px-4 text-xs font-medium disabled:opacity-40"
              >
                Berikutnya
                <ChevronRight className="h-4 w-4" />
              </button>
            </div>
          )}
        </div>
      )}
    </div>
  );
};
