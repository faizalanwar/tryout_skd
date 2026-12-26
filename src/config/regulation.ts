export interface CategoryRule {
  code: 'TWK' | 'TIU' | 'TKP';
  label: string;
  questionCount: number;
  maxScore: number;
  correctScore?: number;
  wrongScore: number;
  unansweredScore: number;
  minOptionScore?: number;
  maxOptionScore?: number;
  isGradedScale: boolean;
}

export interface PassingTrack {
  id: 'umum' | 'cumlaude' | 'diaspora' | 'disabilitas' | 'papua';
  label: string;
  description: string;
  durationMinutes: number;
  twkMin: number | null;
  tiuMin: number | null;
  tkpMin: number | null;
  totalMin: number | null;
}

export interface RegulationConfig {
  version: string;
  regulationName: string;
  sourceUrl: string;
  enactedDate: string;
  verificationStatus: 'primary_pdf' | 'secondary_public_sources';
  verificationNote: string;
  totalQuestions: number;
  totalMaxScore: number;
  defaultDurationMinutes: number;
  categories: Record<'TWK' | 'TIU' | 'TKP', CategoryRule>;
  tracks: PassingTrack[];
}

export const ACTIVE_REGULATION: RegulationConfig = {
  version: '2026.1',
  regulationName: 'Keputusan Menteri PANRB Nomor 674 Tahun 2026',
  sourceUrl: 'https://data-jdih.menpan.go.id/dokumen/2026kepmenpanrb674.pdf',
  enactedDate: '2026-11-20',
  verificationStatus: 'secondary_public_sources',
  verificationNote:
    'Dokumen PDF resmi di data-jdih.menpan.go.id tidak dapat dijangkau langsung dari lingkungan build (DNS gagal). Parameter diverifikasi silang dari sumber publik sekunder yang mengutip KepmenPANRB No. 674 Tahun 2026 dan dapat diperbarui melalui konfigurasi.',
  totalQuestions: 110,
  totalMaxScore: 550,
  defaultDurationMinutes: 100,
  categories: {
    TWK: {
      code: 'TWK',
      label: 'Tes Wawasan Kebangsaan',
      questionCount: 30,
      maxScore: 150,
      correctScore: 5,
      wrongScore: 0,
      unansweredScore: 0,
      isGradedScale: false,
    },
    TIU: {
      code: 'TIU',
      label: 'Tes Intelegensia Umum',
      questionCount: 35,
      maxScore: 175,
      correctScore: 5,
      wrongScore: 0,
      unansweredScore: 0,
      isGradedScale: false,
    },
    TKP: {
      code: 'TKP',
      label: 'Tes Karakteristik Pribadi',
      questionCount: 45,
      maxScore: 225,
      wrongScore: 0,
      unansweredScore: 0,
      minOptionScore: 1,
      maxOptionScore: 5,
      isGradedScale: true,
    },
  },
  tracks: [
    {
      id: 'umum',
      label: 'Kebutuhan Umum',
      description: 'TWK ≥ 65, TIU ≥ 80, TKP ≥ 166',
      durationMinutes: 100,
      twkMin: 65,
      tiuMin: 80,
      tkpMin: 166,
      totalMin: null,
    },
    {
      id: 'cumlaude',
      label: 'Cum Laude (Dengan Pujian)',
      description: 'Kumulatif ≥ 311, TIU ≥ 85',
      durationMinutes: 100,
      twkMin: null,
      tiuMin: 85,
      tkpMin: null,
      totalMin: 311,
    },
    {
      id: 'diaspora',
      label: 'Diaspora',
      description: 'Kumulatif ≥ 311, TIU ≥ 85',
      durationMinutes: 100,
      twkMin: null,
      tiuMin: 85,
      tkpMin: null,
      totalMin: 311,
    },
    {
      id: 'disabilitas',
      label: 'Penyandang Disabilitas',
      description: 'Kumulatif ≥ 286, TIU ≥ 60 (130 menit untuk netra)',
      durationMinutes: 130,
      twkMin: null,
      tiuMin: 60,
      tkpMin: null,
      totalMin: 286,
    },
    {
      id: 'papua',
      label: 'Putra/Putri Papua',
      description: 'Kumulatif ≥ 286, TIU ≥ 60',
      durationMinutes: 100,
      twkMin: null,
      tiuMin: 60,
      tkpMin: null,
      totalMin: 286,
    },
  ],
};

