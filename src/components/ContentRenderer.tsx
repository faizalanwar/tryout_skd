import React, { useState } from 'react';
import { ZoomIn } from 'lucide-react';
import { ContentBlock } from '../types';
import { ImageZoomModal } from './ImageZoomModal';

interface ContentRendererProps {
  blocks: ContentBlock[];
  compact?: boolean;
}

const MATH_OP_RE = /[÷×=≠≤≥√∑²³⁴⁵⁶⁷⁸⁹⁰]/;
const INLINE_MATH_RE = /[÷×=≠≤≥√∑²³⁴⁵⁶⁷⁸⁹⁰^+\-−]/;
const PROSE_WORD_RE =
  /\b(adalah|berikut|perhatikan|jika|maka|karena|sehingga|nilai|yang|berapakah|apakah|untuk|baris|kolom|persen|tahun|orang|hari|bulan|gram|liter|rupiah|siswa|pekerja|satuan|hasil|jumlah|rata|tidak|lebih|kurang|antara|sebuah|masing|setiap|dalam|pada|dan|atau|ke|di)\b/i;

function getMathLineMeta(raw: string): { isMath: boolean; isStandaloneBold: boolean; length: number } {
  const trimmed = raw.trim();
  const clean = trimmed
    .replace(/^[\s•\-]+/, '')
    .replace(/\*\*/g, '')
    .replace(/`/g, '')
    .trim();
  if (!clean || clean.length > 48 || !MATH_OP_RE.test(clean)) {
    return { isMath: false, isStandaloneBold: false, length: clean.length };
  }
  if (clean.endsWith('?') || clean.endsWith('...')) {
    return { isMath: false, isStandaloneBold: false, length: clean.length };
  }
  const tmp = clean.replace(/\bsama dengan\b/gi, '=');
  if (PROSE_WORD_RE.test(tmp)) {
    return { isMath: false, isStandaloneBold: false, length: clean.length };
  }
  const isStandaloneBold =
    trimmed.startsWith('**') && trimmed.endsWith('**') && trimmed.indexOf('**', 2) === trimmed.length - 2;
  return { isMath: true, isStandaloneBold, length: clean.length };
}

export function renderInlineEmphasis(text: string): React.ReactNode {
  // Lightweight safe bold/italic/code rendering without dangerouslySetInnerHTML
  // Avoid turning math expressions like "2 * 3 + 4 * 5" into italics
  const parts = text.split(/(\*\*[^*]+\*\*|`[^`]+`|(?<![\w*])\*(?!\s)[^*]+(?<!\s)\*(?![\w*]))/g);
  return parts.map((part, idx) => {
    if (part.startsWith('**') && part.endsWith('**')) {
      const inner = part.slice(2, -2);
      const keepOneRow = inner.length <= 42 && INLINE_MATH_RE.test(inner) && !inner.includes('. ');
      return (
        <strong
          key={idx}
          className={`font-semibold text-ink ${keepOneRow ? 'whitespace-nowrap tabular-nums' : ''}`}
        >
          {inner}
        </strong>
      );
    }
    if (part.startsWith('`') && part.endsWith('`') && part.length > 2) {
      return (
        <code
          key={idx}
          className="rounded bg-md-surface-container px-1.5 py-0.5 font-mono text-[0.9em] text-md-primary"
        >
          {part.slice(1, -1)}
        </code>
      );
    }
    if (
      part.startsWith('*') &&
      part.endsWith('*') &&
      part.length > 2 &&
      part[1] !== ' ' &&
      part[part.length - 2] !== ' '
    ) {
      return (
        <em key={idx} className="italic">
          {part.slice(1, -1)}
        </em>
      );
    }
    return <React.Fragment key={idx}>{part}</React.Fragment>;
  });
}

function resolveImageSrc(src: string): string {
  if (
    src.startsWith('./') ||
    src.startsWith('/') ||
    src.startsWith('data:') ||
    src.startsWith('http://') ||
    src.startsWith('https://')
  ) {
    return src;
  }
  return `./${src}`;
}

