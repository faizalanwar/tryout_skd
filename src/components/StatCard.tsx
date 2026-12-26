import React from 'react';

interface StatCardProps {
  label: string;
  value: string | number;
  helper?: string;
  accent?: 'teal' | 'neutral' | 'emerald' | 'amber';
}

export const StatCard: React.FC<StatCardProps> = ({
  label,
  value,
  helper,
  accent = 'neutral',
}) => {
  const valueColors = {
    teal: 'text-md-primary',
    neutral: 'text-md-on-surface',
    emerald: 'text-emerald-700',
    amber: 'text-amber-800',
  };
  return (
    <div className="min-w-0 rounded-2xl border border-md-outline-variant/70 bg-md-surface-container-lowest p-4 shadow-soft">
      <div className="truncate text-xs font-medium text-md-on-surface-variant">{label}</div>
      <div className={`mt-1.5 text-2xl sm:text-[28px] leading-tight font-medium tracking-tight ${valueColors[accent]}`}>
        {value}
      </div>
      {helper && (
        <div className="mt-1 text-xs leading-snug text-md-on-surface-variant break-words">
          {helper}
        </div>
      )}
    </div>
  );
};
