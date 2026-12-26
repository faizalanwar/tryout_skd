/**
 * Formally verified generator for TIU Verbal (KepmenPANRB 674/2026):
 * - Silogisme (4 per tryout = 100 total)
 * - Penalaran Induktif (3 per tryout = 75 total)
 * - Analitis (3 per tryout = 75 total)
 *
 * All deductive syllogisms follow strict formal logic (Barbara, Modus Ponens,
 * Modus Tollens, Disjunctive Syllogism, Particular Affirmative).
 * All analytical puzzles are programmatically generated with a single unique truth.
 */

const OPTS = ['A', 'B', 'C', 'D', 'E'];

const SILOGISME_SUBJECTS = [
  ['pegawai baru', 'peserta orientasi', 'memiliki kartu akses gedung'],
  ['dokumen pengadaan', 'berkas bernilai di atas Rp50 juta', 'diperiksa inspektorat'],
  ['kendaraan dinas', 'mobil operasional lapangan', 'lulus uji kelayakan berkala'],
  ['asn pelayanan', 'petugas loket terpadu', 'mengikuti pelatihan komunikasi publik'],
  ['warga penerima manfaat', 'keluarga terdaftar di data terpadu', 'memperoleh kartu layanan'],
  ['aplikasi pemerintah', 'sistem berbasis data kependudukan', 'diaudit keamanan informasinya'],
  ['surat resmi', 'naskah keputusan pimpinan', 'memakai nomor registrasi tunggal'],
  ['anggota tim teknis', 'analis sistem informasi', 'menguasai pencadangan data'],
  ['gedung publik', 'kantor layanan satu pintu', 'menyediakan jalur ramah disabilitas'],
  ['peserta diklat', 'calon pejabat fungsional', 'menyelesaikan modul etika kerja'],
  ['barang inventaris', 'aset elektronik kantor', 'dicatat dalam buku registrasi aset'],
  ['pengusul izin', 'pemohon izin operasional', 'melampirkan bukti domisili sah'],
  ['ruang arsip', 'gudang dokumen penting', 'dilengkapi pengatur kelembapan'],
  ['laporan keuangan', 'pertanggungjawaban anggaran', 'dipublikasikan tepat waktu'],
  ['tenaga pendamping', 'relawan layanan desa', 'mendapat pembekalan prosedur darurat'],
  ['petugas survei', 'enumerator statistik', 'membawa surat tugas resmi'],
  ['mahasiswa magang', 'peserta praktik kerja', 'menjaga kerahasiaan data instansi'],
  ['komunitas daerah', 'forum dialog warga', 'mengusung semangat kerukunan'],
  ['perangkat desa', 'operator sistem desa', 'memperbarui data warga tiap triwulan'],
  ['panitia seleksi', 'tim verifikator berkas', 'menandatangani pakta integritas'],
  ['produk lokal', 'komoditas usaha mikro binaan', 'memiliki label standar mutu'],
  ['fasilitas kesehatan', 'puskesmas rawat inap', 'siaga layanan darurat'],
  ['guru pembina', 'mentor literasi digital', 'menyusun modul pembelajaran mandiri'],
  ['jembatan penghubung', 'infrastruktur akses terpencil', 'diinspeksi tiap enam bulan'],
  ['pelayanan daring', 'portal aduan masyarakat', 'merespons laporan dalam dua hari kerja']
];

const NAMED_ACTORS = ['Raka', 'Nadia', 'Bima', 'Tania', 'Hendra', 'Sinta', 'Fajar', 'Laras', 'Dimas', 'Putri', 'Bagas', 'Wulan', 'Arif', 'Citra', 'Gilang', 'Dewi', 'Rendy', 'Maya', 'Ilham', 'Nisa', 'Taufik', 'Ayu', 'Yusuf', 'Rina', 'Andre'];

