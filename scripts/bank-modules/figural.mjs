import fs from 'node:fs';
import path from 'node:path';

/**
 * Deterministic SVG generator for TIU Figural questions (KepmenPANRB 674/2026):
 * - Serial Gambar (4 per tryout = 100 total)
 * - Analogi Gambar (3 per tryout = 75 total)
 * - Penalaran Matriks (3 per tryout = 75 total)
 *
 * Every stimulus AND all 5 answer options (A-E) are generated as crisp local SVGs
 * under public/assets/figural/, mathematically derived from the exact transform rule.
 */

const TEAL = '#124E4E';
const INK = '#1F2421';
const MUTED = '#6E7773';
const AMBER = '#B4690E';
const BORDER = '#D8D2C5';
const BG = '#FAF9F5';

function svgWrap(body, w = 120, h = 120) {
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} ${h}" width="${w}" height="${h}" role="img">${body}</svg>`;
}

function renderShapePrimitive({ shape = 'circle', fill = 'none', stroke = INK, cx = 60, cy = 60, r = 24, angle = 0, dots = 0, marker = null, double = false }) {
  const fillVal = fill === 'solid' ? TEAL : fill === 'amber' ? AMBER : fill === 'hatch' ? 'url(#hatch)' : fill === 'ink' ? INK : 'none';
  const strokeVal = stroke;
  let inner = '';
  const sw = 3;

  if (shape === 'circle') {
    inner += `<circle cx="${cx}" cy="${cy}" r="${r}" fill="${fillVal}" stroke="${strokeVal}" stroke-width="${sw}"/>`;
    if (double) inner += `<circle cx="${cx}" cy="${cy}" r="${Math.round(r * 0.58)}" fill="none" stroke="${strokeVal}" stroke-width="2.2"/>`;
  } else if (shape === 'square') {
    const s = r * 1.75;
    inner += `<rect x="${cx - s / 2}" y="${cy - s / 2}" width="${s}" height="${s}" fill="${fillVal}" stroke="${strokeVal}" stroke-width="${sw}"/>`;
    if (double) {
      const s2 = s * 0.58;
      inner += `<rect x="${cx - s2 / 2}" y="${cy - s2 / 2}" width="${s2}" height="${s2}" fill="none" stroke="${strokeVal}" stroke-width="2.2"/>`;
    }
  } else if (shape === 'diamond') {
    const pts = `${cx},${cy - r} ${cx + r},${cy} ${cx},${cy + r} ${cx - r},${cy}`;
    inner += `<polygon points="${pts}" fill="${fillVal}" stroke="${strokeVal}" stroke-width="${sw}" stroke-linejoin="round"/>`;
    if (double) {
      const r2 = r * 0.55;
      inner += `<polygon points="${cx},${cy - r2} ${cx + r2},${cy} ${cx},${cy + r2} ${cx - r2},${cy}" fill="none" stroke="${strokeVal}" stroke-width="2.2"/>`;
    }
  } else if (shape === 'triangle') {
    const h = r * 1.1;
    const pts = `${cx},${cy - h} ${cx + r * 1.05},${cy + r * 0.78} ${cx - r * 1.05},${cy + r * 0.78}`;
    inner += `<polygon points="${pts}" fill="${fillVal}" stroke="${strokeVal}" stroke-width="${sw}" stroke-linejoin="round"/>`;
  } else if (shape === 'pentagon' || shape === 'hexagon' || shape === 'heptagon' || shape === 'octagon') {
    const sides = shape === 'pentagon' ? 5 : shape === 'hexagon' ? 6 : shape === 'heptagon' ? 7 : 8;
    const pts = Array.from({ length: sides }, (_, i) => {
      const a = -Math.PI / 2 + (i * 2 * Math.PI) / sides;
      return `${(cx + r * Math.cos(a)).toFixed(1)},${(cy + r * Math.sin(a)).toFixed(1)}`;
    }).join(' ');
    inner += `<polygon points="${pts}" fill="${fillVal}" stroke="${strokeVal}" stroke-width="${sw}" stroke-linejoin="round"/>`;
  } else if (shape === 'arrow') {
    inner += `<line x1="${cx}" y1="${cy + r}" x2="${cx}" y2="${cy - r * 0.8}" stroke="${strokeVal}" stroke-width="4" stroke-linecap="round"/>`;
    inner += `<polygon points="${cx},${cy - r - 2} ${cx - 10},${cy - r * 0.35} ${cx + 10},${cy - r * 0.35}" fill="${fill === 'solid' ? TEAL : strokeVal}"/>`;
    if (marker === 'dot') {
      inner += `<circle cx="${cx}" cy="${cy + r * 0.65}" r="5" fill="${AMBER}"/>`;
    }
  } else if (shape === 'lshape') {
    inner += `<path d="M ${cx - 6} ${cy - r} L ${cx - 6} ${cy + r * 0.55} L ${cx + r * 0.8} ${cy + r * 0.55}" fill="none" stroke="${strokeVal}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>`;
    inner += `<circle cx="${cx - 6}" cy="${cy - r}" r="5" fill="${fill === 'solid' ? TEAL : AMBER}"/>`;
  } else if (shape === 'cross') {
    inner += `<line x1="${cx - r}" y1="${cy}" x2="${cx + r}" y2="${cy}" stroke="${strokeVal}" stroke-width="4" stroke-linecap="round"/>`;
    inner += `<line x1="${cx}" y1="${cy - r}" x2="${cx}" y2="${cy + r}" stroke="${strokeVal}" stroke-width="4" stroke-linecap="round"/>`;
  } else if (shape === 'bars') {
    const count = Math.max(1, Math.min(6, dots || 1));
    const totalW = (count - 1) * 11;
    for (let i = 0; i < count; i++) {
      const x = cx - totalW / 2 + i * 11;
      inner += `<line x1="${x}" y1="${cy - r * 0.8}" x2="${x}" y2="${cy + r * 0.8}" stroke="${fill === 'solid' ? TEAL : strokeVal}" stroke-width="4" stroke-linecap="round"/>`;
    }
  } else if (shape === 'plusdot') {
    // Rotating clock-hand with corner dot
    inner += `<circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="${BORDER}" stroke-width="2" stroke-dasharray="4 3"/>`;
    inner += `<line x1="${cx}" y1="${cy}" x2="${cx}" y2="${cy - r * 0.88}" stroke="${INK}" stroke-width="3.5" stroke-linecap="round"/>`;
    inner += `<circle cx="${cx}" cy="${cy - r * 0.88}" r="5.5" fill="${TEAL}"/>`;
    inner += `<circle cx="${cx}" cy="${cy}" r="3.5" fill="${INK}"/>`;
  }

  if (dots > 0 && shape !== 'bars') {
    const dotPositions = getDotPositions(cx, cy, dots, r * 0.48);
    for (const [dx, dy] of dotPositions) {
      inner += `<circle cx="${dx.toFixed(1)}" cy="${dy.toFixed(1)}" r="4.2" fill="${fill === 'solid' ? '#FFFFFF' : TEAL}"/>`;
    }
  }

  if (marker === 'corner') {
    inner += `<circle cx="${cx + r * 0.55}" cy="${cy - r * 0.55}" r="4.5" fill="${AMBER}"/>`;
  }

  const transform = angle ? ` transform="rotate(${angle} ${cx} ${cy})"` : '';
  return `<g${transform}>${inner}</g>`;
}

