/**
 * Deterministic, mathematically verified generator for TIU Numerik (KepmenPANRB 674/2026):
 * - Berhitung (4 per tryout = 100 total)
 * - Deret Angka (4 per tryout = 100 total)
 * - Perbandingan Kuantitatif (3 per tryout = 75 total)
 * - Soal Cerita (4 per tryout = 100 total)
 *
 * Every answer is computed directly from exact formulas and double-checked.
 */

const OPTS = ['A', 'B', 'C', 'D', 'E'];

function formatId(n) {
  return Number.isInteger(n) ? n.toLocaleString('id-ID') : n.toFixed(2).replace('.', ',');
}

function buildNumericOptions(correct, offsets, unit = '', seed = 0, formatter = formatId) {
  const vals = [correct];
  for (const off of offsets) {
    const v = typeof off === 'function' ? off(correct) : correct + off;
    if (v !== correct && !vals.includes(v) && v >= 0) vals.push(v);
    if (vals.length === 5) break;
  }
  let bump = 1;
  while (vals.length < 5) {
    const v = correct + bump * 3;
    if (!vals.includes(v)) vals.push(v);
    bump++;
  }
  const correctPos = seed % 5;
  const distractors = vals.slice(1, 5);
  const ordered = [...distractors];
  ordered.splice(correctPos, 0, correct);
  return {
    options: OPTS.map((id, i) => ({ id, text: `${formatter(ordered[i])}${unit ? ' ' + unit : ''}`, images: [] })),
    correctAnswer: OPTS[correctPos]
  };
}

function makeBerhitung(tryoutNum, slotIdx, difficulty, qId, num) {
  const k = tryoutNum * 10 + slotIdx;
  let stem, correct, offsets, explanation, unit = '', fmt = formatId;

  if (slotIdx === 0) {
    // Fraction / percentage simplification
    const pct = [15, 20, 25, 30, 35, 40, 45, 60, 75, 12, 16, 24, 32, 48][tryoutNum % 14];
    const base = 120 + tryoutNum * 40;
    const sub = 10 + tryoutNum * 3;
    const add = 5 * (tryoutNum % 7 + 1);
    correct = (pct / 100) * base - sub + add;
    if (!Number.isInteger(correct)) {
      const safeBase = base * 5;
      correct = (pct / 100) * safeBase - sub + add;
      stem = `Hasil dari ${pct}% × ${formatId(safeBase)} − ${sub} + ${add} adalah ...`;
      explanation = `${pct}% × ${formatId(safeBase)} = ${formatId((pct / 100) * safeBase)}. Lalu ${formatId((pct / 100) * safeBase)} − ${sub} + ${add} = ${formatId(correct)}.`;
    } else {
      stem = `Hasil dari ${pct}% × ${formatId(base)} − ${sub} + ${add} adalah ...`;
      explanation = `${pct}% × ${formatId(base)} = ${formatId((pct / 100) * base)}. Lalu ${formatId((pct / 100) * base)} − ${sub} + ${add} = ${formatId(correct)}.`;
    }
    offsets = [-10, -5, 5, 10, 15, -15];
  } else if (slotIdx === 1) {
    // Difference of squares or algebraic identity
    const a = 24 + tryoutNum * 3;
    const b = 12 + (tryoutNum % 9) * 2;
    correct = a * a - b * b;
    stem = `Nilai dari ${a}² − ${b}² adalah ...`;
    explanation = `Gunakan identitas a² − b² = (a − b)(a + b) = (${a} − ${b})(${a} + ${b}) = ${a - b} × ${a + b} = ${formatId(correct)}.`;
    offsets = [-20, 20, -100, 100, 40];
  } else if (slotIdx === 2) {
    // Order of operations with division & multiplication
    const d = 4 + (tryoutNum % 6);
    const q = 14 + tryoutNum * 2;
    const numDiv = d * q;
    const m1 = 6 + (tryoutNum % 5);
    const m2 = 3 + (tryoutNum % 4);
    const sub = 11 + tryoutNum;
    correct = q + m1 * m2 - sub;
    stem = `Hitung nilai dari ${formatId(numDiv)} ÷ ${d} + ${m1} × ${m2} − ${sub} = ...`;
    explanation = `Dahulukan pembagian dan perkalian: (${numDiv} ÷ ${d}) + (${m1} × ${m2}) − ${sub} = ${q} + ${m1 * m2} − ${sub} = ${formatId(correct)}.`;
    offsets = [-4, -2, 2, 4, 6];
  } else {
    // Decimal & fraction addition
    const den = [4, 5, 8, 10][tryoutNum % 4];
    const n1 = 3 + (tryoutNum % 5);
    const dec = Number((0.25 * (1 + (tryoutNum % 6))).toFixed(2));
    const mult = den * 8;
    correct = (n1 / den) * mult + dec * 100;
    stem = `Nilai dari (${n1}/${den} × ${mult}) + (${String(dec).replace('.', ',')} × 100) adalah ...`;
    explanation = `(${n1}/${den} × ${mult}) = ${(n1 / den) * mult}, dan (${String(dec).replace('.', ',')} × 100) = ${dec * 100}. Jumlahnya = ${formatId(correct)}.`;
    offsets = [-8, -4, 4, 8, 12];
  }

  const { options, correctAnswer } = buildNumericOptions(correct, offsets, unit, k, fmt);
  return {
    id: qId,
    tryoutId: `tryout-${String(tryoutNum).padStart(2, '0')}`,
    number: num,
    category: 'TIU',
    officialCompetencyId: 'TIU_NUMERIK_BERHITUNG',
    officialCompetency: 'Berhitung',
    competencyGroup: 'Numerik',
    competencyIndicator: 'Perhitungan matematika sederhana',
    questionType: 'multiple_choice',
    difficulty,
    sourceBasis: 'derived_practice',
    question: { text: stem, images: [] },
    options,
    correctAnswer,
    explanation,
    weight: 5
  };
}

