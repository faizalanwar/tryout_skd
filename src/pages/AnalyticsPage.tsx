import React, { useEffect, useState } from 'react';
import { BarChart3, RotateCcw } from 'lucide-react';
import { StatCard } from '../components/StatCard';
import { getPassingTrack } from '../config/regulation';
import { getDetailedAnalytics, getSetting } from '../db/repositories';
import { Category } from '../types';

interface AnalyticsPageProps {
  onStartRemedial: () => void;
}

export const AnalyticsPage: React.FC<AnalyticsPageProps> = ({ onStartRemedial }) => {
  const [data, setData] = useState<Awaited<ReturnType<typeof getDetailedAnalytics>> | null>(null);
  const [trackId, setTrackId] = useState('umum');
  const [loading, setLoading] = useState(true);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  useEffect(() => {
    let mounted = true;
    (async () => {
      try {
        const [analytics, tr] = await Promise.all([
          getDetailedAnalytics(),
          getSetting('selected_track', 'umum'),
        ]);
        if (!mounted) return;
        setData(analytics);
        setTrackId(tr);
      } catch (e) {
        if (mounted) {
          setErrorMsg('Gagal memuat analisis: ' + (e instanceof Error ? e.message : String(e)));
        }
      } finally {
        if (mounted) setLoading(false);
      }
    })();
    return () => {
      mounted = false;
    };
  }, []);

  if (loading) return <div className="p-6 text-sm text-muted">Menghitung analisis...</div>;
  if (errorMsg) {
    return (
      <div className="rounded-xl border border-rose-200 bg-rose-50 px-4 py-3 text-xs text-rose-900">
        {errorMsg}
      </div>
    );
  }
  if (!data || data.totalAttempts === 0) {
    return (
      <div className="space-y-5">
        <h1 className="text-2xl font-semibold tracking-tight text-ink">Analisis Performa</h1>
        <div className="rounded-xl border border-border bg-surface p-8 text-center">
          <BarChart3 className="mx-auto h-8 w-8 text-muted/60" />
          <div className="mt-2 text-sm font-semibold text-ink">Belum ada data analisis</div>
          <p className="mt-1 text-xs text-muted">
            Kerjakan minimal satu sesi belajar atau tryout untuk melihat grafik perkembangan skor, akurasi kompetensi, dan rekomendasi remedial.
          </p>
        </div>
      </div>
    );
  }

  const catPct = (cat: Category) => {
    const c = data.byCategory[cat];
    if (cat === 'TKP') return c.maxSum > 0 ? Math.round((c.scoreSum / c.maxSum) * 100) : 0;
    return c.total > 0 ? Math.round((c.correct / c.total) * 100) : 0;
  };

  const track = getPassingTrack(trackId);
  const refLineScore =
    track.totalMin ??
    ((track.twkMin ?? 0) + (track.tiuMin ?? 0) + (track.tkpMin ?? 0) || 311);
  const yTicks = Array.from(new Set([0, refLineScore, 550])).sort((a, b) => a - b);

  const trend = data.scoreTrend;
  const svgW = 540;
  const svgH = 180;
  const padX = 38;
  const padY = 22;
  const maxTrend = 550;
  const points = trend.map((t, i) => {
    const x =
      trend.length === 1
        ? svgW / 2
        : padX + (i / (trend.length - 1)) * (svgW - padX * 2);
    const y = svgH - padY - (t.total / maxTrend) * (svgH - padY * 2);
    return { x, y, ...t };
  });
  const polyline = points.map((p) => `${p.x.toFixed(1)},${p.y.toFixed(1)}`).join(' ');
  const labelStep = points.length > 6 ? Math.ceil(points.length / 6) : 1;

  return (
    <div className="space-y-6">
      <div className="flex flex-col gap-3 sm:flex-row sm:items-end sm:justify-between">
        <div>
          <h1 className="text-2xl font-semibold tracking-tight text-ink">Analisis Performa</h1>
          <p className="mt-1 text-sm text-muted">
            Dihitung langsung dari {data.totalAttempts} percobaan jawaban tersimpan di perangkat ini.
          </p>
        </div>
        {data.remedialCount > 0 && (
          <button
            type="button"
            onClick={onStartRemedial}
            className="md-state inline-flex h-10 shrink-0 items-center justify-center gap-1.5 rounded-full bg-md-tertiary px-5 text-sm font-medium text-md-on-tertiary hover:brightness-110"
          >
            <RotateCcw className="h-4 w-4" />
            Remedial ({data.remedialCount} soal)
          </button>
        )}
      </div>

      {/* Category Accuracy */}
      <div className="grid grid-cols-2 gap-3 lg:grid-cols-4">
        <StatCard label="Akurasi TWK" value={`${catPct('TWK')}%`} helper={`${data.byCategory.TWK.correct}/${data.byCategory.TWK.total} benar`} accent="teal" />
        <StatCard label="Akurasi TIU" value={`${catPct('TIU')}%`} helper={`${data.byCategory.TIU.correct}/${data.byCategory.TIU.total} benar`} accent="teal" />
        <StatCard label="Skor Relatif TKP" value={`${catPct('TKP')}%`} helper={`${data.byCategory.TKP.scoreSum}/${data.byCategory.TKP.maxSum} poin`} accent="amber" />
        <StatCard label="Rata-rata Waktu" value={`${data.avgTimePerQuestion} dtk`} helper={`per soal · kosong: ${data.unansweredTotal}`} />
      </div>

      {/* Score Trend SVG Chart */}
      {trend.length > 0 && (
        <div className="rounded-xl border border-border bg-surface p-5 shadow-soft">
          <h2 className="text-sm font-semibold text-ink mb-3">Perkembangan Skor Tryout</h2>
          <div className="overflow-x-auto">
            <svg
              viewBox={`0 0 ${svgW} ${svgH}`}
              role="img"
              aria-label={`Grafik perkembangan skor tryout (${trend.length} sesi), garis acuan ${refLineScore} poin`}
              className="w-full min-w-[320px] max-h-[220px]"
            >
              {yTicks.map((v) => {
                const y = svgH - padY - (v / maxTrend) * (svgH - padY * 2);
                const isRef = v === refLineScore;
                return (
                  <g key={v}>
                    <line
                      x1={padX}
                      y1={y}
                      x2={svgW - padX}
                      y2={y}
                      stroke={isRef ? '#D97706' : '#E4E2DA'}
                      strokeDasharray={isRef ? '4,3' : undefined}
                      strokeWidth="1"
                    />
                    <text x={padX - 6} y={y + 4} textAnchor="end" fontSize="10" fill="#5C6B70">
                      {v}
                    </text>
                  </g>
                );
              })}
              {points.length > 1 && (
                <polyline fill="none" stroke="#0F4C5C" strokeWidth="2.5" points={polyline} />
              )}
              {points.map((p, idx) => {
                const showDate = idx % labelStep === 0 || idx === points.length - 1;
                return (
                  <g key={p.id}>
                    <circle cx={p.x} cy={p.y} r="4.5" fill="#0F4C5C" stroke="#FFFFFF" strokeWidth="1.5" />
                    <text x={p.x} y={p.y - 9} textAnchor="middle" fontSize="10" fontWeight="bold" fill="#0F4C5C">
                      {p.total}
                    </text>
                    {showDate && (
                      <text x={p.x} y={svgH - 4} textAnchor="middle" fontSize="9.5" fill="#5C6B70">
                        {p.date}
                      </text>
                    )}
                  </g>
                );
              })}
            </svg>
          </div>
          <div className="mt-1 text-[11px] text-muted">
            Garis putus-putus jingga menunjukkan batas acuan {refLineScore} poin (jalur {track.label}).
          </div>
        </div>
      )}

      {/* Competency & Subcompetency */}
      <div className="grid gap-4 lg:grid-cols-2">
        <div className="rounded-xl border border-border bg-surface p-5 shadow-soft">
          <h2 className="text-sm font-semibold text-ink mb-3">Akurasi per Kompetensi</h2>
          <div className="space-y-3">
            {data.competencies.map((c) => (
              <div key={`${c.category}-${c.competency}`}>
                <div className="flex items-center justify-between text-xs mb-1">
                  <span className="font-medium text-ink">
                    <span className="text-teal-700 font-semibold">{c.category}</span> · {c.competency}
                  </span>
                  <span className="text-muted">
                    {c.category === 'TKP'
                      ? `${c.accuracy}% (${c.correct}/${c.total} skor optimal)`
                      : `${c.accuracy}% (${c.correct}B / ${c.wrong}S)`}
                  </span>
                </div>
                <div className="h-2 w-full overflow-hidden rounded-full bg-warm-100">
                  <div
                    className={`h-full rounded-full ${
                      c.accuracy >= 70 ? 'bg-emerald-600' : c.accuracy >= 50 ? 'bg-teal-600' : 'bg-amber-500'
                    }`}
                    style={{ width: `${c.accuracy}%` }}
                  />
                </div>
              </div>
            ))}
          </div>
        </div>

        <div className="rounded-xl border border-border bg-surface p-5 shadow-soft">
          <h2 className="text-sm font-semibold text-ink mb-3">Subkompetensi Paling Perlu Perbaikan</h2>
          <div className="space-y-2.5">
            {data.subcompetencies.slice(0, 8).map((s) => (
              <div
                key={`${s.category}-${s.competency}-${s.subcompetency}`}
                className="flex items-center justify-between gap-3 rounded-lg border border-border bg-warm-50 px-3 py-2 text-xs"
              >
                <div className="min-w-0">
                  <div className="truncate font-medium text-ink">{s.subcompetency}</div>
                  <div className="text-[11px] text-muted">{s.category} · {s.competency}</div>
                </div>
                <span
                  className={`shrink-0 rounded-md px-2 py-0.5 font-semibold ${
                    s.accuracy < 50
                      ? 'bg-rose-100 text-rose-800'
                      : s.accuracy < 75
                        ? 'bg-amber-100 text-amber-800'
                        : 'bg-emerald-100 text-emerald-800'
                  }`}
                >
                  {s.accuracy}%
                </span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};
