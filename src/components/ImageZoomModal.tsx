import React, { useEffect, useState } from 'react';
import { createPortal } from 'react-dom';
import { Minus, Plus, RotateCcw, X } from 'lucide-react';

interface ImageZoomModalProps {
  src: string;
  alt: string;
  caption?: string;
  onClose: () => void;
}

export const ImageZoomModal: React.FC<ImageZoomModalProps> = ({
  src,
  alt,
  caption,
  onClose,
}) => {
  const [scale, setScale] = useState(1.25);

  useEffect(() => {
    const prevOverflow = document.body.style.overflow;
    document.body.style.overflow = 'hidden';
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') onClose();
    };
    window.addEventListener('keydown', onKey);
    return () => {
      document.body.style.overflow = prevOverflow;
      window.removeEventListener('keydown', onKey);
    };
  }, [onClose]);

  return createPortal(
    <div
      className="fixed inset-0 z-[9999] flex flex-col bg-black/75 p-2 sm:p-6 safe-top safe-bottom"
      role="dialog"
      aria-modal="true"
      aria-label="Perbesar gambar"
      onClick={(e) => {
        e.stopPropagation();
        onClose();
      }}
    >
      <div
        className="mx-auto flex w-full max-w-4xl items-center justify-between gap-2 rounded-t-[24px] bg-md-surface-container-high px-3 py-2.5 sm:px-4 border-b border-md-outline-variant/60"
        onClick={(e) => e.stopPropagation()}
      >
        <span className="truncate text-sm font-medium text-md-on-surface min-w-0 flex-1">
          {caption || alt}
        </span>
        <div className="flex items-center gap-1 shrink-0">
          <button
            type="button"
            onClick={() => setScale((s) => Math.max(0.75, +(s - 0.25).toFixed(2)))}
            className="md-state flex h-10 w-10 items-center justify-center rounded-full text-md-on-surface hover:bg-md-surface-container-highest"
            aria-label="Perkecil"
          >
            <Minus className="h-4 w-4" />
          </button>
          <span className="w-11 text-center text-xs font-mono text-md-on-surface-variant tabular-nums">
            {Math.round(scale * 100)}%
          </span>
          <button
            type="button"
            onClick={() => setScale((s) => Math.min(3, +(s + 0.25).toFixed(2)))}
            className="md-state flex h-10 w-10 items-center justify-center rounded-full text-md-on-surface hover:bg-md-surface-container-highest"
            aria-label="Perbesar"
          >
            <Plus className="h-4 w-4" />
          </button>
          <button
            type="button"
            onClick={() => setScale(1.25)}
            className="md-state flex h-10 w-10 items-center justify-center rounded-full text-md-on-surface hover:bg-md-surface-container-highest"
            aria-label="Reset ukuran"
          >
            <RotateCcw className="h-4 w-4" />
          </button>
          <button
            type="button"
            onClick={(e) => {
              e.stopPropagation();
              onClose();
            }}
            className="md-state ml-1 flex h-10 w-10 items-center justify-center rounded-full bg-md-primary text-md-on-primary hover:brightness-110"
            aria-label="Tutup"
          >
            <X className="h-4 w-4" />
          </button>
        </div>
      </div>
      <div
        className="mx-auto flex w-full max-w-4xl flex-1 overflow-auto rounded-b-[24px] bg-md-surface-container-low p-3 sm:p-4"
        onClick={(e) => e.stopPropagation()}
      >
        <img
          src={src}
          alt={alt}
          style={{ width: `${scale * 100}%`, maxWidth: scale > 1 ? 'none' : '100%' }}
          className="diagram-frame m-auto h-auto rounded-lg bg-white p-2 shadow-card"
        />
      </div>
    </div>,
    document.body
  );
};