function getDotPositions(cx, cy, n, spread) {
  if (n === 1) return [[cx, cy]];
  if (n === 2) return [[cx - spread * 0.65, cy], [cx + spread * 0.65, cy]];
  if (n === 3) return [[cx, cy - spread * 0.65], [cx - spread * 0.65, cy + spread * 0.55], [cx + spread * 0.65, cy + spread * 0.55]];
  if (n === 4) return [[cx - spread * 0.6, cy - spread * 0.6], [cx + spread * 0.6, cy - spread * 0.6], [cx - spread * 0.6, cy + spread * 0.6], [cx + spread * 0.6, cy + spread * 0.6]];
  if (n === 5) return [[cx - spread * 0.65, cy - spread * 0.65], [cx + spread * 0.65, cy - spread * 0.65], [cx, cy], [cx - spread * 0.65, cy + spread * 0.65], [cx + spread * 0.65, cy + spread * 0.65]];
  return [[cx - spread * 0.65, cy - spread * 0.6], [cx + spread * 0.65, cy - spread * 0.6], [cx - spread * 0.65, cy], [cx + spread * 0.65, cy], [cx - spread * 0.65, cy + spread * 0.6], [cx + spread * 0.65, cy + spread * 0.6]];
}

const HATCH_DEF = `<defs><pattern id="hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="8" stroke="${TEAL}" stroke-width="2.5"/></pattern></defs>`;

function renderCellSvg(spec, w = 104, h = 104) {
  const cx = w / 2;
  const cy = h / 2;
  let body = HATCH_DEF + `<rect x="2" y="2" width="${w - 4}" height="${h - 4}" rx="8" fill="#FFFFFF" stroke="${BORDER}" stroke-width="1.5"/>`;
  if (spec.gridDots) {
    // 2x2 or 3x3 small cells filled by bitmask
    const size = spec.gridSize || 3;
    const cell = 18;
    const total = size * cell + (size - 1) * 3;
    const x0 = cx - total / 2;
    const y0 = cy - total / 2;
    for (let i = 0; i < size * size; i++) {
      const r = Math.floor(i / size);
      const c = i % size;
      const x = x0 + c * (cell + 3);
      const y = y0 + r * (cell + 3);
      const on = spec.gridDots.includes(i);
      body += `<rect x="${x}" y="${y}" width="${cell}" height="${cell}" rx="3" fill="${on ? TEAL : '#EFECE4'}" stroke="${on ? TEAL : BORDER}" stroke-width="1"/>`;
    }
  } else if (spec.multi) {
    // Composite outer + inner shape
    body += renderShapePrimitive({ ...spec.outer, cx, cy });
    body += renderShapePrimitive({ ...spec.inner, cx, cy });
  } else {
    body += renderShapePrimitive({ ...spec, cx, cy });
  }
  return svgWrap(body, w, h);
}

