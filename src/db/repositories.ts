import {
  AppSettings,
  Bookmark,
  Category,
  DailyActivity,
  DailyGoal,
  ExamAnswer,
  ExamResult,
  ExamSession,
  Flashcard,
  FlashcardProgress,
  LearningProgress,
  Question,
  QuestionAttempt,
} from '../types';
import { getDB, getLocalDateKey, runInTransaction } from './sqliteService';

function getPreviewText(q: Question): string {
  const txt = q.question.content.find((b) => b.type === 'text');
  if (!txt || txt.type !== 'text') return q.indicator;
  const clean = txt.value.replace(/\s+/g, ' ').trim();
  return clean.length > 140 ? clean.slice(0, 140) + '...' : clean;
}

// ============================================================
// Settings & Changelogs
// ============================================================
export async function getSetting(key: string, fallback = ''): Promise<string> {
  const db = await getDB();
  const rows = await db.query<{ value: string }>(
    `SELECT value FROM app_settings WHERE key = ?`,
    [key]
  );
  return rows.length > 0 ? rows[0].value : fallback;
}

export async function setSetting(key: string, value: string): Promise<void> {
  const db = await getDB();
  await db.run(
    `INSERT INTO app_settings (key, value, updated_at) VALUES (?, ?, ?)
     ON CONFLICT(key) DO UPDATE SET value = excluded.value, updated_at = excluded.updated_at`,
    [key, value, Date.now()]
  );
}

export async function logActivity(eventType: string, detail: string): Promise<void> {
  const db = await getDB();
  await db.run(
    `INSERT INTO activity_logs (event_type, detail, created_at) VALUES (?, ?, ?)`,
    [eventType, detail, Date.now()]
  );
}

export async function getBankVersions() {
  const db = await getDB();
  return db.query<{
    version: string;
    regulation_version: string;
    total_packages: number;
    total_questions: number;
    installed_at: number;
    notes: string;
  }>(`SELECT * FROM question_bank_versions ORDER BY installed_at DESC`);
}

// ============================================================
// Bookmarks (permanen, tidak bergantung pada sesi tryout)
// ============================================================
export async function isBookmarked(questionId: string): Promise<boolean> {
  const db = await getDB();
  const rows = await db.query<{ question_id: string }>(
    `SELECT question_id FROM bookmarks WHERE question_id = ?`,
    [questionId]
  );
  return rows.length > 0;
}

export async function getAllBookmarkIds(): Promise<Set<string>> {
  const db = await getDB();
  const rows = await db.query<{ question_id: string }>(`SELECT question_id FROM bookmarks`);
  return new Set(rows.map((r) => r.question_id));
}

export async function getBookmarks(filters?: {
  category?: Category | 'ALL';
  competency?: string;
  search?: string;
}): Promise<Bookmark[]> {
  const db = await getDB();
  const conds: string[] = [];
  const params: unknown[] = [];
  if (filters?.category && filters.category !== 'ALL') {
    conds.push('category = ?');
    params.push(filters.category);
  }
  if (filters?.competency && filters.competency !== 'ALL') {
    conds.push('competency = ?');
    params.push(filters.competency);
  }
  if (filters?.search && filters.search.trim()) {
    conds.push('(preview_text LIKE ? OR competency LIKE ? OR subcompetency LIKE ? OR question_id LIKE ?)');
    const like = `%${filters.search.trim()}%`;
    params.push(like, like, like, like);
  }
  const where = conds.length ? `WHERE ${conds.join(' AND ')}` : '';
  return db.query<Bookmark>(
    `SELECT * FROM bookmarks ${where} ORDER BY created_at DESC`,
    params
  );
}

