/**
 * SQLite Schema — SKD CPNS 2026 - CAT Tryout & Learning
 * Memisahkan data pengguna dari bank soal (bank soal berada di aset lokal terversi).
 * Mendukung 16 tabel wajib dengan foreign key, indeks, dan unique constraint.
 */

export const SCHEMA_V1_STATEMENTS: string[] = [
  `CREATE TABLE IF NOT EXISTS app_settings (
    key TEXT PRIMARY KEY NOT NULL,
    value TEXT NOT NULL,
    updated_at INTEGER NOT NULL
  );`,

  `CREATE TABLE IF NOT EXISTS exam_sessions (
    id TEXT PRIMARY KEY NOT NULL,
    mode TEXT NOT NULL,
    package_id TEXT NOT NULL,
    title TEXT NOT NULL,
    track_id TEXT NOT NULL DEFAULT 'umum',
    question_ids_json TEXT NOT NULL,
    total_questions INTEGER NOT NULL,
    duration_seconds INTEGER NOT NULL,
    started_at INTEGER NOT NULL,
    deadline_at INTEGER NOT NULL,
    submitted_at INTEGER,
    status TEXT NOT NULL DEFAULT 'in_progress',
    current_index INTEGER NOT NULL DEFAULT 0,
    created_at INTEGER NOT NULL,
    updated_at INTEGER NOT NULL
  );`,

  `CREATE INDEX IF NOT EXISTS idx_exam_sessions_status ON exam_sessions(status);`,
  `CREATE INDEX IF NOT EXISTS idx_exam_sessions_pkg ON exam_sessions(package_id);`,

  `CREATE TABLE IF NOT EXISTS exam_answers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id TEXT NOT NULL,
    question_id TEXT NOT NULL,
    selected_option TEXT,
    is_doubtful INTEGER NOT NULL DEFAULT 0,
    time_spent_seconds INTEGER NOT NULL DEFAULT 0,
    answered_at INTEGER NOT NULL,
    UNIQUE(session_id, question_id),
    FOREIGN KEY(session_id) REFERENCES exam_sessions(id) ON DELETE CASCADE
  );`,

  `CREATE INDEX IF NOT EXISTS idx_exam_answers_session ON exam_answers(session_id);`,
  `CREATE INDEX IF NOT EXISTS idx_exam_answers_question ON exam_answers(question_id);`,

  `CREATE TABLE IF NOT EXISTS exam_results (
    id TEXT PRIMARY KEY NOT NULL,
    session_id TEXT NOT NULL UNIQUE,
    mode TEXT NOT NULL,
    package_id TEXT NOT NULL,
    title TEXT NOT NULL,
    regulation_version TEXT NOT NULL,
    track_id TEXT NOT NULL,
    twk_score INTEGER NOT NULL,
    tiu_score INTEGER NOT NULL,
    tkp_score INTEGER NOT NULL,
    total_score INTEGER NOT NULL,
    correct_count INTEGER NOT NULL,
    wrong_count INTEGER NOT NULL,
    unanswered_count INTEGER NOT NULL,
    accuracy_pct REAL NOT NULL,
    duration_used_seconds INTEGER NOT NULL,
    passed_overall INTEGER NOT NULL,
    passed_twk INTEGER NOT NULL,
    passed_tiu INTEGER NOT NULL,
    passed_tkp INTEGER NOT NULL,
    passed_total INTEGER NOT NULL,
    breakdown_json TEXT NOT NULL,
    items_snapshot_json TEXT NOT NULL,
    completed_at INTEGER NOT NULL
  );`,

  `CREATE INDEX IF NOT EXISTS idx_exam_results_completed ON exam_results(completed_at DESC);`,
  `CREATE INDEX IF NOT EXISTS idx_exam_results_pkg ON exam_results(package_id);`,

  `CREATE TABLE IF NOT EXISTS learning_sessions (
    id TEXT PRIMARY KEY NOT NULL,
    filter_type TEXT NOT NULL,
    filter_value TEXT NOT NULL,
    title TEXT NOT NULL,
    current_index INTEGER NOT NULL DEFAULT 0,
    total_questions INTEGER NOT NULL DEFAULT 0,
    completed_questions INTEGER NOT NULL DEFAULT 0,
    created_at INTEGER NOT NULL,
    updated_at INTEGER NOT NULL
  );`,

  `CREATE TABLE IF NOT EXISTS question_attempts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question_id TEXT NOT NULL,
    source_mode TEXT NOT NULL,
    session_id TEXT,
    category TEXT NOT NULL,
    competency TEXT NOT NULL,
    subcompetency TEXT NOT NULL,
    selected_option TEXT NOT NULL,
    correct_answer TEXT NOT NULL,
    is_correct INTEGER NOT NULL,
    score_awarded INTEGER NOT NULL,
    max_score INTEGER NOT NULL,
    time_spent_seconds INTEGER NOT NULL DEFAULT 0,
    attempted_at INTEGER NOT NULL
  );`,

  `CREATE INDEX IF NOT EXISTS idx_qa_question ON question_attempts(question_id);`,
  `CREATE INDEX IF NOT EXISTS idx_qa_category ON question_attempts(category, competency);`,
  `CREATE INDEX IF NOT EXISTS idx_qa_time ON question_attempts(attempted_at DESC);`,

  `CREATE TABLE IF NOT EXISTS learning_progress (
    question_id TEXT PRIMARY KEY NOT NULL,
    category TEXT NOT NULL,
    competency TEXT NOT NULL,
    subcompetency TEXT NOT NULL,
    attempts_count INTEGER NOT NULL DEFAULT 0,
    correct_count INTEGER NOT NULL DEFAULT 0,
    wrong_count INTEGER NOT NULL DEFAULT 0,
    last_selected_option TEXT,
    last_is_correct INTEGER NOT NULL DEFAULT 0,
    mastery_status TEXT NOT NULL DEFAULT 'new',
    last_attempted_at INTEGER NOT NULL
  );`,

  `CREATE INDEX IF NOT EXISTS idx_lp_cat ON learning_progress(category, competency);`,
  `CREATE INDEX IF NOT EXISTS idx_lp_mastery ON learning_progress(mastery_status);`,

  `CREATE TABLE IF NOT EXISTS bookmarks (
    question_id TEXT PRIMARY KEY NOT NULL,
    package_id TEXT NOT NULL,
    category TEXT NOT NULL,
    competency TEXT NOT NULL,
    subcompetency TEXT NOT NULL,
    preview_text TEXT NOT NULL,
    note TEXT,
    created_at INTEGER NOT NULL
  );`,

  `CREATE INDEX IF NOT EXISTS idx_bookmarks_cat ON bookmarks(category, competency);`,
  `CREATE INDEX IF NOT EXISTS idx_bookmarks_created ON bookmarks(created_at DESC);`,

  `CREATE TABLE IF NOT EXISTS question_flags (
    question_id TEXT NOT NULL,
    flag_type TEXT NOT NULL,
    updated_at INTEGER NOT NULL,
    PRIMARY KEY(question_id, flag_type)
  );`,

  `CREATE TABLE IF NOT EXISTS daily_goals (
    id INTEGER PRIMARY KEY CHECK (id = 1),
    target_questions INTEGER NOT NULL DEFAULT 30,
    target_minutes INTEGER NOT NULL DEFAULT 45,
    target_materials INTEGER NOT NULL DEFAULT 2,
    target_flashcards INTEGER NOT NULL DEFAULT 15,
    updated_at INTEGER NOT NULL
  );`,

  `CREATE TABLE IF NOT EXISTS daily_activity (
    date_key TEXT PRIMARY KEY NOT NULL,
    questions_answered INTEGER NOT NULL DEFAULT 0,
    study_minutes INTEGER NOT NULL DEFAULT 0,
    materials_studied INTEGER NOT NULL DEFAULT 0,
    flashcards_reviewed INTEGER NOT NULL DEFAULT 0,
    updated_at INTEGER NOT NULL
  );`,

  `CREATE TABLE IF NOT EXISTS flashcards (
    id TEXT PRIMARY KEY NOT NULL,
    category TEXT NOT NULL,
    competency TEXT NOT NULL,
    front TEXT NOT NULL,
    back TEXT NOT NULL,
    explanation TEXT NOT NULL
  );`,

  `CREATE TABLE IF NOT EXISTS flashcard_progress (
    flashcard_id TEXT PRIMARY KEY NOT NULL,
    status TEXT NOT NULL DEFAULT 'new',
    review_count INTEGER NOT NULL DEFAULT 0,
    last_reviewed_at INTEGER NOT NULL
  );`,

  `CREATE TABLE IF NOT EXISTS question_bank_versions (
    version TEXT PRIMARY KEY NOT NULL,
    regulation_version TEXT NOT NULL,
    total_packages INTEGER NOT NULL,
    total_questions INTEGER NOT NULL,
    installed_at INTEGER NOT NULL,
    notes TEXT
  );`,

  `CREATE TABLE IF NOT EXISTS app_changelogs (
    version TEXT PRIMARY KEY NOT NULL,
    release_date TEXT NOT NULL,
    notes_json TEXT NOT NULL,
    applied_at INTEGER NOT NULL
  );`,

  `CREATE TABLE IF NOT EXISTS activity_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    event_type TEXT NOT NULL,
    detail TEXT NOT NULL,
    created_at INTEGER NOT NULL
  );`,

  `CREATE INDEX IF NOT EXISTS idx_activity_logs_time ON activity_logs(created_at DESC);`,

  `CREATE TABLE IF NOT EXISTS schema_migrations (
    version INTEGER PRIMARY KEY NOT NULL,
    applied_at INTEGER NOT NULL,
    description TEXT NOT NULL
  );`,
];
