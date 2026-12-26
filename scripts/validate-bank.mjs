import fs from 'node:fs';
import path from 'node:path';

const blueprintPath = path.resolve('public/data/blueprint-2026.json');
const manifestPath = path.resolve('public/data/manifest.json');
const publicDir = path.resolve('public');
const reportDir = path.resolve('data');

function normalizeText(str) {
  return String(str || '').toLowerCase().replace(/\s+/g, ' ').trim();
}

function main() {
  const blueprint = JSON.parse(fs.readFileSync(blueprintPath, 'utf8'));
  const manifest = JSON.parse(fs.readFileSync(manifestPath, 'utf8'));

  const validCompetencies = new Map();
  const expectedCounts = {};
  for (const cat of blueprint.categories) {
    expectedCounts[cat.code] = cat.questionCount;
    for (const c of cat.competencies) {
      validCompetencies.set(c.id, { category: cat.code, name: c.name });
    }
  }

  const errors = [];
  const seenIds = new Set();
  const seenStems = new Map();
  const coverageMatrix = {};
  let totalValidated = 0;
  let duplicateIds = 0;
  let duplicateStems = 0;
  let missingImages = 0;
  let externalUrls = 0;
  let missingExplanations = 0;
  let invalidTkpScoring = 0;
  let blueprintMismatches = 0;
  let imageQuestionsCount = 0;
  let imageOptionsCount = 0;

  if (manifest.packages.length !== 25) {
    errors.push(`Expected 25 tryouts in manifest, found ${manifest.packages.length}`);
  }

  for (const meta of manifest.packages) {
    const rel = meta.file.replace(/^\.\//, '');
    const fullPath = path.join(publicDir, rel);
    if (!fs.existsSync(fullPath)) {
      errors.push(`Missing tryout file: ${rel}`);
      continue;
    }

    const pkg = JSON.parse(fs.readFileSync(fullPath, 'utf8'));
    const counts = { TWK: 0, TIU: 0, TKP: 0 };

    if (pkg.questions.length !== blueprint.totalQuestions) {
      errors.push(`${pkg.id}: expected ${blueprint.totalQuestions} questions, got ${pkg.questions.length}`);
    }

    for (const q of pkg.questions) {
      totalValidated++;
      counts[q.category] = (counts[q.category] || 0) + 1;

      if (seenIds.has(q.id)) {
        duplicateIds++;
        errors.push(`Duplicate question ID: ${q.id}`);
      } else {
        seenIds.add(q.id);
      }

      const normStem = normalizeText(q.question?.text);
      if (normStem.length > 0) {
        if (seenStems.has(normStem)) {
          duplicateStems++;
          errors.push(`Duplicate question text between ${seenStems.get(normStem)} and ${q.id}`);
        } else {
          seenStems.set(normStem, q.id);
        }
      }

      // Blueprint whitelist check
      const comp = validCompetencies.get(q.officialCompetencyId);
      if (!comp || comp.category !== q.category) {
        blueprintMismatches++;
        errors.push(`Blueprint mismatch on ${q.id}: ${q.category} / ${q.officialCompetencyId}`);
      } else {
        coverageMatrix[q.officialCompetencyId] = (coverageMatrix[q.officialCompetencyId] || 0) + 1;
      }

      if (!q.explanation || q.explanation.trim().length < 15) {
        missingExplanations++;
        errors.push(`Missing/too short explanation on ${q.id}`);
      }

      // Options validation
      const optIds = (q.options || []).map((o) => o.id).join('');
      if (optIds !== 'ABCDE') {
        errors.push(`Invalid option IDs on ${q.id}: ${optIds}`);
      }
      if (!['A', 'B', 'C', 'D', 'E'].includes(q.correctAnswer)) {
        errors.push(`Invalid correctAnswer on ${q.id}: ${q.correctAnswer}`);
      }

      // TKP scoring 1..5 permutation check
      if (q.category === 'TKP') {
        const scores = Object.values(q.tkpScores || {}).sort((a, b) => a - b);
        if (scores.join(',') !== '1,2,3,4,5') {
          invalidTkpScoring++;
          errors.push(`Invalid TKP scoring permutation on ${q.id}: ${scores.join(',')}`);
        }
        if (q.tkpScores?.[q.correctAnswer] !== 5) {
          invalidTkpScoring++;
          errors.push(`TKP correctAnswer ${q.correctAnswer} does not have score 5 on ${q.id}`);
        }
      }

      // Image checks (no external URLs, every local file exists)
      const qImgs = q.question?.images || [];
      if (qImgs.length > 0) imageQuestionsCount++;
      for (const img of qImgs) {
        if (/^https?:\/\//i.test(img.src)) {
          externalUrls++;
          errors.push(`External image URL forbidden on ${q.id}: ${img.src}`);
        } else {
          const imgPath = path.join(publicDir, img.src.replace(/^\.\//, ''));
          if (!fs.existsSync(imgPath)) {
            missingImages++;
            errors.push(`Missing question image on ${q.id}: ${img.src}`);
          }
        }
      }
      let hasOptImg = false;
      for (const opt of q.options || []) {
        for (const img of opt.images || []) {
          hasOptImg = true;
          if (/^https?:\/\//i.test(img.src)) {
            externalUrls++;
            errors.push(`External option image URL forbidden on ${q.id}-${opt.id}: ${img.src}`);
          } else {
            const imgPath = path.join(publicDir, img.src.replace(/^\.\//, ''));
            if (!fs.existsSync(imgPath)) {
              missingImages++;
              errors.push(`Missing option image on ${q.id}-${opt.id}: ${img.src}`);
            }
          }
        }
      }
      if (hasOptImg) imageOptionsCount++;
    }

    for (const [code, expCount] of Object.entries(expectedCounts)) {
      if (counts[code] !== expCount) {
        errors.push(`${pkg.id}: category ${code} expected ${expCount}, got ${counts[code]}`);
      }
    }
  }

  // Ensure every official competency is covered
  for (const [compId] of validCompetencies) {
    if (!coverageMatrix[compId]) {
      blueprintMismatches++;
      errors.push(`Uncovered official competency: ${compId}`);
    }
  }

  const report = {
    validatedAt: new Date().toISOString(),
    regulationVersion: blueprint.regulationVersion,
    bankVersion: manifest.bankVersion,
    status: errors.length === 0 ? 'PASSED' : 'FAILED',
    summary: {
      totalTryouts: manifest.packages.length,
      totalValidated,
      errorCount: errors.length,
      duplicateIds,
      duplicateStems,
      missingImages,
      externalUrls,
      missingExplanations,
      invalidTkpScoring,
      blueprintMismatches,
      imageQuestionsCount,
      imageOptionsCount
    },
    coverageMatrix,
    errors: errors.slice(0, 50)
  };

  fs.mkdirSync(reportDir, { recursive: true });
  fs.writeFileSync(path.join(reportDir, 'validation-report.json'), JSON.stringify(report, null, 2), 'utf8');

  console.log(`Validation ${report.status}: ${totalValidated} questions across ${manifest.packages.length} tryouts | Errors: ${errors.length} | Image Qs: ${imageQuestionsCount} | Image Opt Qs: ${imageOptionsCount}`);
  if (errors.length > 0) {
    console.error(errors.slice(0, 15).join('\n'));
    process.exit(1);
  }
}

main();