export async function toggleBookmark(q: Question): Promise<boolean> {
  const db = await getDB();
  const exists = await isBookmarked(q.id);
  if (exists) {
    await db.run(`DELETE FROM bookmarks WHERE question_id = ?`, [q.id]);
    return false;
  }
  await db.run(
    `INSERT OR REPLACE INTO bookmarks (question_id, package_id, category, competency, subcompetency, preview_text, note, created_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
    [q.id, q.package_id, q.category, q.competency, q.subcompetency, getPreviewText(q), null, Date.now()]
  );
  return true;
}

export async function removeBookmark(questionId: string): Promise<void> {
  const db = await getDB();
  await db.run(`DELETE FROM bookmarks WHERE question_id = ?`, [questionId]);
}

// ============================================================
// Exam Sessions & Autosave Answers
// ============================================================
export async function createExamSession(session: ExamSession): Promise<void> {
  await runInTransaction(async (db) => {
    await db.run(
      `INSERT INTO exam_sessions (id, mode, package_id, title, track_id, question_ids_json, total_questions, duration_seconds, started_at, deadline_at, submitted_at, status, current_index, created_at, updated_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
      [
        session.id,
        session.mode,
        session.package_id,
        session.title,
        session.track_id,
        session.question_ids_json,
        session.total_questions,
        session.duration_seconds,
        session.started_at,
        session.deadline_at,
        session.submitted_at,
        session.status,
        session.current_index,
        session.created_at,
        session.updated_at,
      ]
    );
  });
  await logActivity('exam_start', `Memulai sesi ${session.title}`);
}

export async function getExamSession(id: string): Promise<ExamSession | null> {
  const db = await getDB();
  const rows = await db.query<ExamSession>(`SELECT * FROM exam_sessions WHERE id = ?`, [id]);
  return rows[0] ?? null;
}

export async function getActiveExamSessions(): Promise<ExamSession[]> {
  const db = await getDB();
  return db.query<ExamSession>(
    `SELECT * FROM exam_sessions WHERE status = 'in_progress' ORDER BY updated_at DESC`
  );
}

export async function updateExamSessionIndex(sessionId: string, index: number): Promise<void> {
  const db = await getDB();
  await db.run(
    `UPDATE exam_sessions SET current_index = ?, updated_at = ? WHERE id = ?`,
    [index, Date.now(), sessionId]
  );
}

export async function upsertExamAnswer(
  sessionId: string,
  questionId: string,
  selectedOption: string | null,
  isDoubtful: boolean,
  addTimeSeconds = 0
): Promise<void> {
  const now = Date.now();
  await runInTransaction(async (db) => {
    await db.run(
      `INSERT INTO exam_answers (session_id, question_id, selected_option, is_doubtful, time_spent_seconds, answered_at)
       VALUES (?, ?, ?, ?, ?, ?)
       ON CONFLICT(session_id, question_id) DO UPDATE SET
         selected_option = excluded.selected_option,
         is_doubtful = excluded.is_doubtful,
         time_spent_seconds = exam_answers.time_spent_seconds + excluded.time_spent_seconds,
         answered_at = excluded.answered_at`,
      [sessionId, questionId, selectedOption, isDoubtful ? 1 : 0, Math.max(0, Math.round(addTimeSeconds)), now]
    );
    await db.run(`UPDATE exam_sessions SET updated_at = ? WHERE id = ?`, [now, sessionId]);
  });
}

export async function getExamAnswers(sessionId: string): Promise<ExamAnswer[]> {
  const db = await getDB();
  return db.query<ExamAnswer>(
    `SELECT * FROM exam_answers WHERE session_id = ?`,
    [sessionId]
  );
}