function saveSvg(outDir, filename, content) {
  fs.mkdirSync(outDir, { recursive: true });
  fs.writeFileSync(path.join(outDir, filename), content, 'utf8');
  return `./assets/figural/${filename}`;
}

function cellToKey(spec) {
  return JSON.stringify(spec);
}

function makeSerialQuestion(tryoutNum, slotIdx, difficulty, outDir, qId) {
  const variant = (tryoutNum * 7 + slotIdx * 13) % 4;
  const shapes = ['triangle', 'square', 'pentagon', 'hexagon', 'heptagon', 'octagon'];
  const fills = ['none', 'hatch', 'solid'];

  let frames = [];
  let correctSpec;
  let distractors = [];
  let stem = '';
  let explanation = '';

  if (variant === 0) {
    // Rotating arrow / clock-hand + alternating fill
    const startAngle = ((tryoutNum * 45 + slotIdx * 90) % 360);
    const step = [45, 90, 135, 60][(tryoutNum + slotIdx) % 4];
    const useClock = (tryoutNum + slotIdx) % 2 === 0;
    const baseShape = useClock ? 'plusdot' : 'arrow';
    frames = [0, 1, 2, 3].map((i) => ({
      shape: baseShape,
      angle: (startAngle + i * step) % 360,
      fill: fills[(i + tryoutNum) % 2 === 0 ? 0 : 2],
      r: 30
    }));
    correctSpec = {
      shape: baseShape,
      angle: (startAngle + 4 * step) % 360,
      fill: fills[(4 + tryoutNum) % 2 === 0 ? 0 : 2],
      r: 30
    };
    const wrongAngles = [step * 3, step * 5, step * 4 + 45, step * 4 + 90, step * 4 + 180];
    for (const wa of wrongAngles) {
      const cand = {
        shape: baseShape,
        angle: (startAngle + wa) % 360,
        fill: wa === step * 4 + 180 ? (correctSpec.fill === 'solid' ? 'none' : 'solid') : correctSpec.fill,
        r: 30
      };
      if (cellToKey(cand) !== cellToKey(correctSpec) && !distractors.some((d) => cellToKey(d) === cellToKey(cand))) {
        distractors.push(cand);
      }
      if (distractors.length === 4) break;
    }
    stem = `Perhatikan urutan empat gambar berikut dari kiri ke kanan. Tentukan gambar kelima yang paling tepat untuk melanjutkan pola seri tersebut.`;
    explanation = `Pola rotasi berjalan searah jarum jam sebesar ${step}° pada setiap langkah dari sudut awal ${startAngle}°, sehingga posisi kelima berada pada sudut ${correctSpec.angle}°.`;
  } else if (variant === 1) {
    // Polygon sides progression + rotating dot count
    const startIdx = (tryoutNum + slotIdx) % 2; // 0: triangle..heptagon, 1: square..octagon
    const dotStep = 1;
    const dotStart = (tryoutNum % 2) + 1;
    frames = [0, 1, 2, 3].map((i) => ({
      shape: shapes[startIdx + i],
      fill: i % 2 === 0 ? 'none' : 'hatch',
      dots: dotStart + i * dotStep,
      r: 31
    }));
    correctSpec = {
      shape: shapes[startIdx + 4],
      fill: 4 % 2 === 0 ? 'none' : 'hatch',
      dots: dotStart + 4 * dotStep,
      r: 31
    };
    distractors = [
      { shape: shapes[startIdx + 4], fill: 'solid', dots: correctSpec.dots, r: 31 },
      { shape: shapes[startIdx + 4], fill: correctSpec.fill, dots: correctSpec.dots - 1, r: 31 },
      { shape: shapes[startIdx + 3], fill: correctSpec.fill, dots: correctSpec.dots, r: 31 },
      { shape: shapes[startIdx + 4], fill: 'hatch', dots: correctSpec.dots - 2, r: 31 }
    ];
    const sideStart = startIdx + 3;
    stem = `Amati perubahan jumlah sisi bangun datar dan banyaknya titik di dalamnya pada seri berikut. Pilih gambar yang tepat untuk mengisi kotak bertanda tanya.`;
    explanation = `Jumlah sisi bertambah 1 setiap langkah (${sideStart}, ${sideStart + 1}, ${sideStart + 2}, ${sideStart + 3}, lalu ${sideStart + 4} sisi), arsiran bergantian (polos, arsir, polos, arsir, polos), dan jumlah titik bertambah ${dotStep} menjadi ${correctSpec.dots} titik.`;
  } else if (variant === 2) {
    // 3x3 grid block shifting step
    const step = (slotIdx % 2) === 0 ? 1 : 2;
    const startPos = (tryoutNum * 2 + slotIdx) % 9;
    const makeMask = (k) => [(startPos + k * step) % 9, (startPos + k * step + 1) % 9];
    frames = [0, 1, 2, 3].map((i) => ({ gridSize: 3, gridDots: makeMask(i) }));
    correctSpec = { gridSize: 3, gridDots: makeMask(4) };
    distractors = [
      { gridSize: 3, gridDots: makeMask(3) },
      { gridSize: 3, gridDots: makeMask(5) },
      { gridSize: 3, gridDots: [(startPos + 4 * step) % 9, (startPos + 4 * step + 3) % 9] },
      { gridSize: 3, gridDots: [(startPos + 4 * step + 2) % 9, (startPos + 4 * step + 4) % 9] }
    ];
    stem = `Perhatikan pergeseran dua petak berwarna hijau tua pada kisi 3×3 berikut. Tentukan konfigurasi petak yang benar untuk gambar selanjutnya.`;
    explanation = `Kedua petak berwarna bergeser maju sebanyak ${step} indeks secara berurutan (kiri-ke-kanan, atas-ke-bawah dengan perputaran kembali ke indeks awal). Maka pada tahap kelima berada di posisi indeks ${correctSpec.gridDots.map((x) => x + 1).join(' dan ')}.`;
  } else {
    // Bars count + rotating L-shape overlay / double border
    const barsStart = ((tryoutNum + slotIdx) % 2) + 1;
    frames = [0, 1, 2, 3].map((i) => ({
      shape: 'bars',
      dots: barsStart + i,
      angle: ((i + tryoutNum) % 2 === 0 ? 0 : 90),
      fill: i % 2 === 0 ? 'ink' : 'solid',
      r: 28
    }));
    correctSpec = {
      shape: 'bars',
      dots: barsStart + 4,
      angle: ((4 + tryoutNum) % 2 === 0 ? 0 : 90),
      fill: 4 % 2 === 0 ? 'ink' : 'solid',
      r: 28
    };
    distractors = [
      { shape: 'bars', dots: barsStart + 3, angle: correctSpec.angle, fill: correctSpec.fill, r: 28 },
      { shape: 'bars', dots: barsStart + 4, angle: correctSpec.angle === 0 ? 90 : 0, fill: correctSpec.fill, r: 28 },
      { shape: 'bars', dots: barsStart + 5, angle: correctSpec.angle, fill: correctSpec.fill, r: 28 },
      { shape: 'bars', dots: barsStart + 4, angle: correctSpec.angle === 0 ? 45 : 135, fill: 'solid', r: 28 }
    ];
    stem = `Identifikasi perubahan jumlah batang dan orientasi (tegak/mendatar) pada urutan gambar berikut. Pilih gambar kelima yang melanjutkan pola dengan tepat.`;
    explanation = `Jumlah batang bertambah 1 pada setiap langkah (${barsStart} → ${barsStart + 4}) dan orientasinya bergantian 90° (tegak/mendatar) setiap pergantian kotak.`;
  }

  // Build stimulus strip SVG (4 boxes + ? box)
  const boxW = 92;
  const gap = 14;
  const totalW = 5 * boxW + 4 * gap + 24;
  const totalH = 112;
  let strip = HATCH_DEF + `<rect width="${totalW}" height="${totalH}" rx="12" fill="${BG}" stroke="${BORDER}" stroke-width="1"/>`;
  frames.forEach((f, idx) => {
    const x = 12 + idx * (boxW + gap);
    const y = 10;
    const innerCell = renderCellSvg(f, boxW, boxW).replace(/^<svg[^>]*>/, '').replace(/<\/svg>$/, '');
    strip += `<g transform="translate(${x},${y})">${innerCell}</g>`;
    strip += `<text x="${x + boxW + gap / 2}" y="${totalH / 2 + 5}" text-anchor="middle" font-size="14" font-weight="700" fill="${MUTED}">→</text>`;
  });
  const qx = 12 + 4 * (boxW + gap);
  strip += `<rect x="${qx}" y="10" width="${boxW}" height="${boxW}" rx="8" fill="${'#E7F0EF'}" stroke="${TEAL}" stroke-width="2" stroke-dasharray="6 4"/>`;
  strip += `<text x="${qx + boxW / 2}" y="${10 + boxW / 2 + 9}" text-anchor="middle" font-size="28" font-weight="700" fill="${TEAL}">?</text>`;

  const stimSrc = saveSvg(outDir, `${qId}-stim.svg`, svgWrap(strip, totalW, totalH));

  // Shuffle options deterministically so correct answer rotates across A-E
  const optionIds = ['A', 'B', 'C', 'D', 'E'];
  const correctPos = (tryoutNum * 3 + slotIdx * 2) % 5;
  const orderedSpecs = [...distractors.slice(0, 4)];
  orderedSpecs.splice(correctPos, 0, correctSpec);

  const options = optionIds.map((id, idx) => {
    const optSrc = saveSvg(outDir, `${qId}-opt-${id}.svg`, renderCellSvg(orderedSpecs[idx], 104, 104));
    return {
      id,
      text: null,
      images: [{ src: optSrc, alt: `Pilihan gambar ${id}` }]
    };
  });

  return {
    id: qId,
    category: 'TIU',
    officialCompetencyId: 'TIU_FIGURAL_SERIAL',
    officialCompetency: 'Serial Gambar',
    competencyGroup: 'Figural',
    competencyIndicator: 'Mengidentifikasi pola dalam urutan gambar',
    questionType: 'multiple_choice',
    difficulty,
    sourceBasis: 'derived_practice',
    question: {
      text: `[TO ${tryoutNum} · Seri #${slotIdx + 1}] ${stem}`,
      images: [{ src: stimSrc, alt: `Seri gambar soal ${qId}` }]
    },
    options,
    correctAnswer: optionIds[correctPos],
    explanation,
    weight: 5
  };
}