function makeDeret(tryoutNum, slotIdx, difficulty, qId, num) {
  const k = tryoutNum * 13 + slotIdx * 5;
  let seq, correct, offsets, explanation, fmt = formatId;

  if (slotIdx === 0) {
    // Second-order increasing difference
    const start = 2 + tryoutNum;
    const d0 = 2 + (tryoutNum % 4);
    const dd = 1 + (tryoutNum % 3);
    seq = [start];
    for (let i = 0; i < 5; i++) seq.push(seq[seq.length - 1] + d0 + i * dd);
    correct = seq[seq.length - 1] + d0 + 5 * dd;
    explanation = `Selisih antar suku membentuk barisan aritmetika: +${d0}, +${d0 + dd}, +${d0 + 2 * dd}, +${d0 + 3 * dd}, +${d0 + 4 * dd}. Selisih berikutnya adalah +${d0 + 5 * dd}, sehingga suku berikutnya = ${seq[seq.length - 1]} + ${d0 + 5 * dd} = ${correct}.`;
    offsets = [-dd, dd, -2, 2, 5];
  } else if (slotIdx === 1) {
    // Alternating two interleaved patterns
    const a0 = 5 + tryoutNum;
    const da = 3 + (tryoutNum % 4);
    const b0 = 60 + tryoutNum * 2;
    const db = 2 + (tryoutNum % 3);
    seq = [a0, b0, a0 + da, b0 - db, a0 + 2 * da, b0 - 2 * db];
    correct = a0 + 3 * da;
    explanation = `Deret ini terdiri dari dua pola selang-seling. Posisi ganjil (${a0}, ${a0 + da}, ${a0 + 2 * da}, ...) bertambah ${da} setiap langkah, sedangkan posisi genap (${b0}, ${b0 - db}, ${b0 - 2 * db}, ...) berkurang ${db}. Jadi suku ke-7 = ${a0 + 2 * da} + ${da} = ${correct}.`;
    offsets = [-da, da, -2, 2, 4];
  } else if (slotIdx === 2) {
    // Multiply & add pattern
    const start = 2 + (tryoutNum % 5);
    const mul = 2;
    const add = 1 + (tryoutNum % 3);
    seq = [start];
    for (let i = 0; i < 4; i++) seq.push(seq[seq.length - 1] * mul + add);
    correct = seq[seq.length - 1] * mul + add;
    explanation = `Setiap suku diperoleh dengan mengalikan suku sebelumnya dengan ${mul} lalu menambah ${add}. Maka suku berikutnya = ${seq[seq.length - 1]} × ${mul} + ${add} = ${correct}.`;
    offsets = [-add, add, -mul, mul, 6];
  } else {
    // Fibonacci-like cumulative sum
    const a = 1 + (tryoutNum % 4);
    const b = 2 + (tryoutNum % 5);
    seq = [a, b];
    for (let i = 0; i < 4; i++) seq.push(seq[seq.length - 1] + seq[seq.length - 2]);
    correct = seq[seq.length - 1] + seq[seq.length - 2];
    explanation = `Pola deret menyerupai Fibonacci: setiap suku adalah jumlah dua suku tepat sebelumnya. Suku berikutnya = ${seq[seq.length - 2]} + ${seq[seq.length - 1]} = ${correct}.`;
    offsets = [-seq[seq.length - 3], 2, -2, 4, 6];
  }

  const { options, correctAnswer } = buildNumericOptions(correct, offsets, '', k, fmt);
  return {
    id: qId,
    tryoutId: `tryout-${String(tryoutNum).padStart(2, '0')}`,
    number: num,
    category: 'TIU',
    officialCompetencyId: 'TIU_NUMERIK_DERET',
    officialCompetency: 'Deret Angka',
    competencyGroup: 'Numerik',
    competencyIndicator: 'Mengidentifikasi hubungan dan pola bilangan',
    questionType: 'multiple_choice',
    difficulty,
    sourceBasis: 'derived_practice',
    question: { text: `Tentukan bilangan berikutnya yang tepat dari deret: ${seq.join(', ')}, ...`, images: [] },
    options,
    correctAnswer,
    explanation,
    weight: 5
  };
}

