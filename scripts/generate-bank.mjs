import fs from 'node:fs';
import path from 'node:path';
import { generateTwkForTryout } from './bank-modules/twk.mjs';
import { generateVerbalForTryout } from './bank-modules/verbal.mjs';
import { generateNumerikForTryout } from './bank-modules/numerik.mjs';
import { generateFiguralForTryout } from './bank-modules/figural.mjs';
import { generateTkpForTryout } from './bank-modules/tkp.mjs';
import { generateFlashcards } from './bank-modules/flashcards.mjs';

const OUT_DATA_DIR = path.resolve('public/data');
const OUT_TRYOUTS_DIR = path.join(OUT_DATA_DIR, 'tryouts');
const OUT_FIGURAL_DIR = path.resolve('public/assets/figural');
const BANK_VERSION = '2026.1.0';
const REG_VERSION = 'kepmenpanrb-674-2026';

function difficultyLabelFor(tryoutNum) {
  if (tryoutNum <= 5) return 'Fondasi';
  if (tryoutNum <= 15) return 'Standar';
  return 'Pemantapan';
}

function makeDiffFn(tryoutNum) {
  return (slotIdx, total) => {
    const ratio = slotIdx / Math.max(1, total);
    if (tryoutNum <= 5) {
      if (ratio < 0.5) return 'mudah';
      if (ratio < 0.85) return 'sedang';
      return 'sulit';
    }
    if (tryoutNum <= 15) {
      if (ratio < 0.25) return 'mudah';
      if (ratio < 0.75) return 'sedang';
      return 'sulit';
    }
    if (ratio < 0.15) return 'mudah';
    if (ratio < 0.55) return 'sedang';
    return 'sulit';
  };
}

function main() {
  fs.mkdirSync(OUT_TRYOUTS_DIR, { recursive: true });
  fs.mkdirSync(OUT_FIGURAL_DIR, { recursive: true });

  // Clean old figural svgs so regenerated assets stay tidy
  for (const f of fs.readdirSync(OUT_FIGURAL_DIR)) {
    if (f.endsWith('.svg')) fs.unlinkSync(path.join(OUT_FIGURAL_DIR, f));
  }

  const packagesMeta = [];
  let totalQuestions = 0;
  const categoryTotals = { TWK: 0, TIU: 0, TKP: 0 };

  for (let t = 1; t <= 25; t++) {
    const id = `tryout-${String(t).padStart(2, '0')}`;
    const getDiff = makeDiffFn(t);

    const twk = generateTwkForTryout(t, getDiff, 1); // 1..30 (30)
    const verbal = generateVerbalForTryout(t, getDiff, 31); // 31..40 (10)
    const numerik = generateNumerikForTryout(t, getDiff, 41); // 41..55 (15)
    const figural = generateFiguralForTryout(t, OUT_FIGURAL_DIR, getDiff, 56); // 56..65 (10)
    const tkp = generateTkpForTryout(t, getDiff, 66); // 66..110 (45)

    const questions = [...twk, ...verbal, ...numerik, ...figural, ...tkp];
    const diffLabel = difficultyLabelFor(t);

    const pkg = {
      id,
      number: t,
      title: `Tryout ${t}`,
      description: `Paket simulasi SKD CPNS 2026 tingkat ${diffLabel} selaras KepmenPANRB 674/2026 (30 TWK · 35 TIU · 45 TKP).`,
      regulationVersion: REG_VERSION,
      bankVersion: BANK_VERSION,
      durationMinutes: 100,
      questionCount: questions.length,
      categoryCounts: { TWK: twk.length, TIU: verbal.length + numerik.length + figural.length, TKP: tkp.length },
      difficultyLabel: diffLabel,
      validatedAt: new Date().toISOString(),
      status: 'ready',
      questions
    };

    const file = `./data/tryouts/${id}.json`;
    fs.writeFileSync(path.join(OUT_TRYOUTS_DIR, `${id}.json`), JSON.stringify(pkg), 'utf8');

    packagesMeta.push({
      id,
      number: t,
      title: pkg.title,
      description: pkg.description,
      file,
      regulationVersion: REG_VERSION,
      bankVersion: BANK_VERSION,
      durationMinutes: 100,
      questionCount: questions.length,
      categoryCounts: pkg.categoryCounts,
      difficultyLabel: diffLabel,
      status: 'ready'
    });

    totalQuestions += questions.length;
    categoryTotals.TWK += pkg.categoryCounts.TWK;
    categoryTotals.TIU += pkg.categoryCounts.TIU;
    categoryTotals.TKP += pkg.categoryCounts.TKP;
  }

  const manifest = {
    bankVersion: BANK_VERSION,
    regulationVersion: REG_VERSION,
    generatedAt: new Date().toISOString(),
    totalTryouts: packagesMeta.length,
    totalQuestions,
    categoryTotals,
    packages: packagesMeta
  };

  fs.writeFileSync(path.join(OUT_DATA_DIR, 'manifest.json'), JSON.stringify(manifest, null, 2), 'utf8');

  const flashcards = generateFlashcards();
  fs.writeFileSync(path.join(OUT_DATA_DIR, 'flashcards.json'), JSON.stringify(flashcards, null, 2), 'utf8');

  const svgCount = fs.readdirSync(OUT_FIGURAL_DIR).filter((f) => f.endsWith('.svg')).length;
  console.log(`Generated ${packagesMeta.length} tryouts, ${totalQuestions} questions (TWK:${categoryTotals.TWK}, TIU:${categoryTotals.TIU}, TKP:${categoryTotals.TKP}), ${svgCount} figural SVGs, ${flashcards.length} flashcards.`);
}

main();
