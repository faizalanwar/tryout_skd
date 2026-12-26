import React, { useEffect, useRef, useState } from 'react';
import { Bookmark, BookOpen, Play, Search, Trash2 } from 'lucide-react';
import { COMPETENCY_TAXONOMY } from '../config/regulation';
import { getBookmarks, removeBookmark } from '../db/repositories';
import { Bookmark as BookmarkType, Category } from '../types';

interface BookmarksPageProps {
  onOpenQuestion: (questionId: string) => void;
  onPracticeBookmarks: (questionIds: string[]) => void;
}

export const BookmarksPage: React.FC<BookmarksPageProps> = ({
  onOpenQuestion,
  onPracticeBookmarks,
}) => {
  const [category, setCategory] = useState<Category | 'ALL'>('ALL');
  const [competency, setCompetency] = useState<string>('ALL');
  const [search, setSearch] = useState('');
  const [list, setList] = useState<BookmarkType[]>([]);
  const [totalCount, setTotalCount] = useState(0);
  const [loading, setLoading] = useState(true);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);
  const reqIdRef = useRef(0);
  const mountedRef = useRef(true);

  useEffect(() => {
    mountedRef.current = true;
    return () => {
      mountedRef.current = false;
    };
  }, []);

  const refresh = async (overrideSearch?: string) => {
    const reqId = ++reqIdRef.current;
    const querySearch = overrideSearch !== undefined ? overrideSearch : search;
    setLoading(true);
    setErrorMsg(null);
    try {
      const [rows, allRows] = await Promise.all([
        getBookmarks({ category, competency, search: querySearch }),
        getBookmarks({ category: 'ALL', competency: 'ALL', search: '' }),
      ]);
      if (!mountedRef.current || reqId !== reqIdRef.current) return;
      setList(rows);
      setTotalCount(allRows.length);
    } catch (e) {
      if (mountedRef.current && reqId === reqIdRef.current) {
        setErrorMsg('Gagal memuat bookmark: ' + (e instanceof Error ? e.message : String(e)));
      }
    } finally {
      if (mountedRef.current && reqId === reqIdRef.current) {
        setLoading(false);
      }
    }
  };

  useEffect(() => {
    void refresh();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [category, competency]);

  const handleRemove = async (id: string) => {
    try {
      await removeBookmark(id);
      if (!mountedRef.current) return;
      setList((prev) => prev.filter((b) => b.question_id !== id));
      setTotalCount((c) => Math.max(0, c - 1));
      setErrorMsg(null);
    } catch (e) {
      if (mountedRef.current) {
        setErrorMsg('Gagal menghapus bookmark: ' + (e instanceof Error ? e.message : String(e)));
      }
    }
  };

  const comps = category === 'ALL' ? [] : COMPETENCY_TAXONOMY[category].map((c) => c.name);
  const isFiltered = category !== 'ALL' || competency !== 'ALL' || search.trim() !== '';

  return (
    <div className="space-y-5">
      <div className="flex flex-col gap-3 sm:flex-row sm:items-end sm:justify-between">
        <div>
          <h1 className="text-2xl font-semibold tracking-tight text-ink">Soal Ditandai</h1>
          <p className="mt-1 text-sm text-muted">
            Daftar soal yang Anda simpan secara permanen di SQLite lokal (
            {isFiltered ? `menampilkan ${list.length} dari ${totalCount} soal` : `${totalCount} soal`}
            ).
          </p>
        </div>
        {list.length > 0 && (
          <button
            type="button"
            onClick={() => onPracticeBookmarks(list.map((b) => b.question_id))}
            className="md-state inline-flex h-11 shrink-0 items-center justify-center gap-2 rounded-full bg-md-primary px-5 text-sm font-medium text-md-on-primary hover:brightness-110"
          >
            <Play className="h-4 w-4" />
            Latihan Soal Bookmark
          </button>
        )}
      </div>

      {/* Filters */}
      <div className="rounded-2xl border border-md-outline-variant/70 bg-md-surface-container-lowest p-4 shadow-soft flex flex-col gap-2.5 sm:flex-row">
        <select
          value={category}
          onChange={(e) => {
            setCategory(e.target.value as Category | 'ALL');
            setCompetency('ALL');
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
          onChange={(e) => setCompetency(e.target.value)}
          className="h-11 rounded-xl border border-md-outline-variant bg-md-surface-container-low px-3 text-sm text-md-on-surface disabled:opacity-60"
        >
          <option value="ALL">Semua Kompetensi</option>
          {comps.map((c) => (
            <option key={c} value={c}>
              {c}
            </option>
          ))}
        </select>

        <div className="relative flex-1 min-w-0 flex gap-2">
          <div className="relative flex-1 min-w-0">
            <Search className="absolute left-3.5 top-3.5 h-4 w-4 text-md-on-surface-variant" />
            <input
              type="text"
              value={search}
              onChange={(e) => {
                const val = e.target.value;
                setSearch(val);
                if (val === '') void refresh('');
              }}
              onKeyDown={(e) => e.key === 'Enter' && void refresh()}
              placeholder="Cari soal ditandai..."
              className="h-11 w-full rounded-full border border-md-outline-variant bg-md-surface-container-low pl-10 pr-4 text-sm text-md-on-surface focus:border-md-primary focus:outline-none"
            />
          </div>
          <button
            type="button"
            onClick={() => void refresh()}
            className="md-state h-11 shrink-0 rounded-full bg-md-primary px-5 text-sm font-medium text-md-on-primary hover:brightness-110"
          >
            Cari
          </button>
        </div>
      </div>

      {errorMsg && (
        <div className="rounded-xl border border-rose-200 bg-rose-50 px-4 py-3 text-xs text-rose-900">
          {errorMsg}
        </div>
      )}

      {loading ? (
        <div className="p-6 text-center text-sm text-muted">Memuat bookmark...</div>
      ) : list.length === 0 ? (
        <div className="rounded-xl border border-border bg-surface p-8 text-center">
          <Bookmark className="mx-auto h-8 w-8 text-muted/60" />
          <div className="mt-2 text-sm font-semibold text-ink">Belum ada soal ditandai</div>
          <p className="mt-1 text-xs text-muted">
            Tekan ikon bookmark pada soal mana pun di Mode Tryout atau Mode Belajar untuk menyimpannya di sini.
          </p>
        </div>
      ) : (
        <div className="space-y-2.5">
          {list.map((b) => (
            <div
              key={b.question_id}
              className="flex flex-col gap-3 rounded-xl border border-border bg-surface p-4 shadow-soft sm:flex-row sm:items-center sm:justify-between"
            >
              <div className="min-w-0 flex-1">
                <div className="flex flex-wrap items-center gap-2 text-xs">
                  <span className="rounded-md border border-teal-200 bg-teal-50 px-2 py-0.5 font-semibold text-teal-800">
                    {b.category}
                  </span>
                  <span className="font-medium text-ink">{b.competency}</span>
                  <span className="font-mono text-muted">{b.question_id}</span>
                </div>
                <p className="mt-1.5 text-sm text-ink line-clamp-2">{b.preview_text}</p>
              </div>
              <div className="flex items-center gap-2 shrink-0">
                <button
                  type="button"
                  onClick={() => onOpenQuestion(b.question_id)}
                  className="md-state inline-flex h-10 items-center gap-1.5 rounded-full border border-md-outline bg-md-surface-container-lowest px-4 text-xs font-medium text-md-primary hover:bg-md-primary-container/40"
                >
                  <BookOpen className="h-3.5 w-3.5" />
                  Buka Soal
                </button>
                <button
                  type="button"
                  onClick={() => void handleRemove(b.question_id)}
                  className="md-state flex h-10 w-10 items-center justify-center rounded-full border border-md-outline-variant text-md-on-surface-variant hover:border-md-error hover:bg-md-error-container hover:text-md-on-error-container"
                  aria-label="Hapus bookmark"
                >
                  <Trash2 className="h-4 w-4" />
                </button>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};
