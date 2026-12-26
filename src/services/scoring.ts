import { ACTIVE_REGULATION, getPassingTrack } from '../config/regulation';
import {
  Category,
  CompetencyBreakdown,
  ExamAnswer,
  ExamResult,
  ImmutableResultItem,
  Question,
  QuestionAttempt,
} from '../types';

function isValidOption(v: string | null): v is 'A' | 'B' | 'C' | 'D' | 'E' {
  return v === 'A' || v === 'B' || v === 'C' || v === 'D' || v === 'E';
}

export interface ScoreComputation {
  result: ExamResult;
  attempts: Omit<QuestionAttempt, 'id'>[];
  breakdowns: CompetencyBreakdown[];
}

export function calculateExamResult(params: {
  sessionId: string;
  mode: 'tryout' | 'custom_practice' | 'remedial';
  packageId: string;
  title: string;
  trackId: string;
  questions: Question[];
  answersMap: Map<string, ExamAnswer>;
  startedAt: number;
  endedAt: number;
}): ScoreComputation {
  const { sessionId, mode, packageId, title, trackId, questions, answersMap, startedAt, endedAt } = params;
  const track = getPassingTrack(trackId);
  const reg = ACTIVE_REGULATION;

  let twkScore = 0;
  let tiuScore = 0;
  let tkpScore = 0;
  let correctCount = 0;
  let wrongCount = 0;
  let unansweredCount = 0;

  const compMap = new Map<string, CompetencyBreakdown>();
  const items: ImmutableResultItem[] = [];
  const attempts: Omit<QuestionAttempt, 'id'>[] = [];

  questions.forEach((q, idx) => {
    const ans = answersMap.get(q.id);
    const sel = ans?.selected_option ?? null;
    const tSpent = ans?.time_spent_seconds ?? 0;

    let awarded = 0;
    let isCorrect = false;
    const maxScore = 5;

    if (!sel) {
      unansweredCount++;
      awarded = 0;
    } else if (q.category === 'TKP') {
      awarded = isValidOption(sel) ? (q.option_scores?.[sel] ?? 0) : 0;
      tkpScore += awarded;
      isCorrect = awarded === 5;
      if (isCorrect) correctCount++;
      else wrongCount++;
    } else {
      isCorrect = sel === q.correct_answer;
      awarded = isCorrect ? (reg.categories[q.category].correctScore ?? 5) : 0;
      if (q.category === 'TWK') twkScore += awarded;
      if (q.category === 'TIU') tiuScore += awarded;
      if (isCorrect) correctCount++;
      else wrongCount++;
    }

    const key = `${q.category}::${q.competency}`;
    const bd = compMap.get(key) ?? {
      category: q.category as Category,
      competency: q.competency,
      total: 0,
      answered: 0,
      correct: 0,
      wrong: 0,
      unanswered: 0,
      score: 0,
      maxScore: 0,
      accuracy: 0,
    };
    bd.total++;
    bd.maxScore += maxScore;
    bd.score += awarded;
    if (!sel) bd.unanswered++;
    else {
      bd.answered++;
      if (isCorrect) bd.correct++;
      else bd.wrong++;
    }
    compMap.set(key, bd);

    items.push({
      question_id: q.id,
      number: idx + 1,
      category: q.category,
      competency: q.competency,
      subcompetency: q.subcompetency,
      selected_option: sel,
      correct_answer: q.correct_answer,
      is_correct: isCorrect,
      score_awarded: awarded,
      max_score: maxScore,
      time_spent_seconds: tSpent,
      package_id: q.package_id,
    });

    if (sel) {
      attempts.push({
        question_id: q.id,
        source_mode: mode === 'remedial' ? 'remedial' : mode === 'custom_practice' ? 'practice' : 'tryout',
        session_id: sessionId,
        category: q.category,
        competency: q.competency,
        subcompetency: q.subcompetency,
        selected_option: sel,
        correct_answer: q.correct_answer,
        is_correct: isCorrect ? 1 : 0,
        score_awarded: awarded,
        max_score: maxScore,
        time_spent_seconds: tSpent,
        attempted_at: endedAt,
      });
    }
  });

  const breakdowns = Array.from(compMap.values()).map((b) => ({
    ...b,
    accuracy: b.category === 'TKP'
      ? (b.maxScore > 0 ? Math.round((b.score / b.maxScore) * 100) : 0)
      : (b.total > 0 ? Math.round((b.correct / b.total) * 100) : 0),
  }));

  const totalScore = twkScore + tiuScore + tkpScore;
  const accuracyPct = questions.length > 0 ? Math.round((correctCount / questions.length) * 1000) / 10 : 0;
  const durationUsed = Math.max(1, Math.round((endedAt - startedAt) / 1000));

  const passedTwk = track.twkMin === null ? true : twkScore >= track.twkMin;
  const passedTiu = track.tiuMin === null ? true : tiuScore >= track.tiuMin;
  const passedTkp = track.tkpMin === null ? true : tkpScore >= track.tkpMin;
  const passedTotal = track.totalMin === null ? true : totalScore >= track.totalMin;
  const passedOverall = mode === 'tryout' ? passedTwk && passedTiu && passedTkp && passedTotal : true;

  const result: ExamResult = {
    id: `RES-${sessionId}`,
    session_id: sessionId,
    mode,
    package_id: packageId,
    title,
    regulation_version: reg.version,
    track_id: track.id,
    twk_score: twkScore,
    tiu_score: tiuScore,
    tkp_score: tkpScore,
    total_score: totalScore,
    correct_count: correctCount,
    wrong_count: wrongCount,
    unanswered_count: unansweredCount,
    accuracy_pct: accuracyPct,
    duration_used_seconds: durationUsed,
    passed_overall: passedOverall ? 1 : 0,
    passed_twk: passedTwk ? 1 : 0,
    passed_tiu: passedTiu ? 1 : 0,
    passed_tkp: passedTkp ? 1 : 0,
    passed_total: passedTotal ? 1 : 0,
    breakdown_json: JSON.stringify(breakdowns),
    items_snapshot_json: JSON.stringify(items),
    completed_at: endedAt,
  };

  return { result, attempts, breakdowns };
}
