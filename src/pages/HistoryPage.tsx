import React, { useEffect, useState } from 'react';
import { CheckCircle2, Clock, Download, Eye, XCircle } from 'lucide-react';
import { getAllExamResults } from '../db/repositories';
import { exportHistoryPdf } from '../services/pdfExport';
import { formatDurationLabel } from '../services/timer';
import { ExamResult } from '../types';

interface HistoryPageProps {
  onOpenResult: (resultId: string) => void;
}

export const HistoryPage: React.FC<HistoryPageProps> = ({ onOpenResult }) => {
  const [results, setResults] = useState<ExamResult[]>([]);
  const [loading, setLoading] = useState(true);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);
  const [msg, setMsg] = useState('');

  useEffect(() => {
    let mounted = true;
    (async () => {
      try {
        const rows = await getAllExamResults();
        if (mounted) setResults(rows);
      } catch (e) {
        if (mounted) {
          setErrorMsg('Gagal memuat riwayat ujian: ' + (e instanceof Error ? e.message : String(e)));
        }
      } finally {
        if (mounted) setLoading(false);
      }
    })();
    return () => {
      mounted = false;
    };
  }, []);

  const handleExport = async () => {
    try {
      const loc = await exportHistoryPdf(results);
      setMsg(`Laporan riwayat PDF disimpan: ${loc}`);
    } catch (e) {
      setMsg('Gagal export PDF: ' + String(e));
    }
  };

  return (
    <div className="space-y-5">
      <div className="flex flex-col gap-3 sm:flex-row sm:items-end sm:justify-between">
        <div>
          <h1 className="text-2xl font-semibold tracking-tight text-ink">Riwayat Ujian</h1>
          <p className="mt-1 text-sm text-muted">
            Seluruh hasil tryout dan latihan bersifat immutable (tidak berubah meski bank soal diperbarui).
          </p>
        </div>
        {results.length > 0 && (
          <button
            type="button"
            onClick={() => void handleExport()}
            className="md-state inline-flex h-10 shrink-0 items-center justify-center gap-1.5 rounded-full border border-md-outline bg-md-surface-container-lowest px-4 text-xs font-medium text-md-primary hover:bg-md-primary-container/40"
          >
            <Download className="h-3.5 w-3.5" />
            Export Riwayat PDF
          </button>
        )}
      </div>

      {errorMsg && (
        <div className="rounded-xl border border-rose-200 bg-rose-50 px-4 py-3 text-xs text-rose-900">
          {errorMsg}
        </div>
      )}

      {msg && (
        <div className="rounded-lg border border-teal-200 bg-teal-50 px-3 py-2 text-xs text-teal-900">
          {msg}
        </div>
      )}

      {loading ? (
        <div className="p-6 text-center text-sm text-muted">Memuat riwayat...</div>
      ) : results.length === 0 ? (
        <div className="rounded-xl border border-border bg-surface p-8 text-center">
          <Clock className="mx-auto h-8 w-8 text-muted/60" />
          <div className="mt-2 text-sm font-semibold text-ink">Belum ada riwayat ujian</div>
          <p className="mt-1 text-xs text-muted">
            Selesaikan satu paket tryout atau latihan khusus agar hasilnya tersimpan permanen di sini.
          </p>
        </div>
      ) : (
        <div className="space-y-3">
          {results.map((r) => (
            <div
              key={r.id}
              className="rounded-xl border border-border bg-surface p-4 shadow-soft hover:border-teal-300 transition-colors"
            >
              <div className="flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
                <div>
                  <div className="flex flex-wrap items-center gap-2">
                    <span className="text-sm font-semibold text-ink">{r.title}</span>
                    {r.mode === 'tryout' ? (
                      <span
                        className={`inline-flex items-center gap-1 rounded-md px-2 py-0.5 text-[11px] font-semibold ${
                          r.passed_overall
                            ? 'bg-emerald-50 text-emerald-800 border border-emerald-200'
                            : 'bg-rose-50 text-rose-800 border border-rose-200'
                        }`}
                      >
                        {r.passed_overall ? (
                          <CheckCircle2 className="h-3 w-3" />
                        ) : (
                          <XCircle className="h-3 w-3" />
                        )}
                        {r.passed_overall ? 'Lulus PG' : 'Belum PG'}
                      </span>
                    ) : (
                      <span className="inline-flex items-center gap-1 rounded-md border border-teal-200 bg-teal-50 px-2 py-0.5 text-[11px] font-semibold text-teal-800">
                        {r.mode === 'remedial' ? 'Remedial' : 'Latihan Khusus'} · Selesai
                      </span>
                    )}
                  </div>
                  <div className="mt-1 text-xs text-muted">
                    {new Date(r.completed_at).toLocaleString('id-ID')} · Durasi {formatDurationLabel(r.duration_used_seconds)}
                  </div>
                  <div className="mt-2 flex flex-wrap gap-x-4 gap-y-1 text-xs">
                    <span className="font-semibold text-teal-800">Total: {r.total_score}</span>
                    <span className="text-ink">TWK: {r.twk_score}</span>
                    <span className="text-ink">TIU: {r.tiu_score}</span>
                    <span className="text-ink">TKP: {r.tkp_score}</span>
                    <span className="text-muted">
                      B:{r.correct_count} · S:{r.wrong_count} · K:{r.unanswered_count}
                    </span>
                  </div>
                </div>
                <button
                  type="button"
                  onClick={() => onOpenResult(r.id)}
                  className="md-state inline-flex h-10 items-center justify-center gap-1.5 rounded-full border border-md-outline bg-md-surface-container-lowest px-4 text-xs font-medium text-md-primary hover:bg-md-primary-container/40 shrink-0"
                >
                  <Eye className="h-3.5 w-3.5" />
                  Lihat Hasil &amp; Review
                </button>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};
