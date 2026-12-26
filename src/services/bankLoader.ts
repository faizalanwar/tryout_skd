import {
  BankManifest,
  Category,
  Difficulty,
  Flashcard,
  Question,
  QuestionBankPackage,
} from '../types';

let manifestCache: BankManifest | null = null;
let flashcardsCache: Flashcard[] | null = null;
const packageCache = new Map<string, QuestionBankPackage>();
const questionIndexCache = new Map<string, Question>();
let allQuestionsCache: Question[] | null = null;

export async function loadManifest(): Promise<BankManifest> {
  if (manifestCache) return manifestCache;
  const res = await fetch('./bank/manifest.json');
  if (!res.ok) throw new Error('Gagal memuat manifest bank soal lokal.');
  manifestCache = (await res.json()) as BankManifest;
  return manifestCache;
}

export async function loadPackage(packageId: string): Promise<QuestionBankPackage> {
  const cached = packageCache.get(packageId);
  if (cached) return cached;
  const manifest = await loadManifest();
  const meta = manifest.packages.find((p) => p.id === packageId);
  if (!meta) throw new Error(`Paket ${packageId} tidak ditemukan di manifest.`);
  const res = await fetch(`./${meta.file}`);
  if (!res.ok) throw new Error(`Gagal memuat paket soal lokal ${packageId}.`);
  const pkg = (await res.json()) as QuestionBankPackage;
  packageCache.set(packageId, pkg);
  for (const q of pkg.questions) {
    questionIndexCache.set(q.id, q);
  }
  return pkg;
}

export async function loadAllQuestions(): Promise<Question[]> {
  if (allQuestionsCache) return allQuestionsCache;
  const manifest = await loadManifest();
  // Load in modest batches to avoid memory spikes on low-RAM Android devices
  const batchSize = 5;
  for (let i = 0; i < manifest.packages.length; i += batchSize) {
    const slice = manifest.packages.slice(i, i + batchSize);
    await Promise.all(slice.map((p) => loadPackage(p.id)));
  }
  // Rebuild in deterministic manifest package order
  const ordered: Question[] = [];
  for (const meta of manifest.packages) {
    const pkg = packageCache.get(meta.id);
    if (pkg) {
      for (const q of pkg.questions) {
        ordered.push(q);
      }
    }
  }
  allQuestionsCache = ordered;
  return allQuestionsCache;
}

export async function getQuestionsByIds(ids: string[]): Promise<Question[]> {
  const missing = ids.filter((id) => !questionIndexCache.has(id));
  if (missing.length > 0) {
    await loadAllQuestions();
  }
  const out: Question[] = [];
  for (const id of ids) {
    const q = questionIndexCache.get(id);
    if (q) out.push(q);
  }
  return out;
}

export async function getQuestionById(id: string): Promise<Question | null> {
  if (questionIndexCache.has(id)) return questionIndexCache.get(id) ?? null;
  await loadAllQuestions();
  return questionIndexCache.get(id) ?? null;
}

export async function filterQuestions(opts: {
  category?: Category | 'ALL';
  competency?: string;
  subcompetency?: string;
  difficulty?: Difficulty | 'ALL';
  search?: string;
  packageId?: string;
  limit?: number;
}): Promise<Question[]> {
  const list = opts.packageId && opts.packageId !== 'ALL'
    ? (await loadPackage(opts.packageId)).questions
    : await loadAllQuestions();

  const s = opts.search?.trim().toLowerCase() ?? '';
  const filtered = list.filter((q) => {
    if (opts.category && opts.category !== 'ALL' && q.category !== opts.category) return false;
    if (opts.competency && opts.competency !== 'ALL' && q.competency !== opts.competency) return false;
    if (opts.subcompetency && opts.subcompetency !== 'ALL' && q.subcompetency !== opts.subcompetency) return false;
    if (opts.difficulty && opts.difficulty !== 'ALL' && q.difficulty !== opts.difficulty) return false;
    if (s) {
      const hay = [
        q.id,
        q.competency,
        q.subcompetency,
        q.indicator,
        ...q.question.content.map((b) => (b.type === 'text' ? b.value : '')),
      ]
        .join(' ')
        .toLowerCase();
      if (!hay.includes(s)) return false;
    }
    return true;
  });

  return opts.limit ? filtered.slice(0, opts.limit) : filtered;
}

export async function loadFlashcardsFile(): Promise<Flashcard[]> {
  if (flashcardsCache) return flashcardsCache;
  const res = await fetch('./bank/flashcards.json');
  if (!res.ok) return [];
  flashcardsCache = (await res.json()) as Flashcard[];
  return flashcardsCache;
}