function makeAnalogiQuestion(tryoutNum, slotIdx, difficulty, outDir, qId) {
  const variant = (tryoutNum * 5 + slotIdx * 11) % 3;
  const baseShapes = ['triangle', 'square', 'diamond', 'pentagon', 'hexagon', 'circle'];
  const shapeA = baseShapes[(tryoutNum + slotIdx) % baseShapes.length];
  const shapeC = baseShapes[(tryoutNum + slotIdx + 2) % baseShapes.length];

  let pairA, pairB, pairC, correctSpec, distractors, stem, explanation;

  if (variant === 0) {
    // Rotate +90° and change fill none -> solid + add 1 inner dot
    const rot = [90, 180][(tryoutNum + slotIdx) % 2];
    pairA = { shape: shapeA === 'circle' ? 'triangle' : shapeA, fill: 'none', angle: 0, dots: 1, r: 30 };
    pairB = { shape: pairA.shape, fill: 'solid', angle: rot, dots: 2, r: 30 };
    pairC = { shape: shapeC === 'circle' ? 'pentagon' : shapeC, fill: 'none', angle: 45, dots: 2, r: 30 };
    correctSpec = { shape: pairC.shape, fill: 'solid', angle: (45 + rot) % 360, dots: 3, r: 30 };
    distractors = [
      { shape: pairC.shape, fill: 'none', angle: correctSpec.angle, dots: 3, r: 30 },
      { shape: pairC.shape, fill: 'solid', angle: pairC.angle, dots: 3, r: 30 },
      { shape: pairC.shape, fill: 'solid', angle: correctSpec.angle, dots: 2, r: 30 },
      { shape: pairC.shape, fill: 'hatch', angle: correctSpec.angle, dots: 4, r: 30 }
    ];
    stem = `Analogi gambar berikut menunjukkan hubungan tertentu antara pasangan pertama (kiri). Terapkan pola perubahan yang sama untuk menemukan gambar keempat.`;
    explanation = `Transformasi dari gambar pertama ke kedua adalah: rotasi ${rot}° searah jarum jam, pengisian warna menjadi penuh (solid), dan penambahan 1 titik. Menerapkan aturan sama ke gambar ketiga menghasilkan bangun yang berotasi ke ${correctSpec.angle}°, terisi penuh, dan bertitik 3.`;
  } else if (variant === 1) {
    // Single -> double nested + dot count doubled
    const d1 = (slotIdx % 2) + 1;
    const d2 = d1 + 1;
    pairA = { shape: shapeA, fill: 'none', double: false, dots: d1, r: 30 };
    pairB = { shape: shapeA, fill: 'none', double: true, dots: d1 * 2, r: 30 };
    pairC = { shape: shapeC, fill: 'none', double: false, dots: d2, r: 30 };
    correctSpec = { shape: shapeC, fill: 'none', double: true, dots: d2 * 2, r: 30 };
    distractors = [
      { shape: shapeC, fill: 'none', double: false, dots: d2 * 2, r: 30 },
      { shape: shapeC, fill: 'none', double: true, dots: d2 + 1, r: 30 },
      { shape: shapeC, fill: 'solid', double: true, dots: d2, r: 30 },
      { shape: shapeA, fill: 'none', double: true, dots: d2 * 2, r: 30 }
    ];
    stem = `Tentukan gambar pengganti tanda tanya yang memiliki hubungan analogis serupa dengan pasangan gambar pertama.`;
    explanation = `Hubungan dari gambar pertama ke kedua adalah: bangun berubah menjadi garis ganda (double) dan jumlah titik di dalamnya dikali dua (${d1}→${d1 * 2}). Pada pasangan kedua berlaku sama: ${d2} titik menjadi ${d2 * 2} titik dengan garis ganda.`;
  } else {
    // Outer and inner shape swap
    const s1 = baseShapes[(tryoutNum + slotIdx) % 3]; // tri/sq/dia
    const s2 = baseShapes[3 + ((tryoutNum + slotIdx) % 3)]; // pent/hex/cir
    pairA = { multi: true, outer: { shape: s1, fill: 'none', r: 34 }, inner: { shape: s2, fill: 'solid', r: 15 } };
    pairB = { multi: true, outer: { shape: s2, fill: 'none', r: 34 }, inner: { shape: s1, fill: 'solid', r: 15 } };
    const s3 = baseShapes[(tryoutNum + slotIdx + 1) % 3];
    const s4 = baseShapes[3 + ((tryoutNum + slotIdx + 2) % 3)];
    pairC = { multi: true, outer: { shape: s3, fill: 'none', r: 34 }, inner: { shape: s4, fill: 'solid', r: 15 } };
    correctSpec = { multi: true, outer: { shape: s4, fill: 'none', r: 34 }, inner: { shape: s3, fill: 'solid', r: 15 } };
    distractors = [
      { multi: true, outer: { shape: s3, fill: 'none', r: 34 }, inner: { shape: s4, fill: 'none', r: 15 } },
      { multi: true, outer: { shape: s4, fill: 'solid', r: 34 }, inner: { shape: s3, fill: 'none', r: 15 } },
      { multi: true, outer: { shape: s3, fill: 'solid', r: 34 }, inner: { shape: s4, fill: 'solid', r: 15 } },
      { multi: true, outer: { shape: s1, fill: 'none', r: 34 }, inner: { shape: s3, fill: 'solid', r: 15 } }
    ];
    stem = `Perhatikan hubungan antara bangun luar dan bangun dalam pada pasangan pertama. Pilih gambar keempat yang mengikuti aturan analogi tersebut.`;
    explanation = `Aturan analogi: bangun luar dan bangun dalam saling bertukar posisi dengan sifat arsir tetap (luar polos, dalam penuh). Maka bangun ketiga bertukar menjadi bangun dalam di luar (polos) dan bangun luar di dalam (penuh).`;
  }

  const boxW = 92;
  const totalW = 4 * boxW + 2 * 24 + 44 + 28;
  const totalH = 112;
  const put = (spec, x) => {
    const inner = renderCellSvg(spec, boxW, boxW).replace(/^<svg[^>]*>/, '').replace(/<\/svg>$/, '');
    return `<g transform="translate(${x},10)">${inner}</g>`;
  };
  let body = HATCH_DEF + `<rect width="${totalW}" height="${totalH}" rx="12" fill="${BG}" stroke="${BORDER}" stroke-width="1"/>`;
  let x = 14;
  body += put(pairA, x); x += boxW + 12;
  body += `<text x="${x}" y="62" text-anchor="middle" font-size="22" font-weight="700" fill="${TEAL}">:</text>`; x += 12;
  body += put(pairB, x); x += boxW + 22;
  body += `<text x="${x}" y="62" text-anchor="middle" font-size="22" font-weight="700" fill="${MUTED}">::</text>`; x += 22;
  body += put(pairC, x); x += boxW + 12;
  body += `<text x="${x}" y="62" text-anchor="middle" font-size="22" font-weight="700" fill="${TEAL}">:</text>`; x += 12;
  body += `<rect x="${x}" y="10" width="${boxW}" height="${boxW}" rx="8" fill="#E7F0EF" stroke="${TEAL}" stroke-width="2" stroke-dasharray="6 4"/>`;
  body += `<text x="${x + boxW / 2}" y="65" text-anchor="middle" font-size="28" font-weight="700" fill="${TEAL}">?</text>`;

  const stimSrc = saveSvg(outDir, `${qId}-stim.svg`, svgWrap(body, totalW, totalH));

  const optionIds = ['A', 'B', 'C', 'D', 'E'];
  const correctPos = (tryoutNum * 2 + slotIdx * 4) % 5;
  const orderedSpecs = [...distractors.slice(0, 4)];
  orderedSpecs.splice(correctPos, 0, correctSpec);

  const options = optionIds.map((id, idx) => {
    const optSrc = saveSvg(outDir, `${qId}-opt-${id}.svg`, renderCellSvg(orderedSpecs[idx], 104, 104));
    return { id, text: null, images: [{ src: optSrc, alt: `Pilihan gambar ${id}` }] };
  });

  return {
    id: qId,
    category: 'TIU',
    officialCompetencyId: 'TIU_FIGURAL_ANALOGI',
    officialCompetency: 'Analogi Gambar',
    competencyGroup: 'Figural',
    competencyIndicator: 'Memahami hubungan dua gambar dan menerapkannya pada pasangan lain',
    questionType: 'multiple_choice',
    difficulty,
    sourceBasis: 'derived_practice',
    question: {
      text: `[TO ${tryoutNum} · Analogi #${slotIdx + 1}] ${stem}`,
      images: [{ src: stimSrc, alt: `Analogi gambar soal ${qId}` }]
    },
    options,
    correctAnswer: optionIds[correctPos],
    explanation,
    weight: 5
  };
}

