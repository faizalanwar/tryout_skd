/**
 * Persistent Timestamp-based CAT Timer.
 * Sisa waktu selalu dihitung ulang dari deadline_at (epoch ms) sehingga tetap akurat
 * meskipun aplikasi diminimalkan, layar mati, berpindah aplikasi, atau perangkat direstart.
 */
export function getRemainingSeconds(deadlineAtMs: number, nowMs: number = Date.now()): number {
  return Math.max(0, Math.floor((deadlineAtMs - nowMs) / 1000));
}

export function isExpired(deadlineAtMs: number, nowMs: number = Date.now()): boolean {
  return nowMs >= deadlineAtMs;
}

export function formatClock(totalSeconds: number): string {
  const s = Math.max(0, Math.floor(totalSeconds));
  const h = Math.floor(s / 3600);
  const m = Math.floor((s % 3600) / 60);
  const sec = s % 60;
  if (h > 0) {
    return `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(sec).padStart(2, '0')}`;
  }
  return `${String(m).padStart(2, '0')}:${String(sec).padStart(2, '0')}`;
}

export function formatDurationLabel(totalSeconds: number): string {
  const s = Math.max(0, Math.floor(totalSeconds));
  const m = Math.floor(s / 60);
  const sec = s % 60;
  if (m >= 60) {
    const h = Math.floor(m / 60);
    const remM = m % 60;
    return `${h} jam ${remM} mnt`;
  }
  return m > 0 ? `${m} mnt ${sec} dtk` : `${sec} dtk`;
}
