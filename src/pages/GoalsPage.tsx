import React, { useEffect, useRef, useState } from 'react';
import { CheckCircle2, Save } from 'lucide-react';
import {
  getDailyGoal,
  getRecentDailyActivities,
  updateDailyGoal,
} from '../db/repositories';
import { getLocalDateKey } from '../db/sqliteService';
import { DailyActivity } from '../types';

export const GoalsPage: React.FC = () => {
  const [targetQ, setTargetQ] = useState(30);
  const [targetMin, setTargetMin] = useState(45);
  const [targetMat, setTargetMat] = useState(2);
  const [targetFc, setTargetFc] = useState(15);
  const [activities, setActivities] = useState<DailyActivity[]>([]);
  const [savedMsg, setSavedMsg] = useState('');
  const [errorMsg, setErrorMsg] = useState<string | null>(null);
  const timerRef = useRef<number | null>(null);

  useEffect(() => {
    let mounted = true;
    (async () => {
      try {
        const [g, acts] = await Promise.all([
          getDailyGoal(),
          getRecentDailyActivities(28),
        ]);
        if (!mounted) return;
        setTargetQ(g.target_questions);
        setTargetMin(g.target_minutes);
        setTargetMat(g.target_materials);
        setTargetFc(g.target_flashcards);
        setActivities(acts);
      } catch (e) {
        if (mounted) {
          setErrorMsg('Gagal memuat target harian: ' + (e instanceof Error ? e.message : String(e)));
        }
      }
    })();
    return () => {
      mounted = false;
      if (timerRef.current !== null) window.clearTimeout(timerRef.current);
    };
  }, []);

  const actMap = new Map<string, DailyActivity>();
  for (const a of activities) actMap.set(a.date_key, a);

  const todayKey = getLocalDateKey();
  const today = actMap.get(todayKey) ?? {
    date_key: todayKey,
    questions_answered: 0,
    study_minutes: 0,
    materials_studied: 0,
    flashcards_reviewed: 0,
    updated_at: 0,
  };

  // Build last 28 days in local device time
  const days: { key: string; label: string; act?: DailyActivity }[] = [];
  for (let i = 27; i >= 0; i--) {
    const dt = new Date();
    dt.setDate(dt.getDate() - i);
    const k = getLocalDateKey(dt);
    days.push({
      key: k,
      label: `${dt.getDate()}/${dt.getMonth() + 1}`,
      act: actMap.get(k),
    });
  }

  const activeDaysCount = days.filter(
    (d) => d.act && (d.act.questions_answered > 0 || d.act.flashcards_reviewed > 0)
  ).length;

  const handleSave = async () => {
    const nextQ = Math.max(1, Math.round(targetQ) || 1);
    const nextMin = Math.max(5, Math.round(targetMin) || 5);
    const nextMat = Math.max(1, Math.round(targetMat) || 1);
    const nextFc = Math.max(1, Math.round(targetFc) || 1);
    setTargetQ(nextQ);
    setTargetMin(nextMin);
    setTargetMat(nextMat);
    setTargetFc(nextFc);
    setErrorMsg(null);
    try {
      await updateDailyGoal({
        target_questions: nextQ,
        target_minutes: nextMin,
        target_materials: nextMat,
        target_flashcards: nextFc,
      });
      setSavedMsg('Target harian tersimpan.');
      if (timerRef.current !== null) window.clearTimeout(timerRef.current);
      timerRef.current = window.setTimeout(() => {
        setSavedMsg('');
        timerRef.current = null;
      }, 2500);
    } catch (e) {
      setErrorMsg('Gagal menyimpan target: ' + (e instanceof Error ? e.message : String(e)));
    }
  };

  const progressRows = [
    { label: 'Soal dijawab', cur: today.questions_answered, tgt: targetQ, unit: 'soal' },
    { label: 'Durasi belajar', cur: today.study_minutes, tgt: targetMin, unit: 'menit' },
    { label: 'Paket/materi selesai', cur: today.materials_studied, tgt: targetMat, unit: 'sesi' },
    { label: 'Flashcard diulas', cur: today.flashcards_reviewed, tgt: targetFc, unit: 'kartu' },
  ];

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-semibold tracking-tight text-ink">Target Belajar Harian</h1>
        <p className="mt-1 text-sm text-muted">
          Menggunakan tanggal lokal perangkat. Tidak ada penalti apabila Anda melewatkan hari tertentu.
        </p>
      </div>

      {errorMsg && (
        <div className="rounded-xl border border-rose-200 bg-rose-50 px-4 py-3 text-xs text-rose-900">
          {errorMsg}
        </div>
      )}

      {/* Today progress */}
      <div className="rounded-xl border border-border bg-surface p-5 shadow-soft space-y-4">
        <div className="flex items-center justify-between">
          <h2 className="text-sm font-semibold text-ink">Progres Hari Ini ({todayKey})</h2>
          <span className="text-xs text-muted">Konsistensi 28 hari: {activeDaysCount} hari aktif</span>
        </div>
        <div className="grid gap-4 sm:grid-cols-2">
          {progressRows.map((row) => {
            const pct = Math.min(100, Math.round((row.cur / Math.max(1, row.tgt)) * 100));
            const done = row.cur >= row.tgt;
            return (
              <div key={row.label} className="rounded-lg border border-border bg-warm-50 p-3.5">
                <div className="flex items-center justify-between text-xs">
                  <span className="font-medium text-ink">{row.label}</span>
                  <span className={`inline-flex items-center gap-1 font-semibold ${done ? 'text-emerald-700' : 'text-teal-800'}`}>
                    {done && <CheckCircle2 className="h-3.5 w-3.5" />}
                    {row.cur} / {row.tgt} {row.unit}
                  </span>
                </div>
                <div className="mt-2 h-2 w-full overflow-hidden rounded-full bg-white border border-border">
                  <div
                    className={`h-full rounded-full ${done ? 'bg-emerald-600' : 'bg-teal-700'}`}
                    style={{ width: `${pct}%` }}
                  />
                </div>
              </div>
            );
          })}
        </div>
      </div>

      {/* 28-day Activity Calendar */}
      <div className="rounded-xl border border-border bg-surface p-5 shadow-soft">
        <h2 className="text-sm font-semibold text-ink mb-3">Kalender Aktivitas (28 Hari Terakhir)</h2>
        <div className="grid grid-cols-7 gap-1 sm:gap-2">
          {days.map((d) => {
            const qCount = d.act?.questions_answered ?? 0;
            const fcCount = d.act?.flashcards_reviewed ?? 0;
            const hitQ = qCount >= targetQ;
            const hitFc = targetFc > 0 && fcCount >= targetFc;
            let cls = 'bg-md-surface-container-low border-md-outline-variant/60 text-md-on-surface-variant';
            if (hitQ) cls = 'bg-md-primary border-md-primary text-md-on-primary font-semibold';
            else if (qCount > 0 || fcCount > 0) cls = 'bg-md-primary-container border-md-primary/30 text-md-on-primary-container font-medium';
            return (
              <div
                key={d.key}
                title={`${d.key}: ${qCount} soal${hitQ ? ' (target soal tercapai)' : ''}, ${fcCount} flashcard${hitFc ? ' (target kartu tercapai)' : ''}`}
                className={`flex flex-col items-center justify-center rounded-xl border py-2 px-0.5 text-[10px] sm:text-[11px] tabular-nums ${cls}`}
              >
                <span>{d.label}</span>
              </div>
            );
          })}
        </div>
      </div>

      {/* Configure Targets */}
      <div className="rounded-2xl border border-md-outline-variant/70 bg-md-surface-container-lowest p-5 shadow-soft space-y-4">
        <h2 className="text-sm font-medium text-md-on-surface">Ubah Target Harian</h2>
        <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
          <label className="block text-xs font-medium text-md-on-surface">
            Target Soal / hari
            <input
              type="number"
              min={1}
              value={targetQ}
              onChange={(e) => setTargetQ(Number(e.target.value))}
              className="mt-1 h-11 w-full rounded-xl border border-md-outline-variant bg-md-surface-container-low px-3 text-sm text-md-on-surface"
            />
          </label>
          <label className="block text-xs font-medium text-md-on-surface">
            Target Durasi (menit)
            <input
              type="number"
              min={5}
              value={targetMin}
              onChange={(e) => setTargetMin(Number(e.target.value))}
              className="mt-1 h-11 w-full rounded-xl border border-md-outline-variant bg-md-surface-container-low px-3 text-sm text-md-on-surface"
            />
          </label>
          <label className="block text-xs font-medium text-md-on-surface">
            Target Materi / Sesi
            <input
              type="number"
              min={1}
              value={targetMat}
              onChange={(e) => setTargetMat(Number(e.target.value))}
              className="mt-1 h-11 w-full rounded-xl border border-md-outline-variant bg-md-surface-container-low px-3 text-sm text-md-on-surface"
            />
          </label>
          <label className="block text-xs font-medium text-md-on-surface">
            Target Flashcard
            <input
              type="number"
              min={1}
              value={targetFc}
              onChange={(e) => setTargetFc(Number(e.target.value))}
              className="mt-1 h-11 w-full rounded-xl border border-md-outline-variant bg-md-surface-container-low px-3 text-sm text-md-on-surface"
            />
          </label>
        </div>
        <div className="flex flex-wrap items-center gap-3">
          <button
            type="button"
            onClick={() => void handleSave()}
            className="md-state inline-flex h-11 items-center gap-1.5 rounded-full bg-md-primary px-6 text-sm font-medium text-md-on-primary hover:brightness-110"
          >
            <Save className="h-4 w-4" />
            Simpan Target
          </button>
          {savedMsg && <span className="text-xs font-medium text-emerald-700">{savedMsg}</span>}
        </div>
      </div>
    </div>
  );
};