export function getPassingTrack(trackId?: string): PassingTrack {
  return (
    ACTIVE_REGULATION.tracks.find((t) => t.id === trackId) ||
    ACTIVE_REGULATION.tracks[0]
  );
}

export const COMPETENCY_TAXONOMY: Record<'TWK' | 'TIU' | 'TKP', { name: string; subcompetencies: string[] }[]> = {
  TWK: [
    {
      name: 'Nasionalisme',
      subcompetencies: [
        'Cinta tanah air dan produk dalam negeri',
        'Kesadaran berbangsa dan bernegara',
        'Persatuan dan pengutamaan kepentingan bangsa',
        'Nasionalisme dalam pelayanan publik',
        'Wawasan kebangsaan menghadapi tantangan global',
      ],
    },
    {
      name: 'Integritas',
      subcompetencies: [
        'Kejujuran dan konsistensi sikap-tindakan',
        'Anti korupsi dan penolakan gratifikasi',
        'Tanggung jawab dan akuntabilitas ASN',
        'Netralitas dan kepatuhan kode etik ASN',
        'Konflik kepentingan dan keteguhan moral',
      ],
    },
    {
      name: 'Bela Negara',
      subcompetencies: [
        'Nilai dasar bela negara',
        'Kesadaran hukum dan ketahanan nasional',
        'Peran ASN menghadapi ancaman non-militer',
        'Mitigasi hoaks dan polarisasi digital',
        'Kesiapsiagaan dan pengabdian sesuai profesi',
      ],
    },
    {
      name: 'Empat Konsensus Kebangsaan',
      subcompetencies: [
        'Pancasila',
        'UUD Negara Republik Indonesia Tahun 1945',
        'NKRI',
        'Bhinneka Tunggal Ika',
      ],
    },
    {
      name: 'Bahasa Indonesia',
      subcompetencies: [
        'Ide pokok dan kesimpulan paragraf',
        'Kalimat efektif dan ejaan baku (EYD V)',
        'Makna kata, istilah baku, dan kohesi-koherensi',
        'Evaluasi informasi dan ragam bahasa dinas',
      ],
    },
  ],
  TIU: [
    {
      name: 'Verbal',
      subcompetencies: [
        'Silogisme',
        'Penalaran Induktif',
        'Penalaran Analitis',
      ],
    },
    {
      name: 'Numerik',
      subcompetencies: [
        'Berhitung',
        'Deret Angka',
        'Perbandingan Kuantitatif',
        'Soal Cerita',
      ],
    },
    {
      name: 'Figural',
      subcompetencies: [
        'Analogi Gambar',
        'Serial Gambar',
        'Penalaran Matriks',
      ],
    },
  ],
  TKP: [
    {
      name: 'Pelayanan Publik',
      subcompetencies: [
        'Responsivitas dan empati layanan',
        'Transparansi, adil, dan tanpa diskriminasi',
        'Penanganan keluhan dan standar pelayanan',
      ],
    },
    {
      name: 'Jejaring Kerja',
      subcompetencies: [
        'Kolaborasi lintas unit dan instansi',
        'Membangun kepercayaan dan komunikasi efektif',
        'Sinergi menyelesaikan hambatan bersama',
      ],
    },
    {
      name: 'Sosial Budaya',
      subcompetencies: [
        'Toleransi dan adaptasi keberagaman',
        'Menghormati adat, norma, dan inklusivitas',
        'Meredam konflik sosial secara konstruktif',
      ],
    },
    {
      name: 'Adaptasi terhadap Perkembangan TIK',
      subcompetencies: [
        'Pemanfaatan teknologi untuk efisiensi kerja',
        'Keamanan siber, etika digital, dan perlindungan data',
        'Pembelajaran mandiri terhadap sistem baru',
      ],
    },
    {
      name: 'Profesionalisme',
      subcompetencies: [
        'Disiplin, target kinerja, dan prioritas tugas',
        'Pengambilan keputusan objektif dan akuntabel',
        'Pengembangan kompetensi dan ketangguhan kerja',
      ],
    },
    {
      name: 'Anti Radikalisme',
      subcompetencies: [
        'Deteksi dini dan penolakan paham ekstremisme',
        'Menjaga netralitas dan moderasi di lingkungan kerja',
        'Pelaporan dan pencegahan penyebaran ujaran kebencian',
      ],
    },
  ],
};