function makeSilogisme(tryoutNum, slotIdx, difficulty, qId, num) {
  const sIdx = (tryoutNum + slotIdx * 5) % SILOGISME_SUBJECTS.length;
  const [groupA, groupB, propC] = SILOGISME_SUBJECTS[sIdx];
  const actor = NAMED_ACTORS[(tryoutNum * 3 + slotIdx * 7) % NAMED_ACTORS.length];
  const rule = (tryoutNum + slotIdx) % 4;

  let stem, correct, distractors, explanation;

  if (rule === 0) {
    // Barbara: All A are B. All B are C. => All A are C.
    stem = `Premis 1: Semua ${groupA} adalah ${groupB}.\nPremis 2: Semua ${groupB} wajib ${propC}.\nKesimpulan yang paling tepat adalah ...`;
    correct = `Semua ${groupA} wajib ${propC}.`;
    distractors = [
      `Semua pihak yang ${propC} pasti adalah ${groupA}.`,
      `Sebagian ${groupA} tidak perlu ${propC}.`,
      `Semua ${groupB} adalah ${groupA}.`,
      `Hanya ${groupA} yang wajib ${propC}.`
    ];
    explanation = `Berdasarkan silogisme kategoris valid (Barbara: Semua A = B, Semua B = C), maka simpulan yang pasti benar adalah Semua A = C, yaitu semua ${groupA} wajib ${propC}.`;
  } else if (rule === 1) {
    // Modus Tollens: If P then Q. Not Q. => Not P.
    stem = `Premis 1: Jika ${actor} termasuk ${groupB}, maka ${actor} wajib ${propC}.\nPremis 2: Ternyata ${actor} tidak ${propC}.\nKesimpulan yang valid adalah ...`;
    correct = `${actor} bukan termasuk ${groupB}.`;
    distractors = [
      `${actor} adalah ${groupB} yang mendapat pengecualian.`,
      `${actor} akan segera ${propC}.`,
      `Tidak ada ${groupB} yang ${propC}.`,
      `Tidak dapat ditarik kesimpulan apa pun.`
    ];
    explanation = `Berdasarkan Modus Tollens (P → Q dan ¬Q ⇒ ¬P), karena ${actor} tidak ${propC}, dapat dipastikan ${actor} bukan termasuk ${groupB}.`;
  } else if (rule === 2) {
    // Universal + Particular: All B are C. Some A are B. => Some A are C.
    stem = `Premis 1: Seluruh ${groupB} wajib ${propC}.\nPremis 2: Sebagian ${groupA} merupakan ${groupB}.\nKesimpulan yang sah adalah ...`;
    correct = `Sebagian ${groupA} wajib ${propC}.`;
    distractors = [
      `Semua ${groupA} wajib ${propC}.`,
      `Tidak ada ${groupA} yang wajib ${propC}.`,
      `Sebagian ${groupB} tidak wajib ${propC}.`,
      `Semua pihak yang ${propC} adalah ${groupA}.`
    ];
    explanation = `Dari premis universal (Semua B → C) dan premis partikular (Sebagian A = B), simpulan valid yang tidak melebihi premis adalah sebagian A wajib C.`;
  } else {
    // Disjunctive syllogism: Either P or Q. Not P. => Q.
    const altAction = ['mengikuti jadwal pengganti', 'mengajukan peninjauan ulang', 'melapor ke koordinator', 'menyelesaikan verifikasi lanjutan'][(tryoutNum + slotIdx) % 4];
    stem = `Premis 1: Setiap ${groupA} harus ${propC} atau ${altAction}.\nPremis 2: Hari ini ${actor} sebagai ${groupA} tidak ${propC}.\nSimpulan yang pasti benar adalah ...`;
    correct = `${actor} harus ${altAction}.`;
    distractors = [
      `${actor} tidak perlu melakukan keduanya.`,
      `${actor} bukan lagi ${groupA}.`,
      `${actor} akan ${propC} sekaligus ${altAction}.`,
      `Tidak ada kesimpulan yang sah.`
    ];
    explanation = `Berdasarkan silogisme disjungtif (P ∨ Q dan ¬P ⇒ Q), karena ${actor} tidak ${propC}, maka ${actor} harus ${altAction}.`;
  }

  const pos = (tryoutNum + slotIdx * 3) % 5;
  const arr = [...distractors];
  arr.splice(pos, 0, correct);
  return {
    id: qId,
    tryoutId: `tryout-${String(tryoutNum).padStart(2, '0')}`,
    number: num,
    category: 'TIU',
    officialCompetencyId: 'TIU_VERBAL_SILOGISME',
    officialCompetency: 'Silogisme',
    competencyGroup: 'Verbal',
    competencyIndicator: 'Penarikan kesimpulan valid',
    questionType: 'multiple_choice',
    difficulty,
    sourceBasis: 'derived_practice',
    question: { text: stem, images: [] },
    options: OPTS.map((id, i) => ({ id, text: arr[i], images: [] })),
    correctAnswer: OPTS[pos],
    explanation,
    weight: 5
  };
}

