import { Capacitor } from '@capacitor/core';
import { StatusBar, Style } from '@capacitor/status-bar';

export type ThemeMode = 'light' | 'dark' | 'system';

const STORAGE_KEY = 'skd_theme_mode';
const LISTENERS = new Set<(mode: ThemeMode, isDark: boolean) => void>();

export function getThemeMode(): ThemeMode {
  try {
    const v = localStorage.getItem(STORAGE_KEY);
    if (v === 'light' || v === 'dark' || v === 'system') return v;
  } catch {
    // ignore storage errors
  }
  return 'system';
}

export function resolveIsDark(mode: ThemeMode): boolean {
  if (mode === 'dark') return true;
  if (mode === 'light') return false;
  return typeof window !== 'undefined' && window.matchMedia?.('(prefers-color-scheme: dark)').matches;
}

export function applyTheme(mode: ThemeMode): boolean {
  const isDark = resolveIsDark(mode);
  const root = document.documentElement;
  root.classList.toggle('dark', isDark);

  const color = isDark ? '#0F1517' : '#0F4C5C';
  const meta = document.querySelector('meta[name="theme-color"]');
  if (meta) meta.setAttribute('content', color);

  if (Capacitor.isNativePlatform()) {
    // Style.Dark = light status bar icons (for dark backgrounds)
    StatusBar.setStyle({ style: Style.Dark }).catch(() => {});
    StatusBar.setBackgroundColor({ color }).catch(() => {});
  }

  for (const fn of LISTENERS) fn(mode, isDark);
  return isDark;
}

export function setThemeMode(mode: ThemeMode): boolean {
  try {
    localStorage.setItem(STORAGE_KEY, mode);
  } catch {
    // ignore storage errors
  }
  return applyTheme(mode);
}

export function subscribeTheme(fn: (mode: ThemeMode, isDark: boolean) => void): () => void {
  LISTENERS.add(fn);
  return () => {
    LISTENERS.delete(fn);
  };
}