function makeMatriksQuestion(tryoutNum, slotIdx, difficulty, outDir, qId) {
  const variant = (tryoutNum * 3 + slotIdx * 7) % 3;
  let cells = [];
  let correctSpec;
  let distractors = [];
  let stem = '';
  let explanation = '';

  if (variant === 0) {
    // 3x3 Latin square of shapes & fills (each row and col has all 3 shapes & all 3 fills)
    const shapeSet = [
      ['circle', 'square', 'triangle'],
      ['diamond', 'pentagon', 'hexagon']
    ][(tryoutNum + slotIdx) % 2];
    const fillSet = ['none', 'hatch', 'solid'];
    const shift = (tryoutNum + slotIdx) % 3;
    for (let r = 0; r < 3; r++) {
      for (let c = 0; c < 3; c++) {
        cells.push({
          shape: shapeSet[(r + c + shift) % 3],
          fill: fillSet[(r * 2 + c + shift) % 3],
          r: 28
        });
      }
    }
    correctSpec = cells[8];
    distractors = [
      { shape: shapeSet[(2 + 2 + shift + 1) % 3], fill: correctSpec.fill, r: 28 },
      { shape: correctSpec.shape, fill: fillSet[(4 + 2 + shift + 1) % 3], r: 28 },
      { shape: shapeSet[(2 + 2 + shift + 2) % 3], fill: fillSet[(4 + 2 + shift + 1) % 3], r: 28 },
      { shape: shapeSet[(2 + 2 + shift + 1) % 3], fill: fillSet[(4 + 2 + shift + 2) % 3], r: 28 }
    ];
    stem = `Perhatikan matriks gambar 3×3 berikut. Setiap baris dan kolom memuat kombinasi bentuk dan arsiran yang unik. Tentukan gambar yang tepat untuk sel kanan bawah (?).`;
    explanation = `Pada matriks persegi Latin ini, setiap baris dan kolom wajib berisi ketiga bentuk serta ketiga jenis arsiran tepat satu kali. Dengan mengeliminasi bentuk dan arsiran yang sudah ada pada baris ke-3 dan kolom ke-3, diperoleh kombinasi yang tepat.`;
  } else if (variant === 1) {
    // Additive dot counts: col3 = col1 + col2
    const baseA = (tryoutNum + slotIdx) % 2 === 0 ? [1, 2, 2] : [2, 1, 1];
    const baseB = (tryoutNum % 2) === 0 ? [2, 1, 3] : [1, 2, 3];
    const shapesRow = ['circle', 'square', 'diamond'];
    for (let r = 0; r < 3; r++) {
      const a = baseA[r];
      const b = baseB[r];
      cells.push({ shape: shapesRow[r], fill: 'none', dots: a, r: 30 });
      cells.push({ shape: shapesRow[r], fill: 'none', dots: b, r: 30 });
      cells.push({ shape: shapesRow[r], fill: 'none', dots: a + b, r: 30 });
    }
    correctSpec = cells[8];
    distractors = [
      { shape: shapesRow[2], fill: 'none', dots: Math.max(1, correctSpec.dots - 1), r: 30 },
      { shape: shapesRow[2], fill: 'solid', dots: correctSpec.dots, r: 30 },
      { shape: shapesRow[2], fill: 'none', dots: Math.min(6, correctSpec.dots + 1), r: 30 },
      { shape: shapesRow[0], fill: 'none', dots: correctSpec.dots, r: 30 }
    ];
    stem = `Amati hubungan jumlah titik secara mendatar (dari kolom kiri ke kanan) pada matriks 3×3 berikut. Pilih gambar yang tepat untuk melengkapi sel yang kosong.`;
    explanation = `Jumlah titik pada kolom ketiga merupakan penjumlahan titik kolom pertama dan kolom kedua pada baris yang sama, dengan bentuk bangun datar tetap. Pada baris ketiga: ${baseA[2]} + ${baseB[2]} = ${correctSpec.dots} titik di dalam ${shapesRow[2]}.`;
  } else {
    // 3x3 grid superposition (XOR / union of two 3x3 pixel masks across rows)
    const rowMasks = [
      [[0, 1, 2], [2, 5, 8], [0, 1, 5, 8]],
      [[0, 3, 6], [6, 7, 8], [0, 3, 7, 8]],
      [[1, 4, 7], [3, 4, 5], [1, 3, 5, 7]]
    ];
    const rot = (tryoutNum + slotIdx) % 3;
    for (let r = 0; r < 3; r++) {
      const m = rowMasks[(r + rot) % 3];
      cells.push({ gridSize: 3, gridDots: m[0] });
      cells.push({ gridSize: 3, gridDots: m[1] });
      cells.push({ gridSize: 3, gridDots: m[2] });
    }
    correctSpec = cells[8];
    const unionAll = [...new Set([...cells[6].gridDots, ...cells[7].gridDots])].sort();
    const interAll = cells[6].gridDots.filter((x) => cells[7].gridDots.includes(x)).sort();
    distractors = [
      { gridSize: 3, gridDots: unionAll },
      { gridSize: 3, gridDots: interAll.length ? interAll : [4] },
      { gridSize: 3, gridDots: [0, 2, 6, 8] },
      { gridSize: 3, gridDots: [0, 4, 8] }
    ].filter((d) => JSON.stringify(d.gridDots) !== JSON.stringify(correctSpec.gridDots));
    while (distractors.length < 4) {
      distractors.push({ gridSize: 3, gridDots: [1, 2, 3, distractors.length + 4] });
    }
    stem = `Pada matriks 3×3 berikut, gambar kolom ketiga dihasilkan dari penggabungan bersyarat (aturan XOR: petak yang bertumpuk saling menghapus) dari kolom pertama dan kedua. Tentukan hasil untuk baris ketiga.`;
    explanation = `Aturan penggabungan adalah XOR: petak yang aktif hanya di salah satu gambar (kolom 1 atau kolom 2) akan tetap berwarna gelap di kolom 3, sedangkan petak yang sama-sama aktif di kedua gambar akan hilang.`;
  }

  const boxW = 84;
  const gap = 10;
  const totalW = 3 * boxW + 2 * gap + 24;
  const totalH = 3 * boxW + 2 * gap + 24;
  let body = HATCH_DEF + `<rect width="${totalW}" height="${totalH}" rx="12" fill="${BG}" stroke="${BORDER}" stroke-width="1"/>`;
  for (let r = 0; r < 3; r++) {
    for (let c = 0; c < 3; c++) {
      const idx = r * 3 + c;
      const x = 12 + c * (boxW + gap);
      const y = 12 + r * (boxW + gap);
      if (idx === 8) {
        body += `<rect x="${x}" y="${y}" width="${boxW}" height="${boxW}" rx="8" fill="#E7F0EF" stroke="${TEAL}" stroke-width="2" stroke-dasharray="6 4"/>`;
        body += `<text x="${x + boxW / 2}" y="${y + boxW / 2 + 9}" text-anchor="middle" font-size="26" font-weight="700" fill="${TEAL}">?</text>`;
      } else {
        const inner = renderCellSvg(cells[idx], boxW, boxW).replace(/^<svg[^>]*>/, '').replace(/<\/svg>$/, '');
        body += `<g transform="translate(${x},${y})">${inner}</g>`;
      }
    }
  }

  const stimSrc = saveSvg(outDir, `${qId}-stim.svg`, svgWrap(body, totalW, totalH));

  const optionIds = ['A', 'B', 'C', 'D', 'E'];
  const correctPos = (tryoutNum * 4 + slotIdx) % 5;
  const orderedSpecs = [...distractors.slice(0, 4)];
  orderedSpecs.splice(correctPos, 0, correctSpec);

  const options = optionIds.map((id, idx) => {
    const optSrc = saveSvg(outDir, `${qId}-opt-${id}.svg`, renderCellSvg(orderedSpecs[idx], 104, 104));
    return { id, text: null, images: [{ src: optSrc, alt: `Pilihan gambar ${id}` }] };
  });

  return {
    id: qId,
    category: 'TIU',
    officialCompetencyId: 'TIU_FIGURAL_MATRIKS',
    officialCompetency: 'Penalaran Matriks',
    competencyGroup: 'Figural',
    competencyIndicator: 'Memahami pola visual dari berbagai sudut pandang dan memilih solusi tepat',
    questionType: 'multiple_choice',
    difficulty,
    sourceBasis: 'derived_practice',
    question: {
      text: `[TO ${tryoutNum} · Matriks #${slotIdx + 1}] ${stem}`,
      images: [{ src: stimSrc, alt: `Matriks penalaran soal ${qId}` }]
    },
    options,
    correctAnswer: optionIds[correctPos],
    explanation,
    weight: 5
  };
}