const INDUKTIF_SCENARIOS = [
  { metric: 'waktu tunggu loket', unit: 'menit', vals: [28, 25, 22, 19], trend: 'turun', reason: 'penerapan antrean daring' },
  { metric: 'jumlah pengaduan terselesaikan', unit: 'laporan', vals: [42, 49, 56, 63], trend: 'naik', reason: 'penambahan petugas tindak lanjut' },
  { metric: 'persentase dokumen terdigitalisasi', unit: '%', vals: [35, 45, 55, 65], trend: 'naik', reason: 'program pemindaian arsip rutin' },
  { metric: 'tingkat kesalahan input berkas', unit: '%', vals: [12, 10, 8, 6], trend: 'turun', reason: 'validasi otomatis pada formulir' },
  { metric: 'rata-rata kunjungan perpustakaan daerah', unit: 'orang/hari', vals: [110, 125, 140, 155], trend: 'naik', reason: 'perluasan jam baca sore' },
  { metric: 'jumlah desa terhubung jaringan internet', unit: 'desa', vals: [18, 24, 30, 36], trend: 'naik', reason: 'pembangunan menara pemancar bertahap' },
  { metric: 'biaya pemakaian kertas kantor', unit: 'rim/bulan', vals: [80, 72, 64, 56], trend: 'turun', reason: 'kebijakan persuratan elektronik' },
  { metric: 'jumlah peserta pelatihan literasi digital', unit: 'peserta', vals: [60, 75, 90, 105], trend: 'naik', reason: 'pembukaan kelas akhir pekan' },
  { metric: 'rasio keterlambatan pengiriman logistik', unit: '%', vals: [18, 15, 12, 9], trend: 'turun', reason: 'penjadwalan rute terpadu' }
];

function makeInduktif(tryoutNum, slotIdx, difficulty, qId, num) {
  const sc = INDUKTIF_SCENARIOS[(tryoutNum * 2 + slotIdx * 3) % INDUKTIF_SCENARIOS.length];
  const step = Math.abs(sc.vals[1] - sc.vals[0]);
  const offset = (tryoutNum % 5) * (sc.trend === 'naik' ? 1 : -1) + slotIdx;
  const v = sc.vals.map((x) => Math.max(2, x + offset));
  const nextVal = sc.trend === 'naik' ? v[3] + step : Math.max(0, v[3] - step);
  const periods = ['Triwulan I', 'Triwulan II', 'Triwulan III', 'Triwulan IV'];

  const table = {
    headers: ['Periode', `Data (${sc.unit})`],
    rows: periods.map((p, i) => [p, String(v[i])])
  };
  const stem = `Berdasarkan tren data ${sc.metric} selama empat triwulan berikut setelah ${sc.reason}, prediksi dan generalisasi yang paling wajar untuk Triwulan I tahun berikutnya adalah ...`;
  const correct = `Diperkirakan menjadi sekitar ${nextVal} ${sc.unit} dengan kecenderungan ${sc.trend} secara konsisten.`;
  const distractors = [
    `Diperkirakan melonjak drastis menjadi ${nextVal + step * 4} ${sc.unit} tanpa faktor tambahan.`,
    `Data tidak memiliki pola sama sekali sehingga pasti kembali ke ${v[0]} ${sc.unit}.`,
    `Kecenderungan berbalik total karena perubahan sebesar ${step} ${sc.unit} tidak bermakna.`,
    `Angka pasti bertahan di ${v[3]} ${sc.unit} untuk seluruh tahun mendatang.`
  ];
  const pos = (tryoutNum * 2 + slotIdx) % 5;
  const arr = [...distractors];
  arr.splice(pos, 0, correct);
  return {
    id: qId,
    tryoutId: `tryout-${String(tryoutNum).padStart(2, '0')}`,
    number: num,
    category: 'TIU',
    officialCompetencyId: 'TIU_VERBAL_INDUKTIF',
    officialCompetency: 'Penalaran Induktif',
    competencyGroup: 'Verbal',
    competencyIndicator: 'Generalisasi dan prediksi yang wajar',
    questionType: 'multiple_choice',
    difficulty,
    sourceBasis: 'derived_practice',
    question: { text: stem, images: [], table },
    options: OPTS.map((id, i) => ({ id, text: arr[i], images: [] })),
    correctAnswer: OPTS[pos],
    explanation: `Setiap triwulan terjadi perubahan konstan sebesar ${sc.trend === 'naik' ? '+' : '−'}${step} ${sc.unit} (${v.join(' → ')}). Generalisasi induktif yang paling wajar memprediksi nilai berikutnya berada di sekitar ${nextVal} ${sc.unit}.`,
    weight: 5
  };
}

