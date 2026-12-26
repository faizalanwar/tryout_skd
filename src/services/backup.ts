import { Capacitor } from '@capacitor/core';
import { Directory, Encoding, Filesystem } from '@capacitor/filesystem';
import { Share } from '@capacitor/share';
import { APP_INFO } from '../config/appInfo';
import { getDB, runInTransaction } from '../db/sqliteService';
import { BackupPayload } from '../types';

const BACKUP_SCHEMA_VERSION = 1;
const SAFETY_SNAPSHOT_FILE = 'pre-restore-safety-latest.json';
const SAFETY_SNAPSHOT_WEB_KEY = 'skd_last_safety_backup';
const ALL_BACKUP_TABLES: (keyof BackupPayload['data'])[] = [
  'app_settings',
  'exam_sessions',
  'exam_answers',
  'exam_results',
  'learning_sessions',
  'question_attempts',
  'learning_progress',
  'bookmarks',
  'question_flags',
  'daily_goals',
  'daily_activity',
  'flashcard_progress',
];

function simpleChecksum(input: string): string {
  let h = 2166136261;
  for (let i = 0; i < input.length; i++) {
    h ^= input.charCodeAt(i);
    h = Math.imul(h, 16777619);
  }
  return (h >>> 0).toString(16).padStart(8, '0');
}

export async function buildBackupPayload(): Promise<BackupPayload> {
  const db = await getDB();
  const [
    app_settings,
    exam_sessions,
    exam_answers,
    exam_results,
    learning_sessions,
    question_attempts,
    learning_progress,
    bookmarks,
    question_flags,
    daily_goals,
    daily_activity,
    flashcard_progress,
  ] = await Promise.all([
    db.query('SELECT * FROM app_settings'),
    db.query('SELECT * FROM exam_sessions'),
    db.query('SELECT * FROM exam_answers'),
    db.query('SELECT * FROM exam_results'),
    db.query('SELECT * FROM learning_sessions'),
    db.query('SELECT * FROM question_attempts'),
    db.query('SELECT * FROM learning_progress'),
    db.query('SELECT * FROM bookmarks'),
    db.query('SELECT * FROM question_flags'),
    db.query('SELECT * FROM daily_goals'),
    db.query('SELECT * FROM daily_activity'),
    db.query('SELECT * FROM flashcard_progress'),
  ]);

  const data = {
    app_settings,
    exam_sessions,
    exam_answers,
    exam_results,
    learning_sessions,
    question_attempts,
    learning_progress,
    bookmarks,
    question_flags,
    daily_goals,
    daily_activity,
    flashcard_progress,
  } as unknown as BackupPayload['data'];

  const serialized = JSON.stringify(data);
  return {
    schemaVersion: BACKUP_SCHEMA_VERSION,
    appVersion: APP_INFO.appVersion,
    dbVersion: APP_INFO.dbVersion,
    bankVersion: APP_INFO.bankVersion,
    exportedAt: new Date().toISOString(),
    checksum: simpleChecksum(serialized),
    data,
  };
}