export const ContentRenderer: React.FC<ContentRendererProps> = ({ blocks, compact = false }) => {
  const [zoom, setZoom] = useState<{ src: string; alt: string; caption?: string } | null>(null);
  const [failedImages, setFailedImages] = useState<Record<string, boolean>>({});

  return (
    <div className={compact ? 'space-y-1.5' : 'space-y-3'}>
      {blocks.map((block, idx) => {
        if (block.type === 'text') {
          const lines = block.value.split('\n');
          return (
            <div key={idx} className={compact ? 'text-sm leading-relaxed' : 'question-prose'}>
              {lines.map((line, li) => {
                if (line.trim() === '') return <p key={li} className="h-2" />;
                const meta = getMathLineMeta(line);
                if (!compact && meta.isStandaloneBold) {
                  return (
                    <div
                      key={li}
                      className="my-1 overflow-x-auto whitespace-nowrap rounded-lg border border-teal-200/80 bg-teal-50/50 px-3 py-2 text-center text-[15px] font-semibold text-ink tabular-nums"
                    >
                      {renderInlineEmphasis(line)}
                    </div>
                  );
                }
                if (meta.isMath) {
                  const compactSize = compact && meta.length > 24 ? 'text-[12px]' : '';
                  return (
                    <p
                      key={li}
                      className={`overflow-x-auto whitespace-nowrap tabular-nums ${compactSize}`}
                    >
                      {renderInlineEmphasis(line)}
                    </p>
                  );
                }
                return <p key={li}>{renderInlineEmphasis(line)}</p>;
              })}
            </div>
          );
        }

        if (block.type === 'formula') {
          return (
            <div
              key={idx}
              className="overflow-x-auto whitespace-nowrap rounded-lg border border-teal-200 bg-teal-50/60 px-3.5 py-2.5 font-mono text-sm text-teal-900 tabular-nums"
            >
              {block.value}
            </div>
          );
        }

        if (block.type === 'image') {
          const resolvedSrc = resolveImageSrc(block.src);
          const failKey = `${idx}:${resolvedSrc}`;
          const failed = Boolean(failedImages[failKey]);
          return (
            <figure
              key={idx}
              className={
                compact
                  ? 'inline-block'
                  : 'diagram-frame my-2 overflow-hidden rounded-xl border border-border bg-white p-2.5'
              }
            >
              {failed ? (
                <div
                  className={`flex items-center justify-center rounded-lg border border-dashed border-border bg-warm-50 text-center text-xs text-muted ${
                    compact ? 'h-[84px] w-[84px] p-1 text-[10px]' : 'min-h-[96px] px-4 py-6'
                  }`}
                >
                  Gambar lokal gagal dimuat
                </div>
              ) : compact ? (
                <img
                  src={resolvedSrc}
                  alt={block.alt}
                  loading="lazy"
                  onError={() =>
                    setFailedImages((prev) => (prev[failKey] ? prev : { ...prev, [failKey]: true }))
                  }
                  className="diagram-frame mx-auto h-[84px] w-[84px] rounded-lg bg-white object-contain"
                />
              ) : (
                <button
                  type="button"
                  onClick={(e) => {
                    e.stopPropagation();
                    setZoom({ src: resolvedSrc, alt: block.alt, caption: block.caption });
                  }}
                  className="group relative block w-full overflow-hidden rounded-lg text-left focus:outline-none focus:ring-2 focus:ring-teal-500"
                  aria-label={`Perbesar ${block.alt}`}
                >
                  <img
                    src={resolvedSrc}
                    alt={block.alt}
                    loading="lazy"
                    onError={() =>
                      setFailedImages((prev) => (prev[failKey] ? prev : { ...prev, [failKey]: true }))
                    }
                    className="mx-auto max-h-[280px] w-auto max-w-full object-contain"
                  />
                  <span className="absolute bottom-2 right-2 inline-flex items-center gap-1 rounded-md border border-border bg-white/95 px-2 py-1 text-[11px] font-medium text-teal-800 shadow-soft">
                    <ZoomIn className="h-3 w-3" />
                    Perbesar
                  </span>
                </button>
              )}
              {block.caption && (
                <figcaption className="mt-1.5 text-center text-xs text-muted">
                  {block.caption}
                </figcaption>
              )}
            </figure>
          );
        }

        if (block.type === 'table') {
          return (
            <div key={idx} className="overflow-x-auto rounded-xl border border-border bg-white">
              <table className="w-full border-collapse text-sm">
                {block.headers.length > 0 && (
                  <thead>
                    <tr className="bg-teal-50 text-left text-teal-900">
                      {block.headers.map((h, hi) => (
                        <th
                          key={hi}
                          className="border-b border-border px-3.5 py-2.5 font-semibold"
                        >
                          {h}
                        </th>
                      ))}
                    </tr>
                  </thead>
                )}
                <tbody>
                  {block.rows.map((row, ri) => (
                    <tr key={ri} className="border-b border-border last:border-b-0">
                      {row.map((cell, ci) => (
                        <td key={ci} className="px-3.5 py-2.5 text-ink align-top">
                          {renderInlineEmphasis(cell)}
                        </td>
                      ))}
                    </tr>
                  ))}
                </tbody>
              </table>
              {block.caption && (
                <div className="border-t border-border bg-warm-50 px-3.5 py-1.5 text-xs text-muted">
                  {block.caption}
                </div>
              )}
            </div>
          );
        }

        if (block.type === 'callout') {
          const tones = {
            info: 'border-teal-200 bg-teal-50/70 text-teal-900',
            tip: 'border-amber-200 bg-amber-50/70 text-amber-900',
            warning: 'border-rose-200 bg-rose-50/70 text-rose-900',
          };
          return (
            <div
              key={idx}
              className={`rounded-xl border px-3.5 py-3 text-sm leading-relaxed ${
                tones[block.tone ?? 'info']
              }`}
            >
              {block.title && <div className="mb-1 font-semibold">{block.title}</div>}
              <div>{renderInlineEmphasis(block.value)}</div>
            </div>
          );
        }

        return null;
      })}

      {zoom && (
        <ImageZoomModal
          src={zoom.src}
          alt={zoom.alt}
          caption={zoom.caption}
          onClose={() => setZoom(null)}
        />
      )}
    </div>
  );
};
