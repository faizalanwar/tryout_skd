import { Capacitor } from '@capacitor/core';
import { Directory, Filesystem } from '@capacitor/filesystem';
import { Share } from '@capacitor/share';
import { jsPDF } from 'jspdf';
import { getPassingTrack } from '../config/regulation';
import { CompetencyBreakdown, ExamResult, ImmutableResultItem } from '../types';
import { formatDurationLabel } from './timer';

function safeParseArray<T>(raw: string): T[] {
  try {
    const parsed: unknown = JSON.parse(raw);
    return Array.isArray(parsed) ? (parsed as T[]) : [];
  } catch {
    return [];
  }
}

export async function exportResultPdf(result: ExamResult): Promise<string> {
  const doc = new jsPDF({ unit: 'mm', format: 'a4' });
  const track = getPassingTrack(result.track_id);
  const breakdowns = safeParseArray<CompetencyBreakdown>(result.breakdown_json);
  const items = safeParseArray<ImmutableResultItem>(result.items_snapshot_json);
  const isTryout = result.mode === 'tryout';

  let twkMax = 150;
  let tiuMax = 175;
  let tkpMax = 225;
  let totalMax = 550;
  if (!isTryout) {
    twkMax = 0;
    tiuMax = 0;
    tkpMax = 0;
    totalMax = 0;
    for (const item of items) {
      const m = Number(item.max_score) || 0;
      totalMax += m;
      if (item.category === 'TWK') twkMax += m;
      else if (item.category === 'TIU') tiuMax += m;
      else if (item.category === 'TKP') tkpMax += m;
    }
  }

  doc.setFillColor(15, 76, 92);
  doc.rect(0, 0, 210, 28, 'F');
  doc.setTextColor(255, 255, 255);
  doc.setFontSize(16);
  doc.text('LAPORAN HASIL TRYOUT SKD CPNS 2026', 14, 13);
  doc.setFontSize(10);
  doc.text(`${result.title}  |  Jalur: ${track.label}  |  Regulasi v${result.regulation_version}`, 14, 21);

  doc.setTextColor(24, 34, 38);
  doc.setFontSize(11);
  doc.text(`Tanggal: ${new Date(result.completed_at).toLocaleString('id-ID')}`, 14, 38);
  doc.text(`Durasi pengerjaan: ${formatDurationLabel(result.duration_used_seconds)}`, 14, 44);
  doc.text(
    isTryout
      ? `Status Ambang Batas: ${result.passed_overall ? 'MEMENUHI AMBANG BATAS' : 'BELUM MEMENUHI AMBANG BATAS'}`
      : 'Status: Latihan / Remedial',
    14,
    50
  );

  doc.setFillColor(247, 246, 242);
  doc.roundedRect(14, 56, 182, 24, 2, 2, 'F');
  doc.setFontSize(10);
  doc.text('Total Skor', 24, 65);
  doc.text('TWK', 66, 65);
  doc.text('TIU', 102, 65);
  doc.text('TKP', 138, 65);
  doc.text('Akurasi', 170, 65);

  doc.setFontSize(15);
  doc.setTextColor(15, 76, 92);
  doc.text(`${result.total_score}/${totalMax}`, 24, 74);
  doc.text(`${result.twk_score}/${twkMax}`, 66, 74);
  doc.text(`${result.tiu_score}/${tiuMax}`, 102, 74);
  doc.text(`${result.tkp_score}/${tkpMax}`, 138, 74);
  doc.text(`${result.accuracy_pct}%`, 170, 74);

  doc.setTextColor(24, 34, 38);
  doc.setFontSize(10);
  doc.text(
    `Benar: ${result.correct_count}   |   Salah: ${result.wrong_count}   |   Tidak dijawab: ${result.unanswered_count}`,
    14,
    90
  );

  doc.setFontSize(12);
  doc.text('Analisis per Kompetensi', 14, 102);
  let y = 110;
  doc.setFontSize(9.5);
  doc.setFillColor(238, 246, 247);
  doc.rect(14, y - 5, 182, 7, 'F');
  doc.text('Kategori', 16, y);
  doc.text('Kompetensi', 38, y);
  doc.text('Skor', 128, y);
  doc.text('Akurasi', 158, y);
  doc.text('Terjawab', 178, y);
  y += 8;

  for (const b of breakdowns) {
    if (y > 275) {
      doc.addPage();
      y = 20;
    }
    doc.text(b.category, 16, y);
    doc.text(b.competency.slice(0, 42), 38, y);
    doc.text(`${b.score}/${b.maxScore}`, 128, y);
    doc.text(`${b.accuracy}%`, 158, y);
    doc.text(`${b.answered}/${b.total}`, 178, y);
    y += 7;
  }

  const fileName = `hasil-${result.package_id}-${Date.now()}.pdf`;
  if (Capacitor.isNativePlatform()) {
    const base64 = doc.output('datauristring').split(',')[1];
    const saved = await Filesystem.writeFile({
      path: fileName,
      data: base64,
      directory: Directory.Cache,
    });
    try {
      await Share.share({
        title: `Laporan ${result.title}`,
        url: saved.uri,
      });
    } catch {
      // saved safely in cache
    }
    return `Cache/${fileName}`;
  }
  doc.save(fileName);
  return fileName;
}

export async function exportHistoryPdf(results: ExamResult[]): Promise<string> {
  const doc = new jsPDF({ unit: 'mm', format: 'a4' });
  doc.setFillColor(15, 76, 92);
  doc.rect(0, 0, 210, 24, 'F');
  doc.setTextColor(255, 255, 255);
  doc.setFontSize(14);
  doc.text('RIWAYAT TRYOUT SKD CPNS 2026', 14, 15);

  doc.setTextColor(24, 34, 38);
  doc.setFontSize(9.5);
  let y = 36;
  doc.text('Paket', 14, y);
  doc.text('Tanggal', 64, y);
  doc.text('TWK', 102, y);
  doc.text('TIU', 118, y);
  doc.text('TKP', 134, y);
  doc.text('Total', 150, y);
  doc.text('Status', 170, y);
  y += 3;
  doc.line(14, y, 196, y);
  y += 6;

  for (const r of results) {
    if (y > 278) {
      doc.addPage();
      y = 20;
    }
    doc.text(r.title.slice(0, 24), 14, y);
    doc.text(new Date(r.completed_at).toLocaleDateString('id-ID'), 64, y);
    doc.text(String(r.twk_score), 102, y);
    doc.text(String(r.tiu_score), 118, y);
    doc.text(String(r.tkp_score), 134, y);
    doc.text(String(r.total_score), 150, y);
    doc.text(
      r.mode !== 'tryout' ? 'Latihan' : r.passed_overall ? 'Lulus PG' : 'Belum PG',
      170,
      y
    );
    y += 7;
  }

  const fileName = `riwayat-skd-cpns-2026-${Date.now()}.pdf`;
  if (Capacitor.isNativePlatform()) {
    const base64 = doc.output('datauristring').split(',')[1];
    const saved = await Filesystem.writeFile({
      path: fileName,
      data: base64,
      directory: Directory.Cache,
    });
    try {
      await Share.share({ title: 'Riwayat SKD CPNS 2026', url: saved.uri });
    } catch {
      // saved safely in cache
    }
    return `Cache/${fileName}`;
  }
  doc.save(fileName);
  return fileName;
}
