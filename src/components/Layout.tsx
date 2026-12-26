import React from 'react';
import {
  Bookmark,
  BookOpen,
  ClipboardList,
  Home,
  MoreHorizontal,
  Tv,
} from 'lucide-react';

export type NavRoute =
  | 'home'
  | 'tryout'
  | 'learn'
  | 'bookmarks'
  | 'more'
  | 'history'
  | 'analytics'
  | 'flashcards'
  | 'bank'
  | 'goals'
  | 'settings';

interface LayoutProps {
  activeRoute: NavRoute;
  onNavigate: (route: NavRoute) => void;
  title?: string;
  children: React.ReactNode;
}

const BOTTOM_NAV: { id: NavRoute; label: string; icon: React.ComponentType<{ className?: string }> }[] = [
  { id: 'home', label: 'Beranda', icon: Home },
  { id: 'tryout', label: 'Tryout', icon: ClipboardList },
  { id: 'learn', label: 'Belajar', icon: BookOpen },
  { id: 'bookmarks', label: 'Ditandai', icon: Bookmark },
  { id: 'more', label: 'Lainnya', icon: MoreHorizontal },
];

const MORE_IDS = new Set<NavRoute>(['more', 'history', 'analytics', 'flashcards', 'bank', 'goals', 'settings']);

export const Layout: React.FC<LayoutProps> = ({ activeRoute, onNavigate, children }) => {
  const handleNav = (id: NavRoute) => {
    window.scrollTo(0, 0);
    onNavigate(id);
  };

  return (
    <div className="min-h-screen w-full bg-md-surface text-md-on-surface">
      {/* Wide-screen & Smart TV Left Sidebar */}
      <aside
        aria-label="Navigasi utama"
        className="tv-sidebar hidden lg:flex fixed inset-y-0 left-0 z-30 w-56 xl:w-60 flex-col border-r border-md-outline-variant/60 bg-md-surface-container px-3 py-5"
      >
        <div className="px-3 pb-5">
          <div className="text-base font-bold tracking-tight text-md-primary">
            SKD CPNS 2026
          </div>
          <div className="text-[11px] text-md-on-surface-variant">
            CAT Tryout &amp; Belajar Offline
          </div>
        </div>

        <nav className="flex flex-1 flex-col gap-1.5">
          {BOTTOM_NAV.map((item) => {
            const Icon = item.icon;
            const active = item.id === 'more' ? MORE_IDS.has(activeRoute) : activeRoute === item.id;
            return (
              <button
                key={item.id}
                type="button"
                aria-current={active ? 'page' : undefined}
                onClick={() => handleNav(item.id)}
                className={`md-state flex items-center gap-3 rounded-2xl px-3.5 py-3 text-left text-sm transition-colors ${
                  active
                    ? 'bg-md-secondary-container text-md-on-secondary-container font-semibold'
                    : 'text-md-on-surface-variant hover:bg-md-surface-container-high'
                }`}
              >
                <Icon className={`h-5 w-5 shrink-0 ${active ? 'stroke-[2.25]' : ''}`} />
                <span className="truncate">{item.label}</span>
              </button>
            );
          })}
        </nav>

        <div className="mt-auto rounded-2xl bg-md-surface-container-low px-3 py-2.5 text-[11px] leading-relaxed text-md-on-surface-variant hidden [.is-tv_&]:block">
          <div className="flex items-center gap-1.5 font-semibold text-md-on-surface mb-1">
            <Tv className="h-3.5 w-3.5 text-md-primary" />
            Navigasi Remote
          </div>
          ↑↓←→ Pindah · OK Pilih · Back Kembali
        </div>
      </aside>

      <main className="tv-main w-full pt-[max(12px,var(--safe-top))] pb-[calc(84px+var(--safe-bottom))] lg:pl-56 xl:pl-60 lg:pb-8">
        <div className="tv-content tv-overscan mx-auto w-full max-w-[960px] lg:max-w-[1440px] 2xl:max-w-[1680px] px-4 py-3 sm:px-6 sm:py-5 lg:px-8 lg:py-6">
          {children}
        </div>
      </main>

      {/* Mobile Bottom Navigation */}
      <nav
        aria-label="Navigasi utama"
        className="tv-bottom-nav lg:hidden fixed inset-x-0 bottom-0 z-30 border-t border-md-outline-variant/60 bg-md-surface-container safe-bottom"
      >
        <div className="mx-auto grid max-w-[640px] grid-cols-5 h-[68px]">
          {BOTTOM_NAV.map((item) => {
            const Icon = item.icon;
            const active = item.id === 'more' ? MORE_IDS.has(activeRoute) : activeRoute === item.id;
            return (
              <button
                key={item.id}
                type="button"
                aria-current={active ? 'page' : undefined}
                onClick={() => handleNav(item.id)}
                className="flex flex-col items-center justify-center gap-1 px-1 min-w-0"
              >
                <span
                  className={`flex h-8 w-14 max-w-full items-center justify-center rounded-full transition-colors ${
                    active
                      ? 'bg-md-secondary-container text-md-on-secondary-container'
                      : 'text-md-on-surface-variant'
                  }`}
                >
                  <Icon className={`h-5 w-5 ${active ? 'stroke-[2.25]' : ''}`} />
                </span>
                <span
                  className={`truncate max-w-full text-[11px] leading-none ${
                    active ? 'font-semibold text-md-on-surface' : 'font-medium text-md-on-surface-variant'
                  }`}
                >
                  {item.label}
                </span>
              </button>
            );
          })}
        </div>
      </nav>
    </div>
  );
};