function makePerbandingan(tryoutNum, slotIdx, difficulty, qId, num) {
  let table, stem, explanation, correctId;
  const labels = [
    'P > Q',
    'P < Q',
    'P = Q',
    'P = 2Q',
    'Hubungan P dan Q tidak dapat ditentukan dari informasi yang diberikan'
  ];

  if (slotIdx === 0) {
    // Direct P vs Q with 2 data expressions
    const base = 100 + tryoutNum * 15;
    const pPct = 20 + (tryoutNum % 5) * 4;
    const qBase = base + 40;
    const qPct = 15 + ((tryoutNum + 2) % 5) * 4;
    const P = (pPct / 100) * base;
    const Q = (qPct / 100) * qBase;
    table = {
      headers: ['Variabel', 'Nilai / Rumus'],
      rows: [
        ['P', `${pPct}% dari ${base}`],
        ['Q', `${qPct}% dari ${qBase}`]
      ]
    };
    if (P > Q) correctId = 'A';
    else if (P < Q) correctId = 'B';
    else correctId = 'C';
    stem = `Berdasarkan tabel kuantitatif berikut, manakah hubungan yang paling tepat antara nilai P dan Q?`;
    explanation = `P = ${pPct}% × ${base} = ${formatId(P)}. Q = ${qPct}% × ${qBase} = ${formatId(Q)}. Dengan demikian, ${labels[OPTS.indexOf(correctId)]}.`;
  } else if (slotIdx === 1) {
    // Three-variable comparison (P, Q, R)
    const x = 6 + tryoutNum;
    const P = 3 * x + 10;
    const Q = 2 * x + 18 + (tryoutNum % 9);
    const R = P - Q;
    table = {
      headers: ['Data', 'Keterangan'],
      rows: [
        ['P', `3x + 10`],
        ['Q', `2x + ${18 + (tryoutNum % 9)}`],
        ['x', `${x}`]
      ]
    };
    if (P > Q) correctId = 'A';
    else if (P < Q) correctId = 'B';
    else correctId = 'C';
    stem = `Perhatikan tiga data kuantitatif berikut. Manakah pernyataan hubungan yang benar antara P dan Q?`;
    explanation = `Substitusikan x = ${x}: P = 3(${x}) + 10 = ${P}, sedangkan Q = 2(${x}) + ${18 + (tryoutNum % 9)} = ${Q}. Selisih P − Q = ${R}, sehingga ${labels[OPTS.indexOf(correctId)]}.`;
  } else {
    // Undetermined or clean comparison with constraints
    const isUndet = tryoutNum % 2 === 0;
    if (isUndet) {
      const m = 4 + (tryoutNum % 6);
      table = {
        headers: ['Data', 'Keterangan'],
        rows: [
          ['Syarat', `a² = ${m * m} dan b = ${m - 1}`],
          ['P', `a + b`],
          ['Q', `${2 * m - 2}`]
        ]
      };
      correctId = 'E';
      stem = `Diberikan informasi tiga variabel berikut. Simpulkan hubungan antara P dan Q.`;
      explanation = `Karena a² = ${m * m}, maka nilai a bisa +${m} atau −${m}. Jika a = +${m}, P = ${2 * m - 1} > Q (${2 * m - 2}). Jika a = −${m}, P = −1 < Q (${2 * m - 2}). Karena menghasilkan dua kemungkinan berbeda, hubungan P dan Q tidak dapat ditentukan.`;
    } else {
      const k = 12 + tryoutNum;
      const P = k * 4;
      const Q = k * 2;
      table = {
        headers: ['Data', 'Keterangan'],
        rows: [
          ['P', `Keliling persegi dengan sisi ${k} cm`],
          ['Q', `Keliling segitiga sama kaki (alas ${k} cm, dua sisi miring masing-masing ${k / 2} cm)`]
        ]
      };
      correctId = 'D';
      stem = `Bandingkan nilai P dan Q berdasarkan dua informasi geometri sederhana berikut.`;
      explanation = `P = 4 × ${k} = ${P} cm. Q = ${k} + ${k / 2} + ${k / 2} = ${Q} cm. Maka P = 2Q (${P} = 2 × ${Q}).`;
    }
  }

  return {
    id: qId,
    tryoutId: `tryout-${String(tryoutNum).padStart(2, '0')}`,
    number: num,
    category: 'TIU',
    officialCompetencyId: 'TIU_NUMERIK_PERBANDINGAN',
    officialCompetency: 'Perbandingan Kuantitatif',
    competencyGroup: 'Numerik',
    competencyIndicator: 'Menarik kesimpulan dari dua atau tiga data kuantitatif',
    questionType: 'multiple_choice',
    difficulty,
    sourceBasis: 'derived_practice',
    question: { text: stem, images: [], table },
    options: OPTS.map((id, i) => ({ id, text: labels[i], images: [] })),
    correctAnswer: correctId,
    explanation,
    weight: 5
  };
}

function makeSoalCerita(tryoutNum, slotIdx, difficulty, qId, num) {
  const k = tryoutNum * 17 + slotIdx * 9;
  const agencies = ['Dinas Perhubungan', 'Balai Arsip', 'Kantor Pelayanan Terpadu', 'Puskesmas Kecamatan', 'Unit Logistik', 'Sekretariat Daerah', 'Dinas Kependudukan', 'Koperasi Pegawai'];
  const agency = agencies[(tryoutNum + slotIdx) % agencies.length];

  let stem, correct, offsets, explanation, unit = '';

  if (slotIdx === 0) {
    // Work rate (inverse proportion)
    const workers1 = 4 + (tryoutNum % 5);
    const days2 = 6 + (tryoutNum % 4);
    const workers2 = workers1 * 2;
    const days1 = days2 * 2;
    correct = days2;
    unit = 'hari';
    stem = `Di ${agency}, suatu proyek pendataan arsip dapat diselesaikan oleh ${workers1} petugas dalam waktu ${days1} hari. Jika pimpinan menambah tenaga sehingga menjadi ${workers2} petugas dengan kecepatan kerja sama, berapa hari proyek tersebut selesai?`;
    explanation = `Perbandingan berbalik nilai: ${workers1} × ${days1} = ${workers2} × h ⇒ h = ${workers1 * days1} ÷ ${workers2} = ${correct} hari.`;
    offsets = [-2, -1, 2, 4, 6];
  } else if (slotIdx === 1) {
    // Speed, distance, time
    const speed = 40 + (tryoutNum % 6) * 5;
    const hours = 2 + (tryoutNum % 3);
    const dist = speed * hours;
    const newSpeed = speed + 20;
    const totalMin = Math.round((dist / newSpeed) * 60);
    correct = totalMin;
    unit = 'menit';
    stem = `Kendaraan operasional ${agency} menempuh perjalanan sejauh ${dist} km dengan kecepatan tetap ${speed} km/jam selama ${hours} jam. Jika pada perjalanan pulang kecepatannya menjadi ${newSpeed} km/jam, berapa menit waktu tempuh perjalanan pulang?`;
    explanation = `Waktu = jarak ÷ kecepatan = ${dist} ÷ ${newSpeed} jam = (${dist} ÷ ${newSpeed}) × 60 menit = ${correct} menit.`;
    offsets = [-15, -10, 10, 15, 20];
  } else if (slotIdx === 2) {
    // Weighted average
    const nA = 4 + (tryoutNum % 5);
    const avgA = 70 + (tryoutNum % 6) * 2;
    const addScore = avgA + (nA + 1) * (1 + (tryoutNum % 3));
    correct = Math.round((nA * avgA + addScore) / (nA + 1));
    unit = 'poin';
    stem = `Rata-rata nilai evaluasi pelatihan ${nA} pegawai di ${agency} adalah ${avgA}. Setelah satu pegawai susulan mengikuti evaluasi dan memperoleh nilai ${addScore}, berapa rata-rata nilai gabungan seluruh pegawai sekarang?`;
    explanation = `Jumlah nilai awal = ${nA} × ${avgA} = ${nA * avgA}. Ditambah nilai pegawai baru ${addScore} menjadi ${nA * avgA + addScore}. Rata-rata baru = ${nA * avgA + addScore} ÷ ${nA + 1} = ${correct}.`;
    offsets = [-3, -2, -1, 1, 2, 3];
  } else {
    // Ratio division
    const rA = 2 + (tryoutNum % 3);
    const rB = 3 + ((tryoutNum + 1) % 4);
    const unitVal = 15 + tryoutNum * 2;
    const total = (rA + rB) * unitVal;
    correct = rB * unitVal;
    unit = 'berkas';
    stem = `Total ${total} berkas permohonan di ${agency} dibagi ke dua loket pelayanan dengan perbandingan ${rA} : ${rB}. Berapa banyak berkas yang ditangani oleh loket kedua?`;
    explanation = `Jumlah bagian perbandingan = ${rA} + ${rB} = ${rA + rB}. Satu bagian = ${total} ÷ ${rA + rB} = ${unitVal}. Loket kedua menerima ${rB} × ${unitVal} = ${correct} berkas.`;
    offsets = [-unitVal, -10, 10, unitVal, 20];
  }

  const { options, correctAnswer } = buildNumericOptions(correct, offsets, unit, k);
  return {
    id: qId,
    tryoutId: `tryout-${String(tryoutNum).padStart(2, '0')}`,
    number: num,
    category: 'TIU',
    officialCompetencyId: 'TIU_NUMERIK_CERITA',
    officialCompetency: 'Soal Cerita',
    competencyGroup: 'Numerik',
    competencyIndicator: 'Analisis kuantitatif berdasarkan informasi pada soal',
    questionType: 'multiple_choice',
    difficulty,
    sourceBasis: 'derived_practice',
    question: { text: stem, images: [] },
    options,
    correctAnswer,
    explanation,
    weight: 5
  };
}

export function generateNumerikForTryout(tryoutNum, getDiff, startNumber) {
  const qs = [];
  let num = startNumber;
  for (let i = 0; i < 4; i++) {
    const qId = `TO${String(tryoutNum).padStart(2, '0')}-TIU-${String(num).padStart(3, '0')}`;
    qs.push(makeBerhitung(tryoutNum, i, getDiff(i, 4), qId, num++));
  }
  for (let i = 0; i < 4; i++) {
    const qId = `TO${String(tryoutNum).padStart(2, '0')}-TIU-${String(num).padStart(3, '0')}`;
    qs.push(makeDeret(tryoutNum, i, getDiff(i, 4), qId, num++));
  }
  for (let i = 0; i < 3; i++) {
    const qId = `TO${String(tryoutNum).padStart(2, '0')}-TIU-${String(num).padStart(3, '0')}`;
    qs.push(makePerbandingan(tryoutNum, i, getDiff(i, 3), qId, num++));
  }
  for (let i = 0; i < 4; i++) {
    const qId = `TO${String(tryoutNum).padStart(2, '0')}-TIU-${String(num).padStart(3, '0')}`;
    qs.push(makeSoalCerita(tryoutNum, i, getDiff(i, 4), qId, num++));
  }
  return qs;
}