function makeAnalitis(tryoutNum, slotIdx, difficulty, qId, num) {
  // Deterministic 5-person ordering puzzle with UNIQUE order: order[0]..order[4]
  const pool = [
    ['Andi', 'Budi', 'Citra', 'Dina', 'Eka'],
    ['Fajar', 'Gita', 'Hadi', 'Indra', 'Jihan'],
    ['Kartika', 'Lukman', 'Mira', 'Naufal', 'Olivia'],
    ['Putra', 'Qori', 'Rama', 'Sari', 'Tari'],
    ['Umar', 'Vina', 'Wahyu', 'Yani', 'Zaki']
  ];
  const names = [...pool[(tryoutNum + slotIdx) % pool.length]];
  // Rotate deterministically to vary order across tryouts
  const rot = (tryoutNum * 3 + slotIdx * 2) % 5;
  const order = names.map((_, i) => names[(i + rot) % 5]); // index 0 = pertama/tertinggi, 4 = terakhir/terendah

  const contexts = [
    { item: 'jadwal presentasi', posLabel: ['pertama', 'kedua', 'ketiga', 'keempat', 'kelima'], rel: 'sebelum' },
    { item: 'urutan duduk rapat', posLabel: ['kursi 1', 'kursi 2', 'kursi 3', 'kursi 4', 'kursi 5'], rel: 'di sebelah kiri' },
    { item: 'peringkat evaluasi kinerja', posLabel: ['peringkat 1', 'peringkat 2', 'peringkat 3', 'peringkat 4', 'peringkat 5'], rel: 'di atas' }
  ];
  const ctx = contexts[(tryoutNum + slotIdx) % contexts.length];

  // Uniquely determines exact order:
  // Clue 1: order[0] is first
  // Clue 2: order[1] directly before order[2]
  // Clue 3: order[3] before order[4]
  // Clue 4: order[2] before order[3]
  const askIdx = [1, 2, 3][(tryoutNum + slotIdx) % 3];
  const stem = `Lima pegawai (${names.join(', ')}) disusun dalam ${ctx.item} dengan syarat:\n1. ${order[0]} menempati posisi ${ctx.posLabel[0]}.\n2. ${order[1]} berada tepat ${ctx.rel} ${order[2]}.\n3. ${order[2]} berada ${ctx.rel} ${order[3]}.\n4. ${order[3]} berada ${ctx.rel} ${order[4]}.\nBerdasarkan informasi tersebut, siapa yang menempati posisi ${ctx.posLabel[askIdx]}?`;
  const correct = order[askIdx];
  const distractors = order.filter((_, i) => i !== askIdx);
  const pos = (tryoutNum + slotIdx * 4) % 5;
  const arr = [...distractors];
  arr.splice(pos, 0, correct);

  return {
    id: qId,
    tryoutId: `tryout-${String(tryoutNum).padStart(2, '0')}`,
    number: num,
    category: 'TIU',
    officialCompetencyId: 'TIU_VERBAL_ANALITIS',
    officialCompetency: 'Analitis',
    competencyGroup: 'Verbal',
    competencyIndicator: 'Mengevaluasi syarat dan batasan',
    questionType: 'multiple_choice',
    difficulty,
    sourceBasis: 'derived_practice',
    question: { text: stem, images: [] },
    options: OPTS.map((id, i) => ({ id, text: arr[i], images: [] })),
    correctAnswer: OPTS[pos],
    explanation: `Dengan memetakan seluruh batasan secara berurutan diperoleh satu susunan tunggal yang valid: ${order.map((n, i) => `${i + 1}. ${n}`).join(', ')}. Maka posisi ${ctx.posLabel[askIdx]} ditempati oleh ${correct}.`,
    weight: 5
  };
}

export function generateVerbalForTryout(tryoutNum, getDiff, startNumber) {
  const qs = [];
  let num = startNumber;
  for (let i = 0; i < 4; i++) {
    const qId = `TO${String(tryoutNum).padStart(2, '0')}-TIU-${String(num).padStart(3, '0')}`;
    qs.push(makeSilogisme(tryoutNum, i, getDiff(i, 4), qId, num++));
  }
  for (let i = 0; i < 3; i++) {
    const qId = `TO${String(tryoutNum).padStart(2, '0')}-TIU-${String(num).padStart(3, '0')}`;
    qs.push(makeInduktif(tryoutNum, i, getDiff(i, 3), qId, num++));
  }
  for (let i = 0; i < 3; i++) {
    const qId = `TO${String(tryoutNum).padStart(2, '0')}-TIU-${String(num).padStart(3, '0')}`;
    qs.push(makeAnalitis(tryoutNum, i, getDiff(i, 3), qId, num++));
  }
  return qs;
}
