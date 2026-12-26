const TV_STORAGE_KEY = 'skd_tv_mode';

export function isTvDevice(): boolean {
  if (typeof window === 'undefined') return false;
  try {
    const q = new URLSearchParams(window.location.search).get('tv');
    if (q === '1') return true;
    if (q === '0') return false;
    const saved = window.localStorage.getItem(TV_STORAGE_KEY);
    if (saved === '1') return true;
    if (saved === '0') return false;
  } catch {
    // ignore storage errors
  }
  return /SKDTV|SmartTV|Android TV|GoogleTV|BRAVIA|AFTB|AFTM|AFTT/i.test(navigator.userAgent);
}

export function setTvModeOverride(enabled: boolean): void {
  try {
    window.localStorage.setItem(TV_STORAGE_KEY, enabled ? '1' : '0');
  } catch {
    // ignore
  }
  applyTvClass();
}

export function applyTvClass(): boolean {
  const tv = isTvDevice();
  if (typeof document !== 'undefined') {
    document.documentElement.classList.toggle('is-tv', tv);
  }
  return tv;
}

const FOCUSABLE_SELECTOR = [
  'button:not(:disabled)',
  'a[href]',
  'select:not(:disabled)',
  'input:not(:disabled):not([type="hidden"])',
  'textarea:not(:disabled)',
  '[role="radio"]:not([aria-disabled="true"])',
  '[role="button"]:not([aria-disabled="true"])',
  '[tabindex]:not([tabindex="-1"])',
].join(',');

function isVisible(el: HTMLElement): boolean {
  if (el.offsetParent === null && getComputedStyle(el).position !== 'fixed') return false;
  const r = el.getBoundingClientRect();
  if (r.width < 4 || r.height < 4) return false;
  const s = getComputedStyle(el);
  return s.visibility !== 'hidden' && s.display !== 'none' && s.opacity !== '0';
}

function getScopeRoot(): ParentNode {
  const dialogs = Array.from(document.querySelectorAll<HTMLElement>('[role="dialog"]')).filter(isVisible);
  if (dialogs.length > 0) return dialogs[dialogs.length - 1];
  return document;
}

function getFocusables(root: ParentNode): HTMLElement[] {
  return Array.from(root.querySelectorAll<HTMLElement>(FOCUSABLE_SELECTOR)).filter(isVisible);
}

type Dir = 'up' | 'down' | 'left' | 'right';

function pickNext(current: HTMLElement, candidates: HTMLElement[], dir: Dir): HTMLElement | null {
  const a = current.getBoundingClientRect();
  const ax = a.left + a.width / 2;
  const ay = a.top + a.height / 2;

  let best: HTMLElement | null = null;
  let bestScore = Infinity;

  for (const el of candidates) {
    if (el === current) continue;
    const c = el.getBoundingClientRect();
    const cx = c.left + c.width / 2;
    const cy = c.top + c.height / 2;

    let primary = 0;
    let secondary = 0;
    let overlap = false;

    if (dir === 'right') {
      if (cx <= ax + 4) continue;
      primary = Math.max(0, c.left - a.right);
      if (primary === 0) primary = cx - ax;
      overlap = Math.min(a.bottom, c.bottom) > Math.max(a.top, c.top);
      secondary = overlap ? Math.abs(cy - ay) * 0.25 : Math.abs(cy - ay) * 2.5;
    } else if (dir === 'left') {
      if (cx >= ax - 4) continue;
      primary = Math.max(0, a.left - c.right);
      if (primary === 0) primary = ax - cx;
      overlap = Math.min(a.bottom, c.bottom) > Math.max(a.top, c.top);
      secondary = overlap ? Math.abs(cy - ay) * 0.25 : Math.abs(cy - ay) * 2.5;
    } else if (dir === 'down') {
      if (cy <= ay + 4) continue;
      primary = Math.max(0, c.top - a.bottom);
      if (primary === 0) primary = cy - ay;
      overlap = Math.min(a.right, c.right) > Math.max(a.left, c.left);
      secondary = overlap ? Math.abs(cx - ax) * 0.25 : Math.abs(cx - ax) * 2.5;
    } else {
      if (cy >= ay - 4) continue;
      primary = Math.max(0, a.top - c.bottom);
      if (primary === 0) primary = ay - cy;
      overlap = Math.min(a.right, c.right) > Math.max(a.left, c.left);
      secondary = overlap ? Math.abs(cx - ax) * 0.25 : Math.abs(cx - ax) * 2.5;
    }

    const score = primary + secondary;
    if (score < bestScore) {
      bestScore = score;
      best = el;
    }
  }
  return best;
}

function scrollFallback(dir: Dir): void {
  const step = Math.round(window.innerHeight * 0.55);
  if (dir === 'down') window.scrollBy({ top: step, behavior: 'smooth' });
  else if (dir === 'up') window.scrollBy({ top: -step, behavior: 'smooth' });
}

export function focusFirstInScope(): void {
  const scope = getScopeRoot();
  const preferred =
    scope instanceof HTMLElement
      ? scope.querySelector<HTMLElement>('[data-tv-autofocus]')
      : document.querySelector<HTMLElement>('[data-tv-autofocus]');
  if (preferred && isVisible(preferred)) {
    preferred.focus({ preventScroll: true });
    return;
  }
  const main =
    scope === document ? document.querySelector('main') ?? document : scope;
  const items = getFocusables(main);
  if (items.length > 0) {
    items[0].focus({ preventScroll: true });
  }
}

export function initTvNavigation(): () => void {
  applyTvClass();

  const onKeyDown = (e: KeyboardEvent) => {
    if (!document.documentElement.classList.contains('is-tv')) return;

    const key = e.key;
    if (key === 'PageDown' || key === 'ChannelDown') {
      e.preventDefault();
      scrollFallback('down');
      return;
    }
    if (key === 'PageUp' || key === 'ChannelUp') {
      e.preventDefault();
      scrollFallback('up');
      return;
    }

    const dirMap: Record<string, Dir> = {
      ArrowUp: 'up',
      ArrowDown: 'down',
      ArrowLeft: 'left',
      ArrowRight: 'right',
    };
    const dir = dirMap[key];
    if (!dir) return;

    const active = document.activeElement as HTMLElement | null;
    if (active && active.tagName === 'TEXTAREA') return;
    if (active && active.tagName === 'INPUT') {
      const type = (active as HTMLInputElement).type;
      if ((dir === 'left' || dir === 'right') && ['text', 'search', 'number', 'password', 'email', 'url'].includes(type)) {
        return;
      }
    }

    const scope = getScopeRoot();
    const candidates = getFocusables(scope);
    if (candidates.length === 0) return;

    e.preventDefault();
    e.stopPropagation();

    if (!active || active === document.body || !scope.contains(active) || !isVisible(active)) {
      focusFirstInScope();
      return;
    }

    const next = pickNext(active, candidates, dir);
    if (next) {
      next.focus({ preventScroll: true });
      next.scrollIntoView({ block: 'nearest', inline: 'nearest', behavior: 'smooth' });
    } else {
      scrollFallback(dir);
    }
  };

  window.addEventListener('keydown', onKeyDown, true);
  return () => window.removeEventListener('keydown', onKeyDown, true);
}
