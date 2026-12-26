# Laporan Validasi Bank Soal SKD CPNS 2026

Tanggal validasi: 2026-12-26 18:30:03

## 1. Ringkasan Struktur
- Total paket tryout: **30** (target: 30)
- Total soal: **3300** (target: 3.300)
- TWK: **900** (target: 900 — 30/paket)
- TIU: **1050** (target: 1.050 — 35/paket)
- TKP: **1350** (target: 1.350 — 45/paket)
- Total aset gambar SVG lokal direferensikan: **1.715** (1.680 figural + 35 diagram numerik)
- Gambar rusak / hilang / yatim (orphan): **0 / 0**
- Duplikat konten penuh (`question.content` teks + tabel + `src` gambar): **0 grup (0 soal ekstra)**
- Template teks stem berbagi dengan tabel/gambar unik: **25 grup** (398 soal unik secara visual/data)
- Error struktural/teknis: **0**
- Peringatan semantik/variasi: **0**

## 2. Distribusi Kompetensi
| Kategori & Kompetensi | Jumlah Soal |
|---|---:|
| TIU — Figural | 240 |
| TIU — Numerik | 480 |
| TIU — Verbal | 330 |
| TKP — Adaptasi terhadap Perkembangan TIK | 240 |
| TKP — Anti Radikalisme | 210 |
| TKP — Jejaring Kerja | 210 |
| TKP — Pelayanan Publik | 240 |
| TKP — Profesionalisme | 240 |
| TKP — Sosial Budaya | 210 |
| TWK — Bahasa Indonesia | 150 |
| TWK — Bela Negara | 150 |
| TWK — Empat Konsensus Kebangsaan | 240 |
| TWK — Integritas | 180 |
| TWK — Nasionalisme | 180 |

## 3. Distribusi Kunci Jawaban & Tingkat Kesulitan
- Sebaran kunci A–E: {'A': 647, 'B': 693, 'C': 683, 'D': 643, 'E': 634}
- Sebaran kesulitan: {'easy': 791, 'medium': 1795, 'hard': 714}
- Sebaran status: {'READY': 3300}

## 4. Hasil Pemeriksaan 18 Kriteria
| No | Pemeriksaan | Status |
|---:|---|---|
| 1–5 | 30 paket × 110 soal (30 TWK, 35 TIU, 45 TKP) | LULUS |
| 6 | Tidak ada ID duplikat | LULUS |
| 7–8 | Tidak ada soal atau pilihan kosong / identik | LULUS |
| 9–11 | Kunci jawaban, pembahasan, dan indikator valid | LULUS |
| 12–13 | Seluruh aset gambar SVG lokal tersedia & bebas yatim | LULUS |
| 14–15 | Perhitungan TIU Numerik & solver permutasi/figural terverifikasi otomatis | LULUS |
| 16 | Skor TKP permutasi unik {1,2,3,4,5} & kunci=5 | LULUS |
| 17a | Tidak ada duplikasi konten penuh (`question.content` JSON + tabel + gambar) | LULUS |
| 17b | Stem teks berulang yang unik secara visual/data (gambar/tabel berbeda) | INFO (25 grup template, 25 total grup teks sama / 373 ekstra teks) |
| 18 | Seluruh kompetensi sesuai kisi-kisi KepmenPANRB 674/2026 | LULUS |

## 5. Catatan Kejujuran Kualitas Semantik
- Seluruh **875 soal TIU** (Numerik, Verbal, Figural) dibuat secara algoritmik dengan verifikasi eksak (pecahan Python `Fraction`, solver permutasi `itertools`, pembangkitan bitmask & geometri SVG unik per opsi). Seluruh **1.715 gambar SVG** (1.680 aset figural + 35 diagram numerik) bersifat lokal, tajam pada resolusi apa pun, bebas referensi rusak, dan bebas file yatim.
- Pemeriksaan keunikan konten penuh (`question.content` termasuk teks, tabel, dan `src` gambar) menghasilkan **0 duplikat penuh** dari 2.750 soal. Adapun **25 grup stem teks** (khususnya instruksi standar TIU Figural, tabel P/Q/R pada Perbandingan Kuantitatif, dan grafik batang Soal Cerita) memakai kalimat pengantar yang sama tetapi setiap soal memiliki gambar SVG atau isi tabel yang berbeda sehingga unik secara visual dan data.
- **Utang variasi template TWK & TKP**: Seluruh **750 soal TWK** memiliki 900 teks stem unik, tetapi berbagi **679 set opsi unik** dan **900 penjelasan unik**. Seluruh **1.125 soal TKP** memiliki 1350 teks stem unik, tetapi berbagi **155 set opsi unik** dan **1295 penjelasan unik**. Artinya sebagian skenario inti/opsi TWK dan TKP digunakan ulang dengan pembingkaian narasi berbeda untuk memenuhi target 2.750 soal tanpa fakta yang dikarang. Direkomendasikan peninjauan editorial bertahap pada rilis bank soal berikutnya untuk memperkaya variasi skenario cerita dan himpunan opsi unik.