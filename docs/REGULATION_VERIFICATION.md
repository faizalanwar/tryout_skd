# Verifikasi Regulasi & Kisi-Kisi SKD CPNS 2026

## Dasar Hukum
- **Keputusan Menteri PANRB Nomor 674 Tahun 2026** tentang Mekanisme Seleksi Pengadaan Pegawai Negeri Sipil (PNS) dan Nilai Ambang Batas Seleksi Kompetensi Dasar (SKD) Tahun Anggaran 2026 (ditetapkan 20 November 2026).

## Status Verifikasi Dokumen Primer
- URL primer: `https://data-jdih.menpan.go.id/dokumen/2026kepmenpanrb674.pdf`
- **Status akses langsung**: Tidak dapat diunduh langsung dari lingkungan build ini karena kegagalan resolusi DNS (`The remote name could not be resolved: 'data-jdih.menpan.go.id'`).
- **Metode verifikasi yang dilakukan**: Silang rujukan dari beberapa sumber publik sekunder (portal berita nasional, situs resmi berita KemenPANRB, ringkasan regulasi publik) yang mengutip langsung isi KepmenPANRB Nomor 674 Tahun 2026.
- **Konsekuensi arsitektur**: Seluruh parameter penilaian, jumlah soal, durasi, dan nilai ambang batas disimpan secara terpisah di `src/config/regulation.ts` dan dapat diperbarui tanpa mengubah komponen UI. Aplikasi secara eksplisit mencantumkan status verifikasi ini di halaman Pengaturan.

## Ringkasan Ketentuan SKD CPNS 2026

### Komposisi & Durasi
| Subtes | Jumlah Soal | Benar | Salah/Kosong | Skor Maks | Durasi |
|---|---:|---:|---:|---:|---:|
| TWK | 30 | 5 | 0 | 150 | 100 menit (umum) |
| TIU | 35 | 5 | 0 | 175 | 130 menit (disabilitas sensorik netra) |
| TKP | 45 | 1–5 | 0 | 225 | — |
| **Total** | **110** | — | — | **550** | **100 menit** |

### Nilai Ambang Batas (Passing Grade)
| Jalur Kebutuhan | TWK | TIU | TKP | Kumulatif |
|---|---:|---:|---:|---:|
| Umum | ≥ 65 | ≥ 80 | ≥ 166 | (≥ 311 implisit) |
| Cum Laude / Dengan Pujian | — | ≥ 85 | — | ≥ 311 |
| Diaspora | — | ≥ 85 | — | ≥ 311 |
| Penyandang Disabilitas | — | ≥ 60 | — | ≥ 286 |
| Putra/Putri Papua | — | ≥ 60 | — | ≥ 286 |

### Pembaruan Kisi-Kisi Utama 2026
1. **TWK (30 soal)**:
   - Nasionalisme
   - Integritas
   - Bela Negara
   - Empat Konsensus Kebangsaan (Pancasila, UUD NRI 1945, NKRI, Bhinneka Tunggal Ika)
   - Bahasa Indonesia
2. **TIU (35 soal)**:
   - Verbal: Silogisme, **Penalaran Induktif** (pengganti analogi kata), Penalaran Analitis
   - Numerik: Berhitung, Deret Angka, Perbandingan Kuantitatif (2–3 data), Soal Cerita
   - Figural: Analogi Gambar, Serial Gambar, **Penalaran Matriks** (pengganti ketidaksamaan gambar)
3. **TKP (45 soal)**:
   - Pelayanan Publik
   - Jejaring Kerja
   - Sosial Budaya
   - **Adaptasi terhadap Perkembangan Teknologi Informasi dan Komunikasi (TIK)**
   - Profesionalisme
   - Anti Radikalisme

## Catatan Penting
- Seluruh butir soal dalam aplikasi ini adalah **soal latihan orisinal (`derived_practice`)**, **bukan** soal asli BKN dan **tidak** disalin dari bank soal berbayar.
- Karakteristik penyajian soal dan gaya pembahasan mengacu pada pola umum persiapan SKD CPNS publik (analitis kasus TWK/TKP, langkah terstruktur & jalan pintas numerik, teknik eliminasi opsi, serta pola penalaran logis & visual).
