import React, { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import {
  Check,
  CheckCircle2,
  ChevronLeft,
  ChevronRight,
  Eye,
  RotateCcw,
  RotateCw,
  Shuffle,
  Undo2,
} from 'lucide-react';
import { renderInlineEmphasis } from '../components/ContentRenderer';
import {
  getFlashcardsWithProgress,
  seedFlashcardsIfNeeded,
  setFlashcardStatus,
} from '../db/repositories';
import { loadFlashcardsFile } from '../services/bankLoader';
import { Category, Flashcard } from '../types';

type CardStatus = 'new' | 'review' | 'mastered';
type StatusFilter = 'ALL' | CardStatus;
type CardRow = Flashcard & { status: CardStatus; review_count: number };

const CATEGORY_META: Record<
  Category,
  { badge: string; dot: string; label: string }
> = {
  TWK: {
    badge: 'bg-sky-50 text-sky-900 border-sky-200',
    dot: 'bg-sky-600',
    label: 'TWK',
  },
  TIU: {
    badge: 'bg-teal-50 text-teal-900 border-teal-200',
    dot: 'bg-teal-700',
    label: 'TIU',
  },
  TKP: {
    badge: 'bg-amber-50 text-amber-900 border-amber-200',
    dot: 'bg-amber-600',
    label: 'TKP',
  },
};

function shuffleArray<T>(items: T[]): T[] {
  const out = [...items];
  for (let i = out.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [out[i], out[j]] = [out[j], out[i]];
  }
  return out;
}

export const FlashcardsPage: React.FC = () => {
  const [cat, setCat] = useState<Category | 'ALL'>('ALL');
  const [statusFilter, setStatusFilter] = useState<StatusFilter>('ALL');
  const [allCards, setAllCards] = useState<CardRow[]>([]);
  const [deckIds, setDeckIds] = useState<string[]>([]);
  const [shuffled, setShuffled] = useState(false);
  const [idx, setIdx] = useState(0);
  const [flipped, setFlipped] = useState(false);
  const [sessionDone, setSessionDone] = useState(false);
  const [sessionStats, setSessionStats] = useState({ reviewed: 0, mastered: 0, review: 0 });
  const [lastAction, setLastAction] = useState<{
    id: string;
    prevIdx: number;
    prevStatus: CardStatus;
    prevReviewCount: number;
    status: 'review' | 'mastered';
  } | null>(null);
  const [loading, setLoading] = useState(true);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  const reqIdRef = useRef(0);
  const mountedRef = useRef(true);
  const touchStartRef = useRef<{ x: number; y: number } | null>(null);
  const swipedRef = useRef(false);

  useEffect(() => {
    mountedRef.current = true;
    return () => {
      mountedRef.current = false;
    };
  }, []);

  const buildDeck = useCallback(
    (rows: CardRow[], nextCat: Category | 'ALL', nextStatus: StatusFilter, useShuffle: boolean) => {
      const filtered = rows.filter((r) => {
        if (nextCat !== 'ALL' && r.category !== nextCat) return false;
        if (nextStatus !== 'ALL' && r.status !== nextStatus) return false;
        return true;
      });
      const ids = filtered.map((r) => r.id);
      setDeckIds(useShuffle ? shuffleArray(ids) : ids);
      setIdx(0);
      setFlipped(false);
      setSessionDone(false);
    },
    []
  );

  const loadAll = useCallback(async () => {
    const reqId = ++reqIdRef.current;
    setLoading(true);
    setErrorMsg(null);
    try {
      const seed = await loadFlashcardsFile();
      await seedFlashcardsIfNeeded(seed);
      const rows = await getFlashcardsWithProgress('ALL');
      if (!mountedRef.current || reqId !== reqIdRef.current) return;
      setAllCards(rows);
      buildDeck(rows, cat, statusFilter, shuffled);
    } catch (e) {
      if (mountedRef.current && reqId === reqIdRef.current) {
        setErrorMsg('Gagal memuat flashcard: ' + (e instanceof Error ? e.message : String(e)));
      }
    } finally {
      if (mountedRef.current && reqId === reqIdRef.current) {
        setLoading(false);
      }
    }
    // Initial load only; filter changes reuse allCards in memory
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  useEffect(() => {
    void loadAll();
  }, [loadAll]);

  const cardMap = useMemo(() => new Map(allCards.map((c) => [c.id, c])), [allCards]);

  const catCounts = useMemo(() => {
    const counts = { ALL: allCards.length, TWK: 0, TIU: 0, TKP: 0 };
    for (const c of allCards) counts[c.category]++;
    return counts;
  }, [allCards]);

  const catCards = useMemo(
    () => (cat === 'ALL' ? allCards : allCards.filter((c) => c.category === cat)),
    [allCards, cat]
  );

  const statusCounts = useMemo(() => {
    let mastered = 0;
    let review = 0;
    let fresh = 0;
    for (const c of catCards) {
      if (c.status === 'mastered') mastered++;
      else if (c.status === 'review') review++;
      else fresh++;
    }
    return { ALL: catCards.length, mastered, review, new: fresh };
  }, [catCards]);

  const deck = useMemo(
    () => deckIds.map((id) => cardMap.get(id)).filter((c): c is CardRow => Boolean(c)),
    [deckIds, cardMap]
  );

  const card = deck[idx];
  const masteredPct = statusCounts.ALL ? (statusCounts.mastered / statusCounts.ALL) * 100 : 0;
  const reviewPct = statusCounts.ALL ? (statusCounts.review / statusCounts.ALL) * 100 : 0;

  const handleSelectCat = (nextCat: Category | 'ALL') => {
    setCat(nextCat);
    setSessionStats({ reviewed: 0, mastered: 0, review: 0 });
    setLastAction(null);
    buildDeck(allCards, nextCat, statusFilter, shuffled);
  };

  const handleSelectStatus = (nextStatus: StatusFilter) => {
    setStatusFilter(nextStatus);
    setSessionStats({ reviewed: 0, mastered: 0, review: 0 });
    setLastAction(null);
    buildDeck(allCards, cat, nextStatus, shuffled);
  };

  const handleToggleShuffle = () => {
    const next = !shuffled;
    setShuffled(next);
    buildDeck(allCards, cat, statusFilter, next);
  };

  const handleRestartDeck = () => {
    setSessionStats({ reviewed: 0, mastered: 0, review: 0 });
    setLastAction(null);
    buildDeck(allCards, cat, statusFilter, shuffled);
  };

  const goPrev = useCallback(() => {
    if (idx <= 0) return;
    setFlipped(false);
    setSessionDone(false);
    setIdx((i) => Math.max(0, i - 1));
  }, [idx]);

  const goNext = useCallback(() => {
    if (idx >= deck.length - 1) return;
    setFlipped(false);
    setSessionDone(false);
    setIdx((i) => Math.min(deck.length - 1, i + 1));
  }, [idx, deck.length]);

  const mark = useCallback(
    async (st: 'review' | 'mastered') => {
      if (!card) return;
      try {
        await setFlashcardStatus(card.id, st);
        if (!mountedRef.current) return;
        setErrorMsg(null);
        setLastAction({
          id: card.id,
          prevIdx: idx,
          prevStatus: card.status,
          prevReviewCount: card.review_count,
          status: st,
        });
        setSessionStats((prev) => ({
          reviewed: prev.reviewed + 1,
          mastered: prev.mastered + (st === 'mastered' ? 1 : 0),
          review: prev.review + (st === 'review' ? 1 : 0),
        }));
        setAllCards((prev) =>
          prev.map((c) =>
            c.id === card.id ? { ...c, status: st, review_count: c.review_count + 1 } : c
          )
        );
        setFlipped(false);
        if (idx >= deck.length - 1) {
          setSessionDone(true);
        } else {
          setIdx((i) => i + 1);
        }
      } catch (e) {
        if (mountedRef.current) {
          setErrorMsg('Gagal menyimpan status kartu: ' + (e instanceof Error ? e.message : String(e)));
        }
      }
    },
    [card, idx, deck.length]
  );

  const handleUndo = useCallback(async () => {
    if (!lastAction) return;
    const action = lastAction;
    setLastAction(null);
    try {
      await setFlashcardStatus(action.id, action.prevStatus);
    } catch {
      // Keep UI responsive; DB remains consistent on next reload
    }
    if (!mountedRef.current) return;
    setAllCards((prev) =>
      prev.map((c) =>
        c.id === action.id
          ? { ...c, status: action.prevStatus, review_count: action.prevReviewCount }
          : c
      )
    );
    setSessionStats((prev) => ({
      reviewed: Math.max(0, prev.reviewed - 1),
      mastered: Math.max(0, prev.mastered - (action.status === 'mastered' ? 1 : 0)),
      review: Math.max(0, prev.review - (action.status === 'review' ? 1 : 0)),
    }));
    setSessionDone(false);
    setFlipped(true);
    setIdx(Math.min(action.prevIdx, Math.max(0, deck.length - 1)));
  }, [lastAction, deck.length]);

  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      const target = e.target as HTMLElement | null;
      if (target && ['INPUT', 'TEXTAREA', 'SELECT'].includes(target.tagName)) return;
      if (loading || !card || sessionDone) return;
      if (e.key === ' ' || e.key === 'ArrowUp' || e.key === 'ArrowDown') {
        if (document.documentElement.classList.contains('is-tv') && e.key !== ' ') return;
        e.preventDefault();
        setFlipped((f) => !f);
      } else if (e.key === 'ArrowLeft') {
        if (document.documentElement.classList.contains('is-tv')) return;
        e.preventDefault();
        goPrev();
      } else if (e.key === 'ArrowRight') {
        if (document.documentElement.classList.contains('is-tv')) return;
        e.preventDefault();
        goNext();
      } else if (e.key === '1' && flipped) {
        e.preventDefault();
        void mark('review');
      } else if (e.key === '2' && flipped) {
        e.preventDefault();
        void mark('mastered');
      } else if ((e.key === 'z' || e.key === 'Z') && lastAction) {
        e.preventDefault();
        void handleUndo();
      }
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, [loading, card, sessionDone, flipped, goPrev, goNext, mark, lastAction, handleUndo]);

  const onTouchStart = (e: React.TouchEvent) => {
    const t = e.touches[0];
    touchStartRef.current = { x: t.clientX, y: t.clientY };
    swipedRef.current = false;
  };

  const onTouchEnd = (e: React.TouchEvent) => {
    const start = touchStartRef.current;
    touchStartRef.current = null;
    if (!start) return;
    const t = e.changedTouches[0];
    const dx = t.clientX - start.x;
    const dy = t.clientY - start.y;
    if (Math.abs(dx) > 56 && Math.abs(dx) > Math.abs(dy) * 1.4) {
      swipedRef.current = true;
      if (dx < 0) goNext();
      else goPrev();
    }
  };

  const onCardClick = () => {
    if (swipedRef.current) {
      swipedRef.current = false;
      return;
    }
    setFlipped((f) => !f);
  };

  const statusChips: { key: StatusFilter; label: string; count: number; tone: string }[] = [
    { key: 'ALL', label: 'Semua', count: statusCounts.ALL, tone: 'bg-md-primary' },
    { key: 'new', label: 'Baru', count: statusCounts.new, tone: 'bg-md-outline' },
    { key: 'review', label: 'Ulang', count: statusCounts.review, tone: 'bg-amber-500' },
    { key: 'mastered', label: 'Hafal', count: statusCounts.mastered, tone: 'bg-emerald-600' },
  ];

  const meta = card ? CATEGORY_META[card.category] : null;

  return (
    <div className="mx-auto max-w-2xl lg:max-w-3xl space-y-3">
      {/* Compact Header */}
      <div className="space-y-2">
        <div className="flex items-baseline justify-between gap-2">
          <h1 className="text-[22px] font-semibold tracking-tight text-md-on-surface leading-tight">
            Flashcard
          </h1>
          <span className="text-[11px] font-medium text-md-on-surface-variant">
            {statusCounts.mastered}/{statusCounts.ALL} hafal ({Math.round(masteredPct)}%)
          </span>
        </div>

        {/* Category segmented grid — zero horizontal scroll */}
        <div className="grid grid-cols-4 gap-1.5">
          {(['ALL', 'TWK', 'TIU', 'TKP'] as const).map((c) => {
            const active = cat === c;
            return (
              <button
                key={c}
                type="button"
                onClick={() => handleSelectCat(c)}
                className={`md-state inline-flex h-9 min-w-0 items-center justify-center gap-1 rounded-full border px-1.5 text-[11px] font-medium transition-colors ${
                  active
                    ? 'border-md-primary bg-md-secondary-container text-md-on-secondary-container font-semibold'
                    : 'border-md-outline-variant bg-md-surface-container-lowest text-md-on-surface-variant'
                }`}
              >
                <span className="truncate">{c === 'ALL' ? 'Semua' : c}</span>
                <span
                  className={`shrink-0 rounded-full px-1 py-0.5 text-[9px] leading-none tabular-nums ${
                    active
                      ? 'bg-md-primary/15 text-md-on-secondary-container'
                      : 'bg-md-surface-container text-md-on-surface-variant'
                  }`}
                >
                  {catCounts[c]}
                </span>
              </button>
            );
          })}
        </div>
      </div>

      {/* Compact mastery progress + 4-col status pills (no horizontal scroll) */}
      <div className="md-card p-2.5 shadow-soft space-y-2">
        <div className="flex h-1.5 w-full overflow-hidden rounded-full bg-md-surface-container">
          <div
            className="h-full bg-emerald-600 transition-all duration-300"
            style={{ width: `${masteredPct}%` }}
          />
          <div
            className="h-full bg-amber-500 transition-all duration-300"
            style={{ width: `${reviewPct}%` }}
          />
        </div>

        <div className="grid grid-cols-4 gap-1">
          {statusChips.map((chip) => {
            const active = statusFilter === chip.key;
            return (
              <button
                key={chip.key}
                type="button"
                onClick={() => handleSelectStatus(chip.key)}
                className={`inline-flex h-8 min-w-0 items-center justify-center gap-1 rounded-full px-1.5 text-[11px] font-medium transition-colors ${
                  active
                    ? 'bg-md-primary text-md-on-primary'
                    : 'bg-md-surface-container-low text-md-on-surface-variant'
                }`}
              >
                <span className={`h-1.5 w-1.5 shrink-0 rounded-full ${active ? 'bg-white' : chip.tone}`} />
                <span className="truncate">{chip.label}</span>
                <span className="shrink-0 text-[10px] opacity-85 tabular-nums">{chip.count}</span>
              </button>
            );
          })}
        </div>
      </div>

      {errorMsg && (
        <div className="rounded-xl border border-rose-200 bg-rose-50 px-4 py-3 text-xs text-rose-900">
          {errorMsg}
        </div>
      )}

      {loading ? (
        <div className="md-card flex min-h-[300px] items-center justify-center text-sm text-muted">
          Memuat flashcard...
        </div>
      ) : deck.length === 0 ? (
        <div className="md-card p-8 text-center space-y-3">
          <div className="mx-auto flex h-11 w-11 items-center justify-center rounded-full bg-md-surface-container text-muted">
            <CheckCircle2 className="h-5 w-5" />
          </div>
          <div className="text-sm font-semibold text-ink">
            Tidak ada kartu pada filter ini
          </div>
          <p className="text-xs text-muted">
            {statusFilter === 'review'
              ? 'Belum ada kartu yang ditandai perlu diulang.'
              : statusFilter === 'new'
                ? 'Semua kartu pada kategori ini sudah pernah diulas.'
                : 'Ubah filter kategori atau status untuk mulai belajar.'}
          </p>
          {statusFilter !== 'ALL' && (
            <button
              type="button"
              onClick={() => handleSelectStatus('ALL')}
              className="md-state inline-flex h-9 items-center rounded-full bg-md-secondary-container px-4 text-xs font-semibold text-md-on-secondary-container"
            >
              Tampilkan Semua Kartu
            </button>
          )}
        </div>
      ) : sessionDone ? (
        <div className="md-card p-7 text-center shadow-card space-y-4">
          <div className="mx-auto flex h-12 w-12 items-center justify-center rounded-full bg-emerald-100 text-emerald-700">
            <CheckCircle2 className="h-6 w-6" />
          </div>
          <div className="space-y-1">
            <h2 className="text-lg font-semibold text-ink">Sesi Selesai!</h2>
            <p className="text-sm text-muted">
              Kamu sudah sampai di akhir dek ({deck.length} kartu).
            </p>
          </div>
          <div className="mx-auto grid max-w-xs grid-cols-3 gap-2">
            <div className="rounded-xl bg-md-surface-container-low p-2.5">
              <div className="text-base font-semibold text-ink">{sessionStats.reviewed}</div>
              <div className="text-[11px] text-muted">Diulas</div>
            </div>
            <div className="rounded-xl bg-emerald-50 p-2.5">
              <div className="text-base font-semibold text-emerald-800">{sessionStats.mastered}</div>
              <div className="text-[11px] text-emerald-700">Dikuasai</div>
            </div>
            <div className="rounded-xl bg-amber-50 p-2.5">
              <div className="text-base font-semibold text-amber-800">{sessionStats.review}</div>
              <div className="text-[11px] text-amber-700">Ulang</div>
            </div>
          </div>
          <div className="flex flex-wrap items-center justify-center gap-2 pt-1">
            {statusCounts.review > 0 && (
              <button
                type="button"
                onClick={() => handleSelectStatus('review')}
                className="md-state h-10 rounded-full bg-md-tertiary-container px-5 text-xs font-semibold text-md-on-tertiary-container"
              >
                Ulangi yang Belum Hafal ({statusCounts.review})
              </button>
            )}
            <button
              type="button"
              onClick={handleRestartDeck}
              className="md-state inline-flex h-10 items-center gap-1.5 rounded-full bg-md-primary px-5 text-xs font-semibold text-md-on-primary"
            >
              <RotateCcw className="h-3.5 w-3.5" />
              Mulai Ulang Dek
            </button>
          </div>
        </div>
      ) : card && meta ? (
        <div className="space-y-4">
          {/* Toolbar */}
          <div className="flex items-center justify-between gap-2 text-xs">
            <div className="inline-flex items-center gap-2 text-muted">
              <span className="font-semibold text-ink">
                {idx + 1} / {deck.length}
              </span>
              {card.review_count > 0 && (
                <span className="rounded-full bg-md-surface-container px-2 py-0.5 text-[10px]">
                  {card.review_count}× diulas
                </span>
              )}
            </div>

            <div className="flex items-center gap-1.5">
              {lastAction && (
                <button
                  type="button"
                  onClick={handleUndo}
                  title="Kembali ke kartu sebelumnya (Z)"
                  className="md-state inline-flex h-8 items-center gap-1 rounded-full border border-md-outline-variant bg-md-surface-container-lowest px-2.5 text-[11px] font-medium text-ink"
                >
                  <Undo2 className="h-3.5 w-3.5" />
                  Batal
                </button>
              )}
              <button
                type="button"
                onClick={handleToggleShuffle}
                aria-pressed={shuffled}
                className={`md-state inline-flex h-8 items-center gap-1 rounded-full border px-2.5 text-[11px] font-medium transition-colors ${
                  shuffled
                    ? 'border-md-primary bg-md-secondary-container text-md-on-secondary-container'
                    : 'border-md-outline-variant bg-md-surface-container-lowest text-muted hover:text-ink'
                }`}
              >
                <Shuffle className="h-3.5 w-3.5" />
                Acak
              </button>
              <button
                type="button"
                onClick={handleRestartDeck}
                title="Mulai ulang dek"
                className="md-state inline-flex h-8 w-8 items-center justify-center rounded-full border border-md-outline-variant bg-md-surface-container-lowest text-muted hover:text-ink"
              >
                <RotateCcw className="h-3.5 w-3.5" />
              </button>
            </div>
          </div>

          {/* 3D Flip Card with subtle deck stack */}
          <div className="relative pb-2.5">
            {deck.length - idx > 2 && (
              <div
                aria-hidden="true"
                className="absolute inset-x-5 bottom-0 top-4 rounded-2xl border border-md-outline-variant/60 bg-md-surface-container/60"
              />
            )}
            {deck.length - idx > 1 && (
              <div
                aria-hidden="true"
                className="absolute inset-x-2.5 bottom-1.5 top-2 rounded-2xl border border-md-outline-variant/80 bg-md-surface-container-low"
              />
            )}

            <div
              className="fc-scene relative"
              onTouchStart={onTouchStart}
              onTouchEnd={onTouchEnd}
            >
              <div
                role="button"
                tabIndex={0}
                aria-pressed={flipped}
                aria-label={flipped ? 'Kartu jawaban, ketuk untuk kembali ke pertanyaan' : 'Kartu pertanyaan, ketuk untuk melihat jawaban'}
                onClick={onCardClick}
                onKeyDown={(e) => {
                  if (e.key === 'Enter' || e.key === ' ') {
                    e.preventDefault();
                    setFlipped((f) => !f);
                  }
                }}
                className={`fc-card cursor-pointer select-none focus:outline-none focus-visible:ring-2 focus-visible:ring-md-primary rounded-2xl ${
                  flipped ? 'is-flipped' : ''
                }`}
              >
                {/* FRONT */}
                <div className="fc-face flex min-h-[240px] flex-col justify-between rounded-2xl border border-md-outline-variant bg-md-surface-container-lowest p-4 sm:p-5 shadow-card">
                  <div className="flex items-center justify-between gap-2">
                    <span
                      className={`inline-flex min-w-0 items-center gap-1.5 rounded-full border px-2.5 py-0.5 text-[11px] font-semibold ${meta.badge}`}
                    >
                      <span className={`h-1.5 w-1.5 shrink-0 rounded-full ${meta.dot}`} />
                      <span className="truncate">{card.category} · {card.competency}</span>
                    </span>
                    <StatusPill status={card.status} />
                  </div>

                  <div className="my-4 space-y-1.5">
                    <div className="text-[10px] font-semibold uppercase tracking-wider text-muted">
                      Pertanyaan
                    </div>
                    <div className="text-[17px] sm:text-[1.15rem] font-semibold leading-snug text-ink">
                      {renderInlineEmphasis(card.front)}
                    </div>
                  </div>

                  <div className="flex items-center justify-between text-[11px] text-muted">
                    <span className="inline-flex items-center gap-1.5">
                      <RotateCw className="h-3.5 w-3.5" />
                      Ketuk kartu untuk balik
                    </span>
                    <span className="hidden sm:inline">Spasi · ← →</span>
                    <span className="sm:hidden">Geser ← →</span>
                  </div>
                </div>

                {/* BACK */}
                <div className="fc-face fc-back flex min-h-[240px] flex-col justify-between rounded-2xl border border-teal-200 bg-gradient-to-b from-teal-50/80 to-white p-4 sm:p-5 shadow-card">
                  <div className="flex items-center justify-between gap-2">
                    <span className="inline-flex items-center gap-1.5 rounded-full border border-teal-200 bg-white px-2.5 py-1 text-[11px] font-semibold text-teal-800">
                      Jawaban · {card.competency}
                    </span>
                    <StatusPill status={card.status} />
                  </div>

                  <div className="my-5 space-y-3.5">
                    <div className="rounded-xl border border-teal-200/80 bg-white/90 p-3.5">
                      <div className="mb-1 text-[10px] font-semibold uppercase tracking-wider text-teal-700">
                        Inti Jawaban
                      </div>
                      <div className="text-base sm:text-[1.08rem] font-semibold leading-snug text-teal-900">
                        {renderInlineEmphasis(card.back)}
                      </div>
                    </div>

                    <div className="px-0.5">
                      <div className="mb-1 text-[10px] font-semibold uppercase tracking-wider text-muted">
                        Catatan & Trik
                      </div>
                      <p className="text-sm leading-relaxed text-ink">
                        {renderInlineEmphasis(card.explanation)}
                      </p>
                    </div>
                  </div>

                  <div className="flex items-center justify-between text-[11px] text-muted">
                    <span className="inline-flex items-center gap-1.5">
                      <RotateCw className="h-3.5 w-3.5" />
                      Ketuk untuk lihat soal
                    </span>
                    <span className="hidden sm:inline">1 Ulang · 2 Hafal</span>
                  </div>
                </div>
              </div>
            </div>
          </div>

          {/* Position indicator bar */}
          <div className="h-1 w-full overflow-hidden rounded-full bg-md-surface-container">
            <div
              className="h-full rounded-full bg-md-primary transition-all duration-300"
              style={{ width: `${((idx + 1) / deck.length) * 100}%` }}
            />
          </div>

          {/* Action bar: reveal first, rate after flip */}
          {!flipped ? (
            <div className="flex items-center gap-2.5">
              <button
                type="button"
                disabled={idx === 0}
                onClick={goPrev}
                aria-label="Kartu sebelumnya"
                className="md-state flex h-12 w-12 shrink-0 items-center justify-center rounded-full border border-md-outline-variant bg-md-surface-container-lowest text-md-on-surface disabled:opacity-35"
              >
                <ChevronLeft className="h-5 w-5" />
              </button>
              <button
                type="button"
                onClick={() => setFlipped(true)}
                className="md-state inline-flex h-12 flex-1 items-center justify-center gap-2 rounded-full bg-md-primary px-5 text-sm font-semibold text-md-on-primary shadow-soft hover:brightness-105"
              >
                <Eye className="h-4 w-4" />
                Lihat Jawaban
              </button>
              <button
                type="button"
                disabled={idx >= deck.length - 1}
                onClick={goNext}
                aria-label="Kartu berikutnya"
                className="md-state flex h-12 w-12 shrink-0 items-center justify-center rounded-full border border-md-outline-variant bg-md-surface-container-lowest text-md-on-surface disabled:opacity-35"
              >
                <ChevronRight className="h-5 w-5" />
              </button>
            </div>
          ) : (
            <div className="space-y-2.5">
              <div className="grid grid-cols-2 gap-2.5">
                <button
                  type="button"
                  onClick={() => void mark('review')}
                  className="md-state inline-flex h-12 items-center justify-center gap-1.5 rounded-full bg-md-tertiary-container px-4 text-sm font-semibold text-md-on-tertiary-container hover:brightness-95"
                >
                  <RotateCcw className="h-4 w-4" />
                  <span>Perlu Diulang</span>
                </button>
                <button
                  type="button"
                  onClick={() => void mark('mastered')}
                  className="md-state inline-flex h-12 items-center justify-center gap-1.5 rounded-full bg-emerald-700 px-4 text-sm font-semibold text-white hover:bg-emerald-800"
                >
                  <Check className="h-4 w-4" />
                  <span>Sudah Dikuasai</span>
                </button>
              </div>
              <div className="flex items-center justify-between">
                <button
                  type="button"
                  disabled={idx === 0}
                  onClick={goPrev}
                  className="md-state inline-flex h-9 items-center gap-1 rounded-full px-3 text-xs font-medium text-muted hover:text-ink disabled:opacity-35"
                >
                  <ChevronLeft className="h-4 w-4" />
                  Sebelumnya
                </button>
                <button
                  type="button"
                  disabled={idx >= deck.length - 1}
                  onClick={goNext}
                  className="md-state inline-flex h-9 items-center gap-1 rounded-full px-3 text-xs font-medium text-muted hover:text-ink disabled:opacity-35"
                >
                  Lewati
                  <ChevronRight className="h-4 w-4" />
                </button>
              </div>
            </div>
          )}
        </div>
      ) : null}
    </div>
  );
};

const StatusPill: React.FC<{ status: CardStatus }> = ({ status }) => {
  if (status === 'mastered') {
    return (
      <span className="inline-flex items-center gap-1 rounded-full bg-emerald-50 px-2 py-0.5 text-[10px] font-semibold text-emerald-700">
        <Check className="h-3 w-3" />
        Dikuasai
      </span>
    );
  }
  if (status === 'review') {
    return (
      <span className="inline-flex items-center gap-1 rounded-full bg-amber-50 px-2 py-0.5 text-[10px] font-semibold text-amber-800">
        Perlu ulang
      </span>
    );
  }
  return (
    <span className="inline-flex items-center rounded-full bg-md-surface-container px-2 py-0.5 text-[10px] font-medium text-muted">
      Baru
    </span>
  );
};