export async function exportBackupToDevice(): Promise<{ fileName: string; location: string }> {
  const payload = await buildBackupPayload();
  const json = JSON.stringify(payload, null, 2);
  const stamp = new Date().toISOString().slice(0, 19).replace(/[:T]/g, '-');
  const fileName = `skd-cpns-2026-backup-${stamp}.json`;

  if (Capacitor.isNativePlatform()) {
    const cacheSaved = await Filesystem.writeFile({
      path: fileName,
      data: json,
      directory: Directory.Cache,
      encoding: Encoding.UTF8,
    });
    let location = 'Cache/' + fileName;
    try {
      await Filesystem.writeFile({
        path: fileName,
        data: json,
        directory: Directory.Documents,
        encoding: Encoding.UTF8,
      });
      location = 'Documents/' + fileName;
    } catch {
      // Scoped storage / permissions may block Documents on some Android versions
    }
    try {
      await Share.share({
        title: 'Backup Data SKD CPNS 2026',
        text: `Cadangan lokal aplikasi SKD CPNS 2026 (${fileName})`,
        url: cacheSaved.uri,
        dialogTitle: 'Simpan atau Bagikan Backup',
      });
    } catch {
      // Share cancelled or unavailable; file already saved locally
    }
    return { fileName, location };
  }

  // Web download fallback
  const blob = new Blob([json], { type: 'application/json' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = fileName;
  a.click();
  window.setTimeout(() => URL.revokeObjectURL(url), 1000);
  return { fileName, location: 'Folder Unduhan browser' };
}

export function validateBackupJson(rawText: string): { valid: true; payload: BackupPayload } | { valid: false; error: string } {
  let parsed: unknown;
  try {
    parsed = JSON.parse(rawText);
  } catch {
    return { valid: false, error: 'File bukan JSON yang valid.' };
  }
  const p = parsed as Partial<BackupPayload>;
  if (!p || typeof p !== 'object' || !p.data || typeof p.data !== 'object' || Array.isArray(p.data)) {
    return { valid: false, error: 'Struktur backup tidak dikenali (kolom data tidak ditemukan).' };
  }
  if (
    typeof p.schemaVersion !== 'number' ||
    !Number.isInteger(p.schemaVersion) ||
    p.schemaVersion < 1 ||
    p.schemaVersion > BACKUP_SCHEMA_VERSION
  ) {
    return { valid: false, error: `Versi skema backup (${String(p.schemaVersion)}) tidak kompatibel dengan aplikasi ini.` };
  }
  if (
    typeof p.dbVersion !== 'number' ||
    !Number.isInteger(p.dbVersion) ||
    p.dbVersion < 1 ||
    p.dbVersion > APP_INFO.dbVersion
  ) {
    return { valid: false, error: `Versi database backup (${String(p.dbVersion)}) tidak kompatibel dengan aplikasi ini.` };
  }
  for (const k of ALL_BACKUP_TABLES) {
    const rows = p.data[k];
    if (!Array.isArray(rows)) {
      return { valid: false, error: `Data backup tidak lengkap: tabel '${k}' hilang atau bukan array.` };
    }
    for (const row of rows) {
      if (row === null || typeof row !== 'object' || Array.isArray(row)) {
        return { valid: false, error: `Data backup rusak: baris pada tabel '${k}' tidak valid.` };
      }
    }
  }
  const expectedChecksum = simpleChecksum(JSON.stringify(p.data));
  if (typeof p.checksum !== 'string' || p.checksum.length === 0 || p.checksum !== expectedChecksum) {
    return { valid: false, error: 'Validasi integritas checksum gagal. File backup mungkin rusak atau telah diubah.' };
  }
  return { valid: true, payload: p as BackupPayload };
}

export async function hasSafetySnapshot(): Promise<boolean> {
  try {
    if (Capacitor.isNativePlatform()) {
      await Filesystem.stat({
        path: SAFETY_SNAPSHOT_FILE,
        directory: Directory.Data,
      });
      return true;
    }
    return Boolean(localStorage.getItem(SAFETY_SNAPSHOT_WEB_KEY));
  } catch {
    return false;
  }
}

export async function restoreLastSafetySnapshot(): Promise<{ importedCounts: Record<string, number>; safetyBackupSaved: string }> {
  let raw: string | null = null;
  if (Capacitor.isNativePlatform()) {
    const res = await Filesystem.readFile({
      path: SAFETY_SNAPSHOT_FILE,
      directory: Directory.Data,
      encoding: Encoding.UTF8,
    });
    raw = typeof res.data === 'string' ? res.data : await res.data.text();
  } else {
    raw = localStorage.getItem(SAFETY_SNAPSHOT_WEB_KEY);
  }
  if (!raw) {
    throw new Error('Tidak ada cadangan pengaman yang tersimpan.');
  }
  return restoreBackupSafely(raw, 'replace');
}

export async function restoreBackupSafely(
  rawText: string,
  strategy: 'merge' | 'replace' = 'merge'
): Promise<{ importedCounts: Record<string, number>; safetyBackupSaved: string }> {
  const check = validateBackupJson(rawText);
  if (!check.valid) throw new Error(check.error);

  // Create automatic safety snapshot before restore (fixed slot)
  const safety = await buildBackupPayload();
  const safetyJson = JSON.stringify(safety);
  let safetyBackupSaved = SAFETY_SNAPSHOT_FILE;
  try {
    if (Capacitor.isNativePlatform()) {
      await Filesystem.writeFile({
        path: SAFETY_SNAPSHOT_FILE,
        data: safetyJson,
        directory: Directory.Data,
        encoding: Encoding.UTF8,
      });
    } else {
      localStorage.setItem(SAFETY_SNAPSHOT_WEB_KEY, safetyJson);
      safetyBackupSaved = SAFETY_SNAPSHOT_WEB_KEY;
    }
  } catch {
    if (strategy === 'replace') {
      throw new Error('Gagal menyimpan cadangan pengaman sebelum mengganti data. Pemulihan dibatalkan agar data Anda tetap aman.');
    }
    safetyBackupSaved = '';
  }

  const d = check.payload.data;
  const counts: Record<string, number> = {};

  await runInTransaction(async (db) => {
    if (strategy === 'replace') {
      await db.execute(`DELETE FROM exam_answers;`);
      await db.execute(`DELETE FROM exam_sessions;`);
      await db.execute(`DELETE FROM exam_results;`);
      await db.execute(`DELETE FROM learning_sessions;`);
      await db.execute(`DELETE FROM question_attempts;`);
      await db.execute(`DELETE FROM learning_progress;`);
      await db.execute(`DELETE FROM bookmarks;`);
      await db.execute(`DELETE FROM question_flags;`);
      await db.execute(`DELETE FROM daily_goals;`);
      await db.execute(`DELETE FROM daily_activity;`);
      await db.execute(`DELETE FROM flashcard_progress;`);
      await db.execute(`DELETE FROM app_settings;`);
    }

    const insertMany = async (table: string, rows: unknown[], cols: string[], mode: 'IGNORE' | 'REPLACE') => {
      if (!Array.isArray(rows) || rows.length === 0) {
        counts[table] = 0;
        return;
      }
      const placeholders = cols.map(() => '?').join(', ');
      let ok = 0;
      for (const r of rows) {
        const obj = r as Record<string, unknown>;
        const vals = cols.map((c) => (obj[c] === undefined ? null : obj[c]));
        const res = await db.run(
          `INSERT OR ${mode} INTO ${table} (${cols.join(', ')}) VALUES (${placeholders})`,
          vals
        );
        ok += res.changes;
      }
      counts[table] = ok;
    };

    await insertMany('app_settings', d.app_settings, ['key', 'value', 'updated_at'], 'REPLACE');
    await insertMany(
      'exam_sessions',
      d.exam_sessions,
      ['id', 'mode', 'package_id', 'title', 'track_id', 'question_ids_json', 'total_questions', 'duration_seconds', 'started_at', 'deadline_at', 'submitted_at', 'status', 'current_index', 'created_at', 'updated_at'],
      'IGNORE'
    );
    await insertMany(
      'exam_answers',
      d.exam_answers,
      ['session_id', 'question_id', 'selected_option', 'is_doubtful', 'time_spent_seconds', 'answered_at'],
      'IGNORE'
    );
    await insertMany(
      'exam_results',
      d.exam_results,
      ['id', 'session_id', 'mode', 'package_id', 'title', 'regulation_version', 'track_id', 'twk_score', 'tiu_score', 'tkp_score', 'total_score', 'correct_count', 'wrong_count', 'unanswered_count', 'accuracy_pct', 'duration_used_seconds', 'passed_overall', 'passed_twk', 'passed_tiu', 'passed_tkp', 'passed_total', 'breakdown_json', 'items_snapshot_json', 'completed_at'],
      'IGNORE'
    );
    await insertMany(
      'learning_sessions',
      d.learning_sessions ?? [],
      ['id', 'filter_type', 'filter_value', 'title', 'current_index', 'total_questions', 'completed_questions', 'created_at', 'updated_at'],
      'IGNORE'
    );
    await insertMany(
      'question_attempts',
      d.question_attempts ?? [],
      ['id', 'question_id', 'source_mode', 'session_id', 'category', 'competency', 'subcompetency', 'selected_option', 'correct_answer', 'is_correct', 'score_awarded', 'max_score', 'time_spent_seconds', 'attempted_at'],
      'IGNORE'
    );
    await insertMany(
      'learning_progress',
      d.learning_progress,
      ['question_id', 'category', 'competency', 'subcompetency', 'attempts_count', 'correct_count', 'wrong_count', 'last_selected_option', 'last_is_correct', 'mastery_status', 'last_attempted_at'],
      'REPLACE'
    );
    await insertMany(
      'bookmarks',
      d.bookmarks,
      ['question_id', 'package_id', 'category', 'competency', 'subcompetency', 'preview_text', 'note', 'created_at'],
      'REPLACE'
    );
    await insertMany(
      'question_flags',
      d.question_flags ?? [],
      ['question_id', 'flag_type', 'updated_at'],
      'REPLACE'
    );
    await insertMany(
      'daily_goals',
      d.daily_goals ?? [],
      ['id', 'target_questions', 'target_minutes', 'target_materials', 'target_flashcards', 'updated_at'],
      'REPLACE'
    );
    await insertMany(
      'daily_activity',
      d.daily_activity ?? [],
      ['date_key', 'questions_answered', 'study_minutes', 'materials_studied', 'flashcards_reviewed', 'updated_at'],
      'REPLACE'
    );
    await insertMany(
      'flashcard_progress',
      d.flashcard_progress ?? [],
      ['flashcard_id', 'status', 'review_count', 'last_reviewed_at'],
      'REPLACE'
    );
  });

  return { importedCounts: counts, safetyBackupSaved };
}
