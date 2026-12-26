export type Category = 'TWK' | 'TIU' | 'TKP';
export type Difficulty = 'easy' | 'medium' | 'hard';
export type QuestionStatus = 'DRAFT' | 'VALIDATED' | 'READY';

export type ContentBlock =
  | { type: 'text'; value: string }
  | { type: 'formula'; value: string }
  | { type: 'image'; src: string; alt: string; caption?: string }
  | { type: 'table'; headers: string[]; rows: string[][]; caption?: string }
  | { type: 'callout'; title?: string; value: string; tone?: 'info' | 'tip' | 'warning' };

export interface QuestionOption {
  id: 'A' | 'B' | 'C' | 'D' | 'E';
  content: ContentBlock[];
  score?: number; // For TKP (1..5)
}

export interface Question {
  id: string;
  package_id: string;
  number_in_package: number;
  category: Category;
  competency: string;
  subcompetency: string;
  indicator: string;
  type: 'multiple_choice' | 'tkp_scale';
  difficulty: Difficulty;
  question: {
    type: 'text' | 'image' | 'mixed';
    content: ContentBlock[];
  };
  options: QuestionOption[];
  correct_answer: 'A' | 'B' | 'C' | 'D' | 'E';
  option_scores?: Record<'A' | 'B' | 'C' | 'D' | 'E', number>; // TKP only
  explanation: {
    content: ContentBlock[];
    key_concept?: string;
    tip?: string;
  };
  source_basis: 'derived_practice';
  reference_note: string;
  status: QuestionStatus;
}

export interface PackageManifestItem {
  id: string;
  title: string;
  description: string;
  order: number;
  totalQuestions: number;
  twkCount: number;
  tiuCount: number;
  tkpCount: number;
  durationMinutes: number;
  file: string;
  difficultyProfile: string;
}

export interface BankManifest {
  bankVersion: string;
  regulationVersion: string;
  regulationName: string;
  generatedAt: string;
  totalPackages: number;
  totalQuestions: number;
  countsByCategory: Record<Category, number>;
  countsByCompetency: Record<string, number>;
  statusCounts: Record<QuestionStatus, number>;
  packages: PackageManifestItem[];
}

export interface QuestionBankPackage {
  id: string;
  title: string;
  bankVersion: string;
  questions: Question[];
}

export interface Flashcard {
  id: string;
  category: Category;
  competency: string;
  front: string;
  back: string;
  explanation: string;
}

export interface ExamSession {
  id: string;
  mode: 'tryout' | 'custom_practice' | 'remedial';
  package_id: string;
  title: string;
  track_id: string;
  question_ids_json: string;
  total_questions: number;
  duration_seconds: number;
  started_at: number; // epoch ms
  deadline_at: number; // epoch ms
  submitted_at: number | null;
  status: 'in_progress' | 'submitted' | 'expired';
  current_index: number;
  created_at: number;
  updated_at: number;
}

export interface ExamAnswer {
  id: number;
  session_id: string;
  question_id: string;
  selected_option: string | null;
  is_doubtful: number; // 0 | 1
  time_spent_seconds: number;
  answered_at: number;
}

export interface CompetencyBreakdown {
  category: Category;
  competency: string;
  subcompetency?: string;
  total: number;
  answered: number;
  correct: number;
  wrong: number;
  unanswered: number;
  score: number;
  maxScore: number;
  accuracy: number;
}

export interface ImmutableResultItem {
  question_id: string;
  number: number;
  category: Category;
  competency: string;
  subcompetency: string;
  selected_option: string | null;
  correct_answer: string;
  is_correct: boolean;
  score_awarded: number;
  max_score: number;
  time_spent_seconds: number;
  package_id: string;
}

export interface ExamResult {
  id: string;
  session_id: string;
  mode: string;
  package_id: string;
  title: string;
  regulation_version: string;
  track_id: string;
  twk_score: number;
  tiu_score: number;
  tkp_score: number;
  total_score: number;
  correct_count: number;
  wrong_count: number;
  unanswered_count: number;
  accuracy_pct: number;
  duration_used_seconds: number;
  passed_overall: number; // 0 | 1
  passed_twk: number;
  passed_tiu: number;
  passed_tkp: number;
  passed_total: number;
  breakdown_json: string;
  items_snapshot_json: string; // Immutable snapshot
  completed_at: number;
}

export interface LearningSession {
  id: string;
  filter_type: string;
  filter_value: string;
  title: string;
  current_index: number;
  total_questions: number;
  completed_questions: number;
  created_at: number;
  updated_at: number;
}

export interface QuestionAttempt {
  id: number;
  question_id: string;
  source_mode: 'tryout' | 'learn' | 'practice' | 'remedial' | 'bookmark';
  session_id: string | null;
  category: Category;
  competency: string;
  subcompetency: string;
  selected_option: string;
  correct_answer: string;
  is_correct: number; // For TKP: 1 if score === 5 else 0
  score_awarded: number;
  max_score: number;
  time_spent_seconds: number;
  attempted_at: number;
}

export interface LearningProgress {
  question_id: string;
  category: Category;
  competency: string;
  subcompetency: string;
  attempts_count: number;
  correct_count: number;
  wrong_count: number;
  last_selected_option: string | null;
  last_is_correct: number;
  mastery_status: 'new' | 'learning' | 'needs_review' | 'mastered';
  last_attempted_at: number;
}

export interface Bookmark {
  question_id: string;
  package_id: string;
  category: Category;
  competency: string;
  subcompetency: string;
  preview_text: string;
  note: string | null;
  created_at: number;
}

export interface QuestionFlag {
  question_id: string;
  flag_type: 'doubtful' | 'wrong_once' | 'frequent_wrong';
  updated_at: number;
}

export interface DailyGoal {
  id: number;
  target_questions: number;
  target_minutes: number;
  target_materials: number;
  target_flashcards: number;
  updated_at: number;
}

export interface DailyActivity {
  date_key: string; // YYYY-MM-DD local device time
  questions_answered: number;
  study_minutes: number;
  materials_studied: number;
  flashcards_reviewed: number;
  updated_at: number;
}

export interface FlashcardProgress {
  flashcard_id: string;
  status: 'new' | 'review' | 'mastered';
  review_count: number;
  last_reviewed_at: number;
}

export interface AppSettings {
  key: string;
  value: string;
  updated_at: number;
}

export interface BackupPayload {
  schemaVersion: number;
  appVersion: string;
  dbVersion: number;
  bankVersion: string;
  exportedAt: string;
  checksum: string;
  data: {
    app_settings: AppSettings[];
    exam_sessions: ExamSession[];
    exam_answers: ExamAnswer[];
    exam_results: ExamResult[];
    learning_sessions: LearningSession[];
    question_attempts: QuestionAttempt[];
    learning_progress: LearningProgress[];
    bookmarks: Bookmark[];
    question_flags: QuestionFlag[];
    daily_goals: DailyGoal[];
    daily_activity: DailyActivity[];
    flashcard_progress: FlashcardProgress[];
  };
}
