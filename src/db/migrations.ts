import { APP_INFO } from '../config/appInfo';
import { ACTIVE_REGULATION } from '../config/regulation';
import { SCHEMA_V1_STATEMENTS } from './schema';

export interface SQLRunner {
  execute(sql: string): Promise<void>;
  run(sql: string, params?: unknown[]): Promise<{ changes: number }>;
  query<T = Record<string, unknown>>(sql: string, params?: unknown[]): Promise<T[]>;
}

/**
 * Sistem migrasi database non-destruktif berbasis versi.
 * Tidak pernah menghapus data pengguna ketika APK atau bank soal diperbarui.
 */
export async function runMigrations(db: SQLRunner): Promise<void> {
  await db.execute(`PRAGMA foreign_keys = ON;`);
  await db.execute(
    `CREATE TABLE IF NOT EXISTS schema_migrations (
      version INTEGER PRIMARY KEY NOT NULL,
      applied_at INTEGER NOT NULL,
      description TEXT NOT NULL
    );`
  );

  const appliedRows = await db.query<{ version: number }>(
    `SELECT version FROM schema_migrations ORDER BY version ASC`
  );
  const applied = new Set(appliedRows.map((r) => Number(r.version)));
  const now = Date.now();

  if (!applied.has(1)) {
    for (const stmt of SCHEMA_V1_STATEMENTS) {
      await db.execute(stmt);
    }
    await db.run(
      `INSERT OR IGNORE INTO daily_goals (id, target_questions, target_minutes, target_materials, target_flashcards, updated_at)
       VALUES (1, 30, 45, 2, 15, ?)`,
      [now]
    );
    await db.run(
      `INSERT OR IGNORE INTO app_settings (key, value, updated_at) VALUES (?, ?, ?)`,
      ['selected_track', 'umum', now]
    );
    await db.run(
      `INSERT OR IGNORE INTO app_settings (key, value, updated_at) VALUES (?, ?, ?)`,
      ['regulation_version', ACTIVE_REGULATION.version, now]
    );
    await db.run(
      `INSERT INTO schema_migrations (version, applied_at, description) VALUES (?, ?, ?)`,
      [1, now, 'Initial SKD CPNS 2026 offline schema (16 core tables + indexes)']
    );
  }

  // Always record latest bank version & changelog non-destructively
  await db.run(
    `INSERT OR IGNORE INTO question_bank_versions (version, regulation_version, total_packages, total_questions, installed_at, notes)
     VALUES (?, ?, ?, ?, ?, ?)`,
    [
      APP_INFO.bankVersion,
      ACTIVE_REGULATION.version,
      30,
      3300,
      now,
      'Bank soal 30 paket lengkap (900 TWK, 1.050 TIU, 1.350 TKP)',
    ]
  );

  for (const log of APP_INFO.changelog) {
    await db.run(
      `INSERT OR IGNORE INTO app_changelogs (version, release_date, notes_json, applied_at)
       VALUES (?, ?, ?, ?)`,
      [log.version, log.date, JSON.stringify(log.notes), now]
    );
  }
}
