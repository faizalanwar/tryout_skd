import { Capacitor } from '@capacitor/core';
import {
  CapacitorSQLite,
  SQLiteConnection,
  SQLiteDBConnection,
} from '@capacitor-community/sqlite';
import initSqlJs, { Database as SqlJsDatabase } from 'sql.js';
import { runMigrations, SQLRunner } from './migrations';

const DB_NAME = 'skd_cpns_2026_user';
const WEB_IDB_NAME = 'skd_cpns_2026_web_sqlite';
const WEB_IDB_STORE = 'db_dump';
const WEB_IDB_KEY = 'sqlite_binary';

class NativeSQLiteAdapter implements SQLRunner {
  private conn: SQLiteDBConnection;
  private inTx = false;
  constructor(conn: SQLiteDBConnection) {
    this.conn = conn;
  }
  async beginTransaction(): Promise<void> {
    await this.conn.beginTransaction();
    this.inTx = true;
  }
  async commitTransaction(): Promise<void> {
    try {
      await this.conn.commitTransaction();
    } finally {
      this.inTx = false;
    }
  }
  async rollbackTransaction(): Promise<void> {
    try {
      await this.conn.rollbackTransaction();
    } finally {
      this.inTx = false;
    }
  }
  async execute(sql: string): Promise<void> {
    await this.conn.execute(sql, !this.inTx);
  }
  async run(sql: string, params: unknown[] = []): Promise<{ changes: number }> {
    const res = await this.conn.run(sql, params as never[], !this.inTx);
    return { changes: res.changes?.changes ?? 0 };
  }
  async query<T = Record<string, unknown>>(sql: string, params: unknown[] = []): Promise<T[]> {
    const res = await this.conn.query(sql, params as never[]);
    return (res.values ?? []) as T[];
  }
}

/**
 * Fallback SQLite asli (sql.js WASM lokal + persistensi IndexedDB) untuk preview/pengujian web.
 * Pada perangkat Android APK, aplikasi SELALU memakai NativeSQLiteAdapter (@capacitor-community/sqlite).
 */
class WebSqlJsAdapter implements SQLRunner {
  private db: SqlJsDatabase;
  private persistTimer: number | null = null;
  private inTx = false;
  constructor(db: SqlJsDatabase) {
    this.db = db;
  }
  private clearPersistTimer() {
    if (this.persistTimer !== null) {
      window.clearTimeout(this.persistTimer);
      this.persistTimer = null;
    }
  }
  private schedulePersist() {
    if (this.inTx) return;
    this.clearPersistTimer();
    this.persistTimer = window.setTimeout(() => {
      this.persistTimer = null;
      void this.persistNow();
    }, 120);
  }
  beginTransaction(): void {
    this.clearPersistTimer();
    this.db.run('BEGIN TRANSACTION;');
    this.inTx = true;
  }
  async commitTransaction(): Promise<void> {
    try {
      this.db.run('COMMIT;');
    } finally {
      this.inTx = false;
    }
    await this.persistNow();
  }
  rollbackTransaction(): void {
    try {
      this.db.run('ROLLBACK;');
    } catch {
      // ignore rollback error
    } finally {
      this.inTx = false;
    }
  }
  async persistNow(): Promise<void> {
    try {
      const data = this.db.export();
      await idbSet(WEB_IDB_KEY, data);
    } catch (e) {
      console.warn('Web SQLite persist failed:', e);
    }
  }
  async execute(sql: string): Promise<void> {
    this.db.run(sql);
    this.schedulePersist();
  }
  async run(sql: string, params: unknown[] = []): Promise<{ changes: number }> {
    const stmt = this.db.prepare(sql);
    try {
      stmt.bind(params as (string | number | null | Uint8Array)[]);
      stmt.step();
    } finally {
      stmt.free();
    }
    const changes = this.db.getRowsModified();
    this.schedulePersist();
    return { changes };
  }
  async query<T = Record<string, unknown>>(sql: string, params: unknown[] = []): Promise<T[]> {
    const stmt = this.db.prepare(sql);
    const out: T[] = [];
    try {
      stmt.bind(params as (string | number | null | Uint8Array)[]);
      while (stmt.step()) {
        out.push(stmt.getAsObject() as T);
      }
    } finally {
      stmt.free();
    }
    return out;
  }
}

function openWebIDB(): Promise<IDBDatabase> {
  return new Promise((resolve, reject) => {
    const req = indexedDB.open(WEB_IDB_NAME, 1);
    req.onupgradeneeded = () => {
      const idb = req.result;
      if (!idb.objectStoreNames.contains(WEB_IDB_STORE)) {
        idb.createObjectStore(WEB_IDB_STORE);
      }
    };
    req.onsuccess = () => resolve(req.result);
    req.onerror = () => reject(req.error);
  });
}