export async function finalizeExamAndSaveResult(
  sessionId: string,
  status: 'submitted' | 'expired',
  result: ExamResult,
  attempts: Omit<QuestionAttempt, 'id'>[],
  durationUsedMinutes: number
): Promise<void> {
  const now = Date.now();
  const dateKey = getLocalDateKey();
  await runInTransaction(async (db) => {
    await db.run(
      `UPDATE exam_sessions SET status = ?, submitted_at = ?, updated_at = ? WHERE id = ?`,
      [status, now, now, sessionId]
    );
    await db.run(
      `INSERT INTO exam_results (
        id, session_id, mode, package_id, title, regulation_version, track_id,
        twk_score, tiu_score, tkp_score, total_score, correct_count, wrong_count, unanswered_count,
        accuracy_pct, duration_used_seconds, passed_overall, passed_twk, passed_tiu, passed_tkp, passed_total,
        breakdown_json, items_snapshot_json, completed_at
      ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
      [
        result.id,
        result.session_id,
        result.mode,
        result.package_id,
        result.title,
        result.regulation_version,
        result.track_id,
        result.twk_score,
        result.tiu_score,
        result.tkp_score,
        result.total_score,
        result.correct_count,
        result.wrong_count,
        result.unanswered_count,
        result.accuracy_pct,
        result.duration_used_seconds,
        result.passed_overall,
        result.passed_twk,
        result.passed_tiu,
        result.passed_tkp,
        result.passed_total,
        result.breakdown_json,
        result.items_snapshot_json,
        result.completed_at,
      ]
    );

    for (const a of attempts) {
      await db.run(
        `INSERT INTO question_attempts (question_id, source_mode, session_id, category, competency, subcompetency, selected_option, correct_answer, is_correct, score_awarded, max_score, time_spent_seconds, attempted_at)
         VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
        [
          a.question_id,
          a.source_mode,
          a.session_id,
          a.category,
          a.competency,
          a.subcompetency,
          a.selected_option,
          a.correct_answer,
          a.is_correct,
          a.score_awarded,
          a.max_score,
          a.time_spent_seconds,
          a.attempted_at,
        ]
      );
      await upsertLearningProgressInternal(db, a, now);
    }

    await db.run(
      `INSERT INTO daily_activity (date_key, questions_answered, study_minutes, materials_studied, flashcards_reviewed, updated_at)
       VALUES (?, ?, ?, 1, 0, ?)
       ON CONFLICT(date_key) DO UPDATE SET
         questions_answered = daily_activity.questions_answered + excluded.questions_answered,
         study_minutes = daily_activity.study_minutes + excluded.study_minutes,
         materials_studied = daily_activity.materials_studied + 1,
         updated_at = excluded.updated_at`,
      [dateKey, attempts.length, durationUsedMinutes > 0 ? Math.round(durationUsedMinutes) : 0, now]
    );
  });
  await logActivity('exam_finish', `Menyelesaikan ${result.title} — skor ${result.total_score}`);
}

async function upsertLearningProgressInternal(
  db: Awaited<ReturnType<typeof getDB>>,
  a: Omit<QuestionAttempt, 'id'>,
  now: number
) {
  const existing = await db.query<LearningProgress>(
    `SELECT * FROM learning_progress WHERE question_id = ?`,
    [a.question_id]
  );
  const prev = existing[0];
  const attemptsCount = (prev?.attempts_count ?? 0) + 1;
  const correctCount = (prev?.correct_count ?? 0) + (a.is_correct ? 1 : 0);
  const wrongCount = (prev?.wrong_count ?? 0) + (a.is_correct ? 0 : 1);
  let mastery: LearningProgress['mastery_status'] = 'learning';
  if (a.is_correct && correctCount >= 1 && wrongCount === 0) mastery = 'mastered';
  else if (a.is_correct && correctCount >= 2 && correctCount >= wrongCount) mastery = 'mastered';
  else if (!a.is_correct) mastery = 'needs_review';

  await db.run(
    `INSERT INTO learning_progress (question_id, category, competency, subcompetency, attempts_count, correct_count, wrong_count, last_selected_option, last_is_correct, mastery_status, last_attempted_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
     ON CONFLICT(question_id) DO UPDATE SET
       attempts_count = excluded.attempts_count,
       correct_count = excluded.correct_count,
       wrong_count = excluded.wrong_count,
       last_selected_option = excluded.last_selected_option,
       last_is_correct = excluded.last_is_correct,
       mastery_status = excluded.mastery_status,
       last_attempted_at = excluded.last_attempted_at`,
    [
      a.question_id,
      a.category,
      a.competency,
      a.subcompetency,
      attemptsCount,
      correctCount,
      wrongCount,
      a.selected_option,
      a.is_correct,
      mastery,
      now,
    ]
  );

  if (!a.is_correct) {
    await db.run(
      `INSERT OR REPLACE INTO question_flags (question_id, flag_type, updated_at) VALUES (?, ?, ?)`,
      [a.question_id, wrongCount >= 2 ? 'frequent_wrong' : 'wrong_once', now]
    );
  }
}