export function generateFiguralForTryout(tryoutNum, outDir, getDiff, startNumber) {
  const qs = [];
  let num = startNumber;
  for (let i = 0; i < 4; i++) {
    const qId = `TO${String(tryoutNum).padStart(2, '0')}-TIU-${String(num).padStart(3, '0')}`;
    const q = makeSerialQuestion(tryoutNum, i, getDiff(i, 4), outDir, qId);
    qs.push({ ...q, tryoutId: `tryout-${String(tryoutNum).padStart(2, '0')}`, number: num });
    num++;
  }
  for (let i = 0; i < 3; i++) {
    const qId = `TO${String(tryoutNum).padStart(2, '0')}-TIU-${String(num).padStart(3, '0')}`;
    const q = makeAnalogiQuestion(tryoutNum, i, getDiff(i, 3), outDir, qId);
    qs.push({ ...q, tryoutId: `tryout-${String(tryoutNum).padStart(2, '0')}`, number: num });
    num++;
  }
  for (let i = 0; i < 3; i++) {
    const qId = `TO${String(tryoutNum).padStart(2, '0')}-TIU-${String(num).padStart(3, '0')}`;
    const q = makeMatriksQuestion(tryoutNum, i, getDiff(i, 3), outDir, qId);
    qs.push({ ...q, tryoutId: `tryout-${String(tryoutNum).padStart(2, '0')}`, number: num });
    num++;
  }
  return qs;
}