async function idbGet(key: string): Promise<Uint8Array | null> {
  const idb = await openWebIDB();
  return new Promise((resolve, reject) => {
    const tx = idb.transaction(WEB_IDB_STORE, 'readonly');
    const req = tx.objectStore(WEB_IDB_STORE).get(key);
    req.onsuccess = () => resolve((req.result as Uint8Array) ?? null);
    req.onerror = () => reject(req.error);
  });
}

async function idbSet(key: string, value: Uint8Array): Promise<void> {
  const idb = await openWebIDB();
  return new Promise((resolve, reject) => {
    const tx = idb.transaction(WEB_IDB_STORE, 'readwrite');
    tx.objectStore(WEB_IDB_STORE).put(value, key);
    tx.oncomplete = () => resolve();
    tx.onerror = () => reject(tx.error);
  });
}

let cachedRunner: SQLRunner | null = null;
let initPromise: Promise<SQLRunner> | null = null;
let activeEngineLabel: 'Android SQLite (Native)' | 'SQLite WebAssembly (Offline Preview)' =
  'Android SQLite (Native)';

export function getDatabaseEngineLabel(): string {
  return activeEngineLabel;
}

export async function getDB(): Promise<SQLRunner> {
  if (cachedRunner) return cachedRunner;
  if (initPromise) return initPromise;

  initPromise = (async () => {
    if (Capacitor.isNativePlatform()) {
      const sqlite = new SQLiteConnection(CapacitorSQLite);
      const retCC = await sqlite.checkConnectionsConsistency();
      const isConn = (await sqlite.isConnection(DB_NAME, false)).result;
      let conn: SQLiteDBConnection;
      if (retCC.result && isConn) {
        conn = await sqlite.retrieveConnection(DB_NAME, false);
      } else {
        conn = await sqlite.createConnection(DB_NAME, false, 'no-encryption', 1, false);
      }
      await conn.open();
      activeEngineLabel = 'Android SQLite (Native)';
      const adapter = new NativeSQLiteAdapter(conn);
      await runMigrations(adapter);
      cachedRunner = adapter;
      return adapter;
    }

    // Web preview fallback using local bundled wasm (zero CDN)
    const SQL = await initSqlJs({
      locateFile: () => './wasm/sql-wasm.wasm',
    });
    const saved = await idbGet(WEB_IDB_KEY).catch(() => null);
    const sqlDb = saved ? new SQL.Database(saved) : new SQL.Database();
    activeEngineLabel = 'SQLite WebAssembly (Offline Preview)';
    const adapter = new WebSqlJsAdapter(sqlDb);
    await runMigrations(adapter);
    await adapter.persistNow();
    cachedRunner = adapter;
    return adapter;
  })().catch((err) => {
    initPromise = null;
    throw err;
  });

  return initPromise;
}

let txChain: Promise<unknown> = Promise.resolve();

export function runInTransaction<T>(fn: (db: SQLRunner) => Promise<T>): Promise<T> {
  const run = async (): Promise<T> => {
    const db = await getDB();
    if (db instanceof NativeSQLiteAdapter) {
      await db.beginTransaction();
      try {
        const result = await fn(db);
        await db.commitTransaction();
        return result;
      } catch (err) {
        try {
          await db.rollbackTransaction();
        } catch {
          // ignore rollback error
        }
        throw err;
      }
    }
    if (db instanceof WebSqlJsAdapter) {
      db.beginTransaction();
      try {
        const result = await fn(db);
        await db.commitTransaction();
        return result;
      } catch (err) {
        db.rollbackTransaction();
        throw err;
      }
    }
    await db.execute('BEGIN TRANSACTION;');
    try {
      const result = await fn(db);
      await db.execute('COMMIT;');
      return result;
    } catch (err) {
      try {
        await db.execute('ROLLBACK;');
      } catch {
        // ignore rollback error
      }
      throw err;
    }
  };

  // Serialize transactions so concurrent UI saves never nest beginTransaction().
  const next = txChain.then(run, run);
  txChain = next.catch(() => undefined);
  return next;
}

export function getLocalDateKey(date: Date = new Date()): string {
  const y = date.getFullYear();
  const m = String(date.getMonth() + 1).padStart(2, '0');
  const d = String(date.getDate()).padStart(2, '0');
  return `${y}-${m}-${d}`;
}