export async function recordLearningAttempt(
  q: Question,
  selectedOption: 'A' | 'B' | 'C' | 'D' | 'E',
  sourceMode: QuestionAttempt['source_mode'],
  timeSpentSeconds = 0
): Promise<{ isCorrect: boolean; scoreAwarded: number; maxScore: number }> {
  const isTkp = q.category === 'TKP';
  const maxScore = 5;
  const scoreAwarded = isTkp
    ? (q.option_scores?.[selectedOption] ?? 0)
    : selectedOption === q.correct_answer
      ? 5
      : 0;
  const isCorrect = isTkp ? scoreAwarded === 5 : selectedOption === q.correct_answer;
  const now = Date.now();
  const dateKey = getLocalDateKey();

  const attempt: Omit<QuestionAttempt, 'id'> = {
    question_id: q.id,
    source_mode: sourceMode,
    session_id: null,
    category: q.category,
    competency: q.competency,
    subcompetency: q.subcompetency,
    selected_option: selectedOption,
    correct_answer: q.correct_answer,
    is_correct: isCorrect ? 1 : 0,
    score_awarded: scoreAwarded,
    max_score: maxScore,
    time_spent_seconds: Math.max(0, Math.round(timeSpentSeconds)),
    attempted_at: now,
  };

  await runInTransaction(async (db) => {
    await db.run(
      `INSERT INTO question_attempts (question_id, source_mode, session_id, category, competency, subcompetency, selected_option, correct_answer, is_correct, score_awarded, max_score, time_spent_seconds, attempted_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
      [
        attempt.question_id,
        attempt.source_mode,
        attempt.session_id,
        attempt.category,
        attempt.competency,
        attempt.subcompetency,
        attempt.selected_option,
        attempt.correct_answer,
        attempt.is_correct,
        attempt.score_awarded,
        attempt.max_score,
        attempt.time_spent_seconds,
        attempt.attempted_at,
      ]
    );
    await upsertLearningProgressInternal(db, attempt, now);
    await db.run(
      `INSERT INTO daily_activity (date_key, questions_answered, study_minutes, materials_studied, flashcards_reviewed, updated_at)
       VALUES (?, 1, ?, 0, 0, ?)
       ON CONFLICT(date_key) DO UPDATE SET
         questions_answered = daily_activity.questions_answered + 1,
         study_minutes = daily_activity.study_minutes + excluded.study_minutes,
         updated_at = excluded.updated_at`,
      [dateKey, timeSpentSeconds >= 30 ? Math.round(timeSpentSeconds / 60) : 0, now]
    );
  });

  return { isCorrect, scoreAwarded, maxScore };
}

// ============================================================
// Results, History, Analytics, Remedial
// ============================================================
export async function getAllExamResults(): Promise<ExamResult[]> {
  const db = await getDB();
  return db.query<ExamResult>(`SELECT * FROM exam_results ORDER BY completed_at DESC`);
}

export async function getExamResultById(id: string): Promise<ExamResult | null> {
  const db = await getDB();
  const rows = await db.query<ExamResult>(`SELECT * FROM exam_results WHERE id = ?`, [id]);
  return rows[0] ?? null;
}

export async function getLearningProgressMap(): Promise<Map<string, LearningProgress>> {
  const db = await getDB();
  const rows = await db.query<LearningProgress>(`SELECT * FROM learning_progress`);
  const map = new Map<string, LearningProgress>();
  for (const r of rows) map.set(r.question_id, r);
  return map;
}

export async function getWrongQuestionIds(frequentOnly = false): Promise<string[]> {
  const db = await getDB();
  const sql = frequentOnly
    ? `SELECT question_id FROM learning_progress WHERE wrong_count >= 2 ORDER BY wrong_count DESC, last_attempted_at DESC`
    : `SELECT question_id FROM learning_progress WHERE wrong_count > 0 AND mastery_status != 'mastered' ORDER BY wrong_count DESC, last_attempted_at DESC`;
  const rows = await db.query<{ question_id: string }>(sql);
  return rows.map((r) => r.question_id);
}

export async function getDashboardStats() {
  const db = await getDB();
  const [results, progressRows, attemptRows, todayRow, recentLogs, bmRows] = await Promise.all([
    db.query<ExamResult>(`SELECT * FROM exam_results ORDER BY completed_at DESC`),
    db.query<LearningProgress>(`SELECT * FROM learning_progress`),
    db.query<Pick<QuestionAttempt, 'category' | 'competency' | 'is_correct' | 'score_awarded' | 'max_score'>>(
      `SELECT category, competency, is_correct, score_awarded, max_score FROM question_attempts`
    ),
    db.query<DailyActivity>(`SELECT * FROM daily_activity WHERE date_key = ?`, [getLocalDateKey()]),
    db.query<{ id: number; event_type: string; detail: string; created_at: number }>(
      `SELECT * FROM activity_logs ORDER BY created_at DESC LIMIT 6`
    ),
    db.query<{ c: number }>(`SELECT COUNT(*) as c FROM bookmarks`),
  ]);

  const tryoutResults = results.filter((r) => r.mode === 'tryout');
  const lastScore = tryoutResults[0]?.total_score ?? null;
  const highestScore = tryoutResults.length
    ? Math.max(...tryoutResults.map((r) => r.total_score))
    : null;
  const avgScore = tryoutResults.length
    ? Math.round(tryoutResults.reduce((s, r) => s + r.total_score, 0) / tryoutResults.length)
    : null;

  // Competency accuracy from real attempts (TKP uses scoreSum / maxSum to match analytics & scoring)
  const compMap = new Map<
    string,
    { category: Category; competency: string; total: number; correct: number; scoreSum: number; maxSum: number }
  >();
  for (const a of attemptRows) {
    const key = `${a.category}::${a.competency}`;
    const cur = compMap.get(key) ?? {
      category: a.category,
      competency: a.competency,
      total: 0,
      correct: 0,
      scoreSum: 0,
      maxSum: 0,
    };
    cur.total += 1;
    if (a.is_correct) cur.correct += 1;
    cur.scoreSum += a.score_awarded;
    cur.maxSum += a.max_score;
    compMap.set(key, cur);
  }
  const compStats = Array.from(compMap.values())
    .map((c) => ({
      category: c.category,
      competency: c.competency,
      total: c.total,
      correct: c.correct,
      accuracy:
        c.category === 'TKP'
          ? c.maxSum > 0
            ? Math.round((c.scoreSum / c.maxSum) * 100)
            : 0
          : c.total > 0
            ? Math.round((c.correct / c.total) * 100)
            : 0,
    }))
    .sort((a, b) => b.accuracy - a.accuracy);

  return {
    totalQuestionsPracticed: progressRows.length,
    totalTryoutsCompleted: tryoutResults.length,
    lastScore,
    highestScore,
    avgScore,
    bookmarksCount: Number(bmRows[0]?.c ?? 0),
    todayActivity: todayRow[0] ?? {
      date_key: getLocalDateKey(),
      questions_answered: 0,
      study_minutes: 0,
      materials_studied: 0,
      flashcards_reviewed: 0,
      updated_at: 0,
    },
    strongestCompetency: compStats.length > 0 ? compStats[0] : null,
    weakestCompetency: compStats.length > 0 ? compStats[compStats.length - 1] : null,
    recentLogs,
  };
}

export async function getDetailedAnalytics() {
  const db = await getDB();
  const [attempts, results, progress] = await Promise.all([
    db.query<QuestionAttempt>(`SELECT * FROM question_attempts ORDER BY attempted_at ASC`),
    db.query<ExamResult>(`SELECT * FROM exam_results WHERE mode = 'tryout' ORDER BY completed_at ASC`),
    db.query<LearningProgress>(`SELECT * FROM learning_progress`),
  ]);

  const byCategory: Record<Category, { total: number; correct: number; wrong: number; scoreSum: number; maxSum: number; timeSum: number }> = {
    TWK: { total: 0, correct: 0, wrong: 0, scoreSum: 0, maxSum: 0, timeSum: 0 },
    TIU: { total: 0, correct: 0, wrong: 0, scoreSum: 0, maxSum: 0, timeSum: 0 },
    TKP: { total: 0, correct: 0, wrong: 0, scoreSum: 0, maxSum: 0, timeSum: 0 },
  };
  const byComp = new Map<string, { category: Category; competency: string; total: number; correct: number; wrong: number; scoreSum: number; maxSum: number }>();
  const bySub = new Map<string, { category: Category; competency: string; subcompetency: string; total: number; correct: number; wrong: number }>();

  for (const a of attempts) {
    const cat = byCategory[a.category];
    if (cat) {
      cat.total++;
      if (a.is_correct) cat.correct++;
      else cat.wrong++;
      cat.scoreSum += a.score_awarded;
      cat.maxSum += a.max_score;
      cat.timeSum += a.time_spent_seconds;
    }
    const ck = `${a.category}::${a.competency}`;
    const c = byComp.get(ck) ?? { category: a.category, competency: a.competency, total: 0, correct: 0, wrong: 0, scoreSum: 0, maxSum: 0 };
    c.total++;
    if (a.is_correct) c.correct++;
    else c.wrong++;
    c.scoreSum += a.score_awarded;
    c.maxSum += a.max_score;
    byComp.set(ck, c);

    const sk = `${a.category}::${a.competency}::${a.subcompetency}`;
    const s = bySub.get(sk) ?? { category: a.category, competency: a.competency, subcompetency: a.subcompetency, total: 0, correct: 0, wrong: 0 };
    s.total++;
    if (a.is_correct) s.correct++;
    else s.wrong++;
    bySub.set(sk, s);
  }

  const unansweredTotal = results.reduce((s, r) => s + r.unanswered_count, 0);
  const totalTime = attempts.reduce((s, a) => s + a.time_spent_seconds, 0);

  return {
    totalAttempts: attempts.length,
    uniqueQuestions: progress.length,
    unansweredTotal,
    avgTimePerQuestion: attempts.length > 0 ? Math.round(totalTime / attempts.length) : 0,
    byCategory,
    competencies: Array.from(byComp.values()).map((c) => ({
      ...c,
      accuracy: c.category === 'TKP'
        ? (c.maxSum > 0 ? Math.round((c.scoreSum / c.maxSum) * 100) : 0)
        : (c.total > 0 ? Math.round((c.correct / c.total) * 100) : 0),
    })).sort((a, b) => a.accuracy - b.accuracy),
    subcompetencies: Array.from(bySub.values()).map((s) => ({
      ...s,
      accuracy: s.total > 0 ? Math.round((s.correct / s.total) * 100) : 0,
    })).sort((a, b) => a.accuracy - b.accuracy),
    scoreTrend: results.map((r) => ({
      id: r.id,
      label: r.title.replace('Tryout ', 'TO '),
      date: new Date(r.completed_at).toLocaleDateString('id-ID', { day: '2-digit', month: 'short' }),
      total: r.total_score,
      twk: r.twk_score,
      tiu: r.tiu_score,
      tkp: r.tkp_score,
    })),
    remedialCount: progress.filter((p) => p.wrong_count > 0 && p.mastery_status !== 'mastered').length,
  };
}

// ============================================================
// Daily Goals & Activity
// ============================================================
export async function getDailyGoal(): Promise<DailyGoal> {
  const db = await getDB();
  const rows = await db.query<DailyGoal>(`SELECT * FROM daily_goals WHERE id = 1`);
  return (
    rows[0] ?? {
      id: 1,
      target_questions: 30,
      target_minutes: 45,
      target_materials: 2,
      target_flashcards: 15,
      updated_at: Date.now(),
    }
  );
}

export async function updateDailyGoal(g: Omit<DailyGoal, 'id' | 'updated_at'>): Promise<void> {
  const db = await getDB();
  await db.run(
    `INSERT INTO daily_goals (id, target_questions, target_minutes, target_materials, target_flashcards, updated_at)
     VALUES (1, ?, ?, ?, ?, ?)
     ON CONFLICT(id) DO UPDATE SET
       target_questions = excluded.target_questions,
       target_minutes = excluded.target_minutes,
       target_materials = excluded.target_materials,
       target_flashcards = excluded.target_flashcards,
       updated_at = excluded.updated_at`,
    [g.target_questions, g.target_minutes, g.target_materials, g.target_flashcards, Date.now()]
  );
}

export async function getRecentDailyActivities(days = 28): Promise<DailyActivity[]> {
  const db = await getDB();
  return db.query<DailyActivity>(
    `SELECT * FROM daily_activity ORDER BY date_key DESC LIMIT ?`,
    [days]
  );
}

// ============================================================
// Flashcards
// ============================================================
export async function seedFlashcardsIfNeeded(cards: Flashcard[]): Promise<void> {
  if (!cards.length) return;
  const db = await getDB();
  const existing = await db.query<{ id: string; category: string; competency: string; front: string; back: string; explanation: string }>(
    `SELECT id, category, competency, front, back, explanation FROM flashcards`
  );
  const byId = new Map(existing.map((r) => [r.id, r]));
  const toUpsert = cards.filter((c) => {
    const e = byId.get(c.id);
    return !e || e.category !== c.category || e.competency !== c.competency || e.front !== c.front || e.back !== c.back || e.explanation !== c.explanation;
  });
  if (!toUpsert.length) return;
  await runInTransaction(async (tx) => {
    for (const c of toUpsert) {
      await tx.run(
        `INSERT OR REPLACE INTO flashcards (id, category, competency, front, back, explanation) VALUES (?, ?, ?, ?, ?, ?)`,
        [c.id, c.category, c.competency, c.front, c.back, c.explanation]
      );
    }
  });
}

export async function getFlashcardsWithProgress(category?: Category | 'ALL') {
  const db = await getDB();
  const params: unknown[] = [];
  const where = category && category !== 'ALL' ? 'WHERE f.category = ?' : '';
  if (category && category !== 'ALL') params.push(category);
  return db.query<Flashcard & { status: 'new' | 'review' | 'mastered'; review_count: number }>(
    `SELECT f.*, COALESCE(fp.status, 'new') as status, COALESCE(fp.review_count, 0) as review_count
     FROM flashcards f
     LEFT JOIN flashcard_progress fp ON f.id = fp.flashcard_id
     ${where}
     ORDER BY f.id ASC`,
    params
  );
}

export async function setFlashcardStatus(
  flashcardId: string,
  status: 'new' | 'review' | 'mastered'
): Promise<void> {
  const db = await getDB();
  if (status === 'new') {
    await db.run(`DELETE FROM flashcard_progress WHERE flashcard_id = ?`, [flashcardId]);
    return;
  }
  const now = Date.now();
  const dateKey = getLocalDateKey();
  await db.run(
    `INSERT INTO flashcard_progress (flashcard_id, status, review_count, last_reviewed_at)
     VALUES (?, ?, 1, ?)
     ON CONFLICT(flashcard_id) DO UPDATE SET
       status = excluded.status,
       review_count = flashcard_progress.review_count + 1,
       last_reviewed_at = excluded.last_reviewed_at`,
    [flashcardId, status, now]
  );
  await db.run(
    `INSERT INTO daily_activity (date_key, questions_answered, study_minutes, materials_studied, flashcards_reviewed, updated_at)
     VALUES (?, 0, 1, 0, 1, ?)
     ON CONFLICT(date_key) DO UPDATE SET
       flashcards_reviewed = daily_activity.flashcards_reviewed + 1,
       updated_at = excluded.updated_at`,
    [dateKey, now]
  );
}

export async function resetLearningProgress(): Promise<void> {
  const now = Date.now();
  await runInTransaction(async (db) => {
    await db.execute(`DELETE FROM learning_progress;`);
    await db.execute(`DELETE FROM learning_sessions;`);
    await db.execute(`DELETE FROM question_flags;`);
    await db.run(`DELETE FROM question_attempts WHERE source_mode IN ('learn', 'bookmark');`);
    await db.run(
      `INSERT INTO activity_logs (event_type, detail, created_at) VALUES (?, ?, ?)`,
      ['reset_learning_progress', 'Progres belajar direset (bookmark & riwayat tryout tetap tersimpan).', now]
    );
  });
}

export async function getAllSettings(): Promise<AppSettings[]> {
  const db = await getDB();
  return db.query<AppSettings>(`SELECT * FROM app_settings`);
}
