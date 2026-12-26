"""Patch 28 gap questions (15 TIU Numerik, 8 TWK UUD 1945, 5 TKP Profesionalisme) while preserving IDs and exact quotas."""
import json
from fractions import Fraction
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"

def txt(s): return [{"type": "text", "value": s}]
def opts(pairs): return [{"id": k, "content": txt(v)} for k, v in pairs]
def check_eq(label, got, exp):
    assert got == exp, f"Math mismatch {label}: got {got}, expected {exp}"

# Math verification
check_eq("BH-095", Fraction(64) * 25, Fraction(1600))
check_eq("BH-096", Fraction(48) * 125, Fraction(6000))
check_eq("BH-097", Fraction(18) * 35, Fraction(630))
check_eq("BH-098", round(float(Fraction(199, 100) * 498)), 991)
check_eq("BH-099", round(float(Fraction(248, 1000) * 796)), 197)
check_eq("BH-100", round(float(Fraction(1204) / Fraction(29, 10))), 415)
check_eq("SC-018", Fraction(120) / (Fraction(60, 40) + Fraction(60, 60)), Fraction(48))
check_eq("SC-019", Fraction(180) / (Fraction(90, 45) + Fraction(90, 90)), Fraction(60))
check_eq("SC-020", Fraction(120) / (Fraction(60, 30) + Fraction(60, 60)), Fraction(40))
check_eq("SC-033", int(Fraction(12 * 20, 15)) - 12, 4)
check_eq("SC-034", int(Fraction(15 * 18, 15)) - 15, 3)
check_eq("SC-035", int(Fraction(16 * 20, 16)) - 16, 4)
check_eq("SC-038", Fraction(5, 12) * 96, Fraction(40))
check_eq("SC-039", Fraction(7, 10) * 150, Fraction(105))
check_eq("SC-040", Fraction(4, 9) * 108, Fraction(48))

tiu_patches = {
    "TIU-NUM-BH-095": {
        "difficulty": "easy",
        "indicator": "Menggunakan trik perkalian cepat × 25 (bagi 4 lalu kali 100)",
        "question": {"type": "text", "content": txt("Dengan menghitung cepat, nilai dari 64 × 25 adalah ....")},
        "options": opts([("A", "1.400"), ("B", "1.500"), ("C", "1.600"), ("D", "1.640"), ("E", "1.800")]),
        "correct_answer": "C",
        "explanation": {"content": txt("Gunakan sifat 25 = 100 ÷ 4. Maka 64 × 25 = (64 ÷ 4) × 100 = 16 × 100 = 1.600."), "key_concept": "Trik perkalian cepat × 25", "tip": "Untuk mengalikan bilangan dengan 25, bagi 4 terlebih dahulu lalu tambahkan dua nol."},
    },
    "TIU-NUM-BH-096": {
        "difficulty": "medium",
        "indicator": "Menggunakan trik perkalian cepat × 125 (bagi 8 lalu kali 1.000)",
        "question": {"type": "text", "content": txt("Hasil hitung cepat dari 48 × 125 adalah ....")},
        "options": opts([("A", "4.800"), ("B", "5.600"), ("C", "5.800"), ("D", "6.000"), ("E", "6.400")]),
        "correct_answer": "D",
        "explanation": {"content": txt("Karena 125 = 1.000 ÷ 8, maka 48 × 125 = (48 ÷ 8) × 1.000 = 6 × 1.000 = 6.000."), "key_concept": "Trik perkalian cepat × 125", "tip": "Ubah 125 menjadi 1.000/8 agar hitungan selesai dalam 3 detik tanpa susun ke bawah."},
    },
    "TIU-NUM-BH-097": {
        "difficulty": "medium",
        "indicator": "Menggunakan trik bagi 2 dan kali 2 pada perkalian bilangan genap × kelipatan 5",
        "question": {"type": "text", "content": txt("Dengan trik bagi 2 lalu kali 2, hasil dari 18 × 35 adalah ....")},
        "options": opts([("A", "560"), ("B", "595"), ("C", "610"), ("D", "630"), ("E", "665")]),
        "correct_answer": "D",
        "explanation": {"content": txt("Bagi faktor pertama dengan 2 dan kalikan faktor kedua dengan 2: 18 × 35 = (18 ÷ 2) × (35 × 2) = 9 × 70 = 630."), "key_concept": "Trik perkalian cepat kali 2 dan bagi 2", "tip": "Saat bilangan genap bertemu bilangan berakhiran 5, pindahkan faktor 2 agar muncul kelipatan 10."},
    },
    "TIU-NUM-BH-098": {
        "difficulty": "easy",
        "indicator": "Memperkirakan hasil perkalian desimal menggunakan pembulatan cepat",
        "question": {"type": "text", "content": txt("Nilai estimasi yang paling mendekati hasil dari 1,99 × 498 adalah ....")},
        "options": opts([("A", "890"), ("B", "940"), ("C", "990"), ("D", "1.050"), ("E", "1.100")]),
        "correct_answer": "C",
        "explanation": {"content": txt("Bulatkan 1,99 ≈ 2 dan 498 ≈ 500, sehingga estimasi ≈ 2 × 500 = 1.000. Nilai eksaknya 991,02, sehingga pilihan yang paling dekat adalah 990."), "key_concept": "Estimasi dan pembulatan cepat", "tip": "Ketika opsi terpaut jauh, bulatkan ke angka bulat terdekat sebelum menghitung."},
    },
    "TIU-NUM-BH-099": {
        "difficulty": "medium",
        "indicator": "Memperkirakan nilai persentase mendekati pecahan istimewa",
        "question": {"type": "text", "content": txt("Nilai yang paling mendekati 24,8% dari 796 adalah ....")},
        "options": opts([("A", "158"), ("B", "178"), ("C", "198"), ("D", "218"), ("E", "248")]),
        "correct_answer": "C",
        "explanation": {"content": txt("Gunakan estimasi: 24,8% ≈ 25% = 1/4 dan 796 ≈ 800. Maka 1/4 × 800 = 200. Nilai eksaknya 197,408, sehingga paling dekat dengan 198."), "key_concept": "Estimasi persen dengan pecahan istimewa", "tip": "Hafalkan pasangan persen istimewa (25% = 1/4, 20% = 1/5, 12,5% = 1/8) untuk estimasi kilat."},
    },
    "TIU-NUM-BH-100": {
        "difficulty": "medium",
        "indicator": "Memperkirakan hasil pembagian bilangan desimal menggunakan pembulatan",
        "question": {"type": "text", "content": txt("Nilai estimasi yang paling dekat dengan hasil 1.204 ÷ 2,9 adalah ....")},
        "options": opts([("A", "360"), ("B", "385"), ("C", "415"), ("D", "445"), ("E", "480")]),
        "correct_answer": "C",
        "explanation": {"content": txt("Bulatkan 1.204 ≈ 1.200 dan 2,9 ≈ 3, maka estimasi awal = 1.200 ÷ 3 = 400. Karena pembagi asli sedikit lebih kecil dari 3, hasil asli sedikit di atas 400 (eksak: 415,17), sehingga paling dekat dengan 415."), "key_concept": "Estimasi arah pembulatan pada pembagian", "tip": "Jika pembagi dibulatkan ke atas, hasil eksak selalu sedikit lebih besar dari hasil estimasi."},
    },
    "TIU-NUM-SC-018": {
        "difficulty": "medium",
        "indicator": "Menghitung kecepatan rata-rata perjalanan pulang-pergi menggunakan total jarak dibagi total waktu",
        "question": {"type": "text", "content": txt("Sebuah kurir menempuh perjalanan pergi dari Kota A ke Kota B sejauh 60 km dengan kecepatan 40 km/jam, lalu pulang melalui rute yang sama dengan kecepatan 60 km/jam. Kecepatan rata-rata seluruh perjalanan adalah ....")},
        "options": opts([("A", "45 km/jam"), ("B", "48 km/jam"), ("C", "50 km/jam"), ("D", "52 km/jam"), ("E", "54 km/jam")]),
        "correct_answer": "B",
        "explanation": {"content": txt("Jangan langsung merata-ratakan 40 dan 60. Waktu pergi = 60 ÷ 40 = 1,5 jam. Waktu pulang = 60 ÷ 60 = 1 jam. Total jarak = 120 km, total waktu = 2,5 jam. Kecepatan rata-rata = 120 ÷ 2,5 = 48 km/jam."), "key_concept": "Kecepatan rata-rata (total jarak ÷ total waktu)", "tip": "Untuk jarak pergi-pulang sama, pakai rumus cepat v̄ = 2·v₁·v₂ ÷ (v₁ + v₂)."},
    },
    "TIU-NUM-SC-019": {
        "difficulty": "medium",
        "indicator": "Menghitung kecepatan rata-rata dengan perbedaan kecepatan pergi dan pulang",
        "question": {"type": "text", "content": txt("Armada distribusi berangkat dari gudang ke cabang sejauh 90 km dengan kecepatan 45 km/jam dan kembali sejauh 90 km dengan kecepatan 90 km/jam. Kecepatan rata-rata armada tersebut adalah ....")},
        "options": opts([("A", "55 km/jam"), ("B", "60 km/jam"), ("C", "65 km/jam"), ("D", "67,5 km/jam"), ("E", "70 km/jam")]),
        "correct_answer": "B",
        "explanation": {"content": txt("Waktu berangkat = 90 ÷ 45 = 2 jam. Waktu kembali = 90 ÷ 90 = 1 jam. Total jarak = 180 km, total waktu = 3 jam. Kecepatan rata-rata = 180 ÷ 3 = 60 km/jam."), "key_concept": "Kecepatan rata-rata (rata-rata harmonik)", "tip": "Opsi 67,5 km/jam adalah jebakan rata-rata aritmetika; kecepatan rata-rata selalu lebih dekat ke kecepatan yang lebih lambat."},
    },
    "TIU-NUM-SC-020": {
        "difficulty": "hard",
        "indicator": "Menghitung kecepatan rata-rata pada perjalanan pergi-pulang tanpa terkecoh rata-rata biasa",
        "question": {"type": "text", "content": txt("Dina berkendara dari rumah ke kantor dinas sejauh 60 km dengan kecepatan 30 km/jam saat macet. Saat pulang lancar, ia berkendara dengan kecepatan 60 km/jam melalui jalan yang sama. Berapa kecepatan rata-rata perjalanan Dina?")},
        "options": opts([("A", "40 km/jam"), ("B", "42 km/jam"), ("C", "45 km/jam"), ("D", "48 km/jam"), ("E", "50 km/jam")]),
        "correct_answer": "A",
        "explanation": {"content": txt("Total jarak = 60 + 60 = 120 km. Waktu pergi = 60 ÷ 30 = 2 jam; waktu pulang = 60 ÷ 60 = 1 jam. Total waktu = 3 jam. Kecepatan rata-rata = 120 ÷ 3 = 40 km/jam."), "key_concept": "Kecepatan rata-rata = total jarak ÷ total waktu", "tip": "Cek cepat: 2 × 30 × 60 ÷ (30 + 60) = 3.600 ÷ 90 = 40 km/jam."},
    },
    "TIU-NUM-SC-033": {
        "difficulty": "hard",
        "indicator": "Menghitung tambahan pekerja akibat proyek terhenti di tengah jalan",
        "question": {"type": "text", "content": txt("Sebuah proyek renovasi dijadwalkan selesai oleh 12 pekerja dalam 30 hari. Setelah dikerjakan 10 hari, proyek terhenti selama 5 hari. Agar proyek selesai tepat waktu, berapa tambahan pekerja yang diperlukan?")},
        "options": opts([("A", "2 orang"), ("B", "3 orang"), ("C", "4 orang"), ("D", "5 orang"), ("E", "6 orang")]),
        "correct_answer": "C",
        "explanation": {"content": txt("Beban kerja tersisa setelah 10 hari = 12 × (30 − 10) = 240 hari-orang. Sisa waktu setelah terhenti 5 hari = 30 − 10 − 5 = 15 hari. Pekerja yang dibutuhkan = 240 ÷ 15 = 16 orang. Tambahan pekerja = 16 − 12 = 4 orang."), "key_concept": "Perbandingan berbalik nilai proyek terhenti", "tip": "Hati-hati: yang ditanyakan adalah tambahan pekerja (16 − 12 = 4), bukan total pekerja akhir (16)."},
    },
    "TIU-NUM-SC-034": {
        "difficulty": "hard",
        "indicator": "Menentukan jumlah pekerja tambahan untuk mengejar keterlambatan akibat libur proyek",
        "question": {"type": "text", "content": txt("Renovasi aula desa direncanakan selesai oleh 15 pekerja dalam 24 hari. Setelah bekerja 6 hari, pekerjaan dihentikan selama 3 hari karena cuaca ekstrem. Tambahan pekerja yang dibutuhkan agar selesai tepat jadwal adalah ....")},
        "options": opts([("A", "2 orang"), ("B", "3 orang"), ("C", "4 orang"), ("D", "5 orang"), ("E", "18 orang")]),
        "correct_answer": "B",
        "explanation": {"content": txt("Sisa beban kerja = 15 × (24 − 6) = 270 hari-orang. Sisa hari kerja = 24 − 6 − 3 = 15 hari. Total pekerja dibutuhkan = 270 ÷ 15 = 18 orang. Tambahan pekerja = 18 − 15 = 3 orang."), "key_concept": "Tambahan pekerja = pekerja baru − pekerja awal", "tip": "Opsi 18 orang adalah jebakan total pekerja akhir; baca ulang kata kunci 'tambahan'."},
    },
    "TIU-NUM-SC-035": {
        "difficulty": "hard",
        "indicator": "Menyelesaikan masalah proyek terhenti dengan metode hari-orang",
        "question": {"type": "text", "content": txt("Pekerjaan pengecatan gedung ditargetkan rampung dalam 25 hari oleh 16 pekerja. Setelah 5 hari berjalan, pekerjaan terhenti 4 hari. Berapa pekerja tambahan yang harus dikerahkan agar selesai tepat waktu?")},
        "options": opts([("A", "3 orang"), ("B", "4 orang"), ("C", "5 orang"), ("D", "6 orang"), ("E", "20 orang")]),
        "correct_answer": "B",
        "explanation": {"content": txt("Sisa beban kerja = 16 × (25 − 5) = 320 hari-orang. Sisa hari = 25 − 5 − 4 = 16 hari. Pekerja yang diperlukan = 320 ÷ 16 = 20 orang. Tambahan pekerja = 20 − 16 = 4 orang."), "key_concept": "Keseimbangan hari-orang pada proyek terhenti", "tip": "Trik cepat: tambahan = (pekerja awal × hari terhenti) ÷ sisa hari = (16 × 4) ÷ 16 = 4."},
    },
    "TIU-NUM-SC-038": {
        "difficulty": "easy",
        "indicator": "Menghitung nilai bagian berdasarkan perbandingan A : B dan jumlah total yang diketahui",
        "question": {"type": "text", "content": txt("Perbandingan jumlah berkas di meja A dan meja B adalah 5 : 7. Jika total berkas di kedua meja adalah 96 berkas, berapa banyak berkas di meja A?")},
        "options": opts([("A", "36 berkas"), ("B", "38 berkas"), ("C", "40 berkas"), ("D", "42 berkas"), ("E", "56 berkas")]),
        "correct_answer": "C",
        "explanation": {"content": txt("Total bagian rasio = 5 + 7 = 12 bagian. Nilai 1 bagian = 96 ÷ 12 = 8 berkas. Jumlah berkas di meja A = 5 × 8 = 40 berkas."), "key_concept": "Perbandingan dengan total diketahui", "tip": "Cek cepat: 40 + 56 = 96 dan 40 : 56 disederhanakan menjadi 5 : 7."},
    },
    "TIU-NUM-SC-039": {
        "difficulty": "easy",
        "indicator": "Menentukan nilai bagian terbesar dari suatu rasio dan jumlah total",
        "question": {"type": "text", "content": txt("Perbandingan peserta laki-laki dan perempuan dalam suatu seminar adalah 3 : 7. Apabila jumlah seluruh peserta 150 orang, berapa banyak peserta perempuan?")},
        "options": opts([("A", "45 orang"), ("B", "75 orang"), ("C", "90 orang"), ("D", "105 orang"), ("E", "120 orang")]),
        "correct_answer": "D",
        "explanation": {"content": txt("Total bagian = 3 + 7 = 10. Nilai 1 bagian = 150 ÷ 10 = 15 orang. Peserta perempuan = 7 × 15 = 105 orang."), "key_concept": "Rasio bagian terhadap total", "tip": "Pastikan indeks rasio cocok dengan pihak yang ditanyakan (perempuan = 7, bukan 3)."},
    },
    "TIU-NUM-SC-040": {
        "difficulty": "easy",
        "indicator": "Membagi anggaran berdasarkan perbandingan yang diketahui",
        "question": {"type": "text", "content": txt("Anggaran operasional sebesar Rp108 juta dibagi antara Unit X dan Unit Y dengan perbandingan 4 : 5. Berapa anggaran yang diterima Unit X?")},
        "options": opts([("A", "Rp42 juta"), ("B", "Rp45 juta"), ("C", "Rp48 juta"), ("D", "Rp54 juta"), ("E", "Rp60 juta")]),
        "correct_answer": "C",
        "explanation": {"content": txt("Jumlah rasio = 4 + 5 = 9 bagian. Nilai 1 bagian = 108 ÷ 9 = Rp12 juta. Bagian Unit X = 4 × 12 = Rp48 juta."), "key_concept": "Pembagian proporsional berdasarkan rasio", "tip": "Cek cepat: 48 + 60 = 108 juta."},
    },
}

twk_patches = {
    "TWK-EK-116": {
        "difficulty": "easy",
        "indicator": "Mengidentifikasi ketentuan Pasal 28 UUD NRI Tahun 1945 tentang kemerdekaan berserikat dan berkumpul",
        "question": {"type": "text", "content": txt("Kemerdekaan berserikat dan berkumpul, mengeluarkan pikiran dengan lisan dan tulisan dan sebagainya ditetapkan dengan undang-undang. Ketentuan tersebut merupakan bunyi dari ....")},
        "options": opts([("A", "Pasal 27 ayat (1) UUD 1945"), ("B", "Pasal 28 UUD 1945"), ("C", "Pasal 29 ayat (1) UUD 1945"), ("D", "Pasal 31 ayat (1) UUD 1945"), ("E", "Pasal 32 ayat (1) UUD 1945")]),
        "correct_answer": "B",
        "explanation": {"content": txt("Pasal 28 UUD NRI Tahun 1945 mengatur kemerdekaan berserikat dan berkumpul, serta mengeluarkan pikiran dengan lisan dan tulisan yang ditetapkan dengan undang-undang."), "key_concept": "Pasal 28 UUD NRI Tahun 1945", "tip": "Bedakan Pasal 28 (berserikat, berkumpul, berpendapat) dari rangkaian Pasal 28A–28J (hak asasi manusia hasil amandemen kedua)."},
        "reference_note": "UUD NRI Tahun 1945 — Pasal 28",
    },
    "TWK-EK-117": {
        "difficulty": "medium",
        "indicator": "Membedakan hak yang tidak dapat dikurangi (non-derogable rights) dalam Pasal 28I ayat (1) UUD 1945",
        "question": {"type": "text", "content": txt("Menurut Pasal 28I ayat (1) UUD NRI Tahun 1945, berikut ini yang merupakan hak asasi manusia yang tidak dapat dikurangi dalam keadaan apa pun (non-derogable rights) adalah ....")},
        "options": opts([("A", "Hak untuk memperoleh pekerjaan dan imbalan yang layak"), ("B", "Hak untuk membentuk keluarga dan melanjutkan keturunan"), ("C", "Hak untuk hidup, hak tidak disiksa, dan hak beragama"), ("D", "Hak atas jaminan sosial untuk pengembangan diri"), ("E", "Hak memilih pendidikan dan pengajaran sesuai minat")]),
        "correct_answer": "C",
        "explanation": {"content": txt("Pasal 28I ayat (1) menyebutkan 7 hak yang tidak dapat dikurangi dalam keadaan apa pun: hak untuk hidup, tidak disiksa, kemerdekaan pikiran dan hati nurani, beragama, tidak diperbudak, diakui sebagai pribadi di hadapan hukum, dan tidak dituntut atas dasar hukum yang berlaku surut."), "key_concept": "Non-derogable rights — Pasal 28I ayat (1)", "tip": "Hafalkan inti hak absolut: hidup, bebas siksa, hati nurani, beragama, bebas perbudakan, pribadi hukum, non-retroaktif."},
        "reference_note": "UUD NRI Tahun 1945 — Pasal 28I ayat (1)",
    },
    "TWK-EK-118": {
        "difficulty": "easy",
        "indicator": "Mengidentifikasi pokok pengaturan Pasal 29 UUD NRI Tahun 1945 tentang agama",
        "question": {"type": "text", "content": txt("Dalam susunan Pasal 29–34 UUD NRI Tahun 1945, dasar bahwa Negara berdasar atas Ketuhanan Yang Maha Esa dan menjamin kemerdekaan tiap-tiap penduduk untuk memeluk agama serta beribadat diatur pada ....")},
        "options": opts([("A", "Pasal 29 UUD 1945"), ("B", "Pasal 30 UUD 1945"), ("C", "Pasal 31 UUD 1945"), ("D", "Pasal 32 UUD 1945"), ("E", "Pasal 33 UUD 1945")]),
        "correct_answer": "A",
        "explanation": {"content": txt("Pasal 29 ayat (1) menegaskan Negara berdasar atas Ketuhanan Yang Maha Esa, sedangkan ayat (2) menjamin kemerdekaan tiap-tiap penduduk memeluk agamanya dan beribadat menurut agama dan kepercayaannya itu."), "key_concept": "Pasal 29 UUD NRI Tahun 1945 — Agama", "tip": "Urutan hafalan Pasal 29–34: Agama (29), Hankam (30), Pendidikan (31), Kebudayaan (32), Perekonomian (33), Kesejahteraan Sosial (34)."},
        "reference_note": "UUD NRI Tahun 1945 — Pasal 29",
    },
    "TWK-EK-119": {
        "difficulty": "medium",
        "indicator": "Mengidentifikasi peran komponen utama dan komponen pendukung pertahanan dalam Pasal 30 UUD 1945",
        "question": {"type": "text", "content": txt("Ketentuan UUD NRI Tahun 1945 bahwa usaha pertahanan dan keamanan negara dilaksanakan melalui sistem pertahanan dan keamanan rakyat semesta dengan rakyat sebagai kekuatan pendukung tercantum dalam ....")},
        "options": opts([("A", "Pasal 29 ayat (2) UUD 1945"), ("B", "Pasal 30 ayat (2) UUD 1945"), ("C", "Pasal 31 ayat (3) UUD 1945"), ("D", "Pasal 32 ayat (1) UUD 1945"), ("E", "Pasal 34 ayat (2) UUD 1945")]),
        "correct_answer": "B",
        "explanation": {"content": txt("Pasal 30 ayat (2) menegaskan sistem pertahanan dan keamanan rakyat semesta (Sishankamrata) dilaksanakan oleh TNI dan Kepolisian Negara RI sebagai kekuatan utama, serta rakyat sebagai kekuatan pendukung."), "key_concept": "Pasal 30 UUD NRI Tahun 1945 — Pertahanan & Keamanan", "tip": "Pasal 27 ayat (3) fokus bela negara warga secara umum; Pasal 30 fokus pertahanan-keamanan negara dan Sishankamrata."},
        "reference_note": "UUD NRI Tahun 1945 — Pasal 30 ayat (2)",
    },
    "TWK-EK-120": {
        "difficulty": "easy",
        "indicator": "Mengidentifikasi kewajiban alokasi anggaran pendidikan minimal 20% dalam Pasal 31 ayat (4) UUD 1945",
        "question": {"type": "text", "content": txt("Negara memprioritaskan anggaran pendidikan sekurang-kurangnya dua puluh persen dari APBN dan APBD untuk memenuhi kebutuhan penyelenggaraan pendidikan nasional. Ketentuan ini diatur dalam ....")},
        "options": opts([("A", "Pasal 30 ayat (1) UUD 1945"), ("B", "Pasal 31 ayat (2) UUD 1945"), ("C", "Pasal 31 ayat (4) UUD 1945"), ("D", "Pasal 32 ayat (2) UUD 1945"), ("E", "Pasal 33 ayat (4) UUD 1945")]),
        "correct_answer": "C",
        "explanation": {"content": txt("Pasal 31 ayat (4) UUD NRI Tahun 1945 mewajibkan prioritas anggaran pendidikan minimal 20% dari APBN dan APBD. Ayat (2) mengatur kewajiban mengikuti pendidikan dasar dan pembiayaannya oleh pemerintah."), "key_concept": "Pasal 31 UUD NRI Tahun 1945 — Pendidikan", "tip": "Pasal 31: ayat (1) hak pendidikan, ayat (2) wajib belajar dasar, ayat (3) sistem pendidikan nasional, ayat (4) anggaran minimal 20%."},
        "reference_note": "UUD NRI Tahun 1945 — Pasal 31 ayat (4)",
    },
    "TWK-EK-121": {
        "difficulty": "easy",
        "indicator": "Mengidentifikasi amanat pemajuan kebudayaan nasional dan pemeliharaan bahasa daerah pada Pasal 32 UUD 1945",
        "question": {"type": "text", "content": txt("Negara menghormati dan memelihara bahasa daerah sebagai kekayaan budaya nasional. Amanat konstitusional tersebut secara tegas dimuat dalam ....")},
        "options": opts([("A", "Pasal 30 ayat (5) UUD 1945"), ("B", "Pasal 31 ayat (5) UUD 1945"), ("C", "Pasal 32 ayat (2) UUD 1945"), ("D", "Pasal 33 ayat (2) UUD 1945"), ("E", "Pasal 34 ayat (3) UUD 1945")]),
        "correct_answer": "C",
        "explanation": {"content": txt("Pasal 32 ayat (1) mewajibkan negara memajukan kebudayaan nasional Indonesia di tengah peradaban dunia, sedangkan ayat (2) menjamin negara menghormati dan memelihara bahasa daerah sebagai kekayaan budaya nasional."), "key_concept": "Pasal 32 UUD NRI Tahun 1945 — Kebudayaan", "tip": "Pasal 32 = kebudayaan & bahasa daerah; jangan tertukar dengan Pasal 36 (bahasa negara ialah Bahasa Indonesia)."},
        "reference_note": "UUD NRI Tahun 1945 — Pasal 32 ayat (2)",
    },
    "TWK-EK-122": {
        "difficulty": "medium",
        "indicator": "Mengidentifikasi ayat dalam Pasal 33 UUD 1945 mengenai penguasaan cabang produksi penting",
        "question": {"type": "text", "content": txt("Cabang-cabang produksi yang penting bagi negara dan yang menguasai hajat hidup orang banyak dikuasai oleh negara. Pernyataan tersebut merupakan ketentuan ....")},
        "options": opts([("A", "Pasal 33 ayat (1) UUD 1945"), ("B", "Pasal 33 ayat (2) UUD 1945"), ("C", "Pasal 33 ayat (3) UUD 1945"), ("D", "Pasal 33 ayat (4) UUD 1945"), ("E", "Pasal 34 ayat (1) UUD 1945")]),
        "correct_answer": "B",
        "explanation": {"content": txt("Pada Pasal 33: ayat (1) asas kekeluargaan, ayat (2) cabang produksi penting dikuasai negara, ayat (3) bumi, air, dan kekayaan alam dikuasai negara untuk kemakmuran rakyat, ayat (4) demokrasi ekonomi."), "key_concept": "Pasal 33 UUD NRI Tahun 1945 — Perekonomian Nasional", "tip": "Cabang produksi = ayat (2); bumi, air, kekayaan alam = ayat (3)."},
        "reference_note": "UUD NRI Tahun 1945 — Pasal 33 ayat (2)",
    },
    "TWK-EK-123": {
        "difficulty": "easy",
        "indicator": "Mengidentifikasi cakupan kesejahteraan sosial dan pelayanan kesehatan pada Pasal 34 UUD 1945",
        "question": {"type": "text", "content": txt("Selain pemeliharaan fakir miskin dan anak terlantar, negara bertanggung jawab atas penyediaan fasilitas pelayanan kesehatan dan fasilitas pelayanan umum yang layak. Ketentuan tersebut terdapat dalam ....")},
        "options": opts([("A", "Pasal 31 ayat (3) UUD 1945"), ("B", "Pasal 32 ayat (1) UUD 1945"), ("C", "Pasal 33 ayat (4) UUD 1945"), ("D", "Pasal 34 ayat (2) UUD 1945"), ("E", "Pasal 34 ayat (3) UUD 1945")]),
        "correct_answer": "E",
        "explanation": {"content": txt("Pasal 34: ayat (1) fakir miskin dan anak terlantar dipelihara negara, ayat (2) pengembangan sistem jaminan sosial, ayat (3) penyediaan fasilitas pelayanan kesehatan dan fasilitas pelayanan umum yang layak."), "key_concept": "Pasal 34 UUD NRI Tahun 1945 — Kesejahteraan Sosial", "tip": "Ayat (1) = fakir miskin; Ayat (2) = jaminan sosial; Ayat (3) = fasilitas kesehatan & layanan umum."},
        "reference_note": "UUD NRI Tahun 1945 — Pasal 34 ayat (3)",
    },
}

tkp_patches = {
    "TKP-PR-063": {
        "difficulty": "medium",
        "indicator": "Menentukan prioritas saat dua acara penting berlangsung bersamaan secara objektif dan komunikatif",
        "question": {"type": "text", "content": txt("Pada hari yang sama dan jam yang bentrok, Anda diundang menghadiri rapat koordinasi mendadak bersama pimpinan sekaligus harus menghadiri lokakarya teknis yang telah dijadwalkan sebulan sebelumnya. Sikap Anda adalah ....")},
        "options": opts([
            ("A", "Tidak menghadiri keduanya agar tidak dianggap memihak salah satu penyelenggara"),
            ("B", "Menghadiri rapat pimpinan tanpa mengabari panitia lokakarya sama sekali"),
            ("C", "Mengonfirmasi pimpinan untuk menilai urgensi, lalu menghadiri agenda paling berdampak dan menugaskan atau mengoordinasikan perwakilan resmi pada agenda lainnya disertai penyampaian notula"),
            ("D", "Tetap menghadiri lokakarya karena sudah didaftarkan lebih dahulu meskipun rapat pimpinan bersifat genting"),
            ("E", "Datang sebentar ke salah satu acara lalu pulang lebih awal tanpa berkoordinasi"),
        ]),
        "option_scores": {"A": 1, "B": 2, "C": 5, "D": 3, "E": 4},
        "correct_answer": "C",
        "explanation": {"content": txt("Saat dua acara bersamaan bentrok, sikap paling profesional adalah menilai tingkat urgensi/dampak bersama pimpinan, hadir di agenda paling prioritas, memastikan agenda lain tetap terwakili secara resmi, dan berbagi ringkasan hasil.\n\n**Urutan skor:** C(5) → E(4) → D(3) → B(2) → A(1)."), "key_concept": "Prioritas berbasis urgensi & komunikasi proaktif", "tip": "Hindari menghilang tanpa kabar; selalu kombinasikan keputusan prioritas dengan delegasi dan koordinasi."},
    },
    "TKP-PR-064": {
        "difficulty": "hard",
        "indicator": "Mengelola bentrok jadwal antara kewajiban pelayanan dan acara seremonial internal",
        "question": {"type": "text", "content": txt("Di jadwal kerja hari Jumat, Anda mendapat undangan acara ramah tamah perpisahan pejabat lintas bidang pada jam yang bersamaan dengan jadwal penyerahan dokumen penting kepada warga yang sudah menunggu sejak pagi. Tindakan terbaik Anda adalah ....")},
        "options": opts([
            ("A", "Menutup loket lebih cepat agar dapat hadir penuh sejak awal acara ramah tamah"),
            ("B", "Menyuruh warga pulang dan datang kembali minggu depan tanpa penjelasan memadai"),
            ("C", "Menyelesaikan penyerahan dokumen warga terlebih dahulu sambil berkoordinasi dengan rekan, lalu menyusul hadir ke acara ramah tamah dengan izin dan menyampaikan permohonan maaf secara santun"),
            ("D", "Meminta warga menunggu selama acara berlangsung agar Anda dapat mengikuti keduanya"),
            ("E", "Mengabaikan acara perpisahan sepenuhnya tanpa memberi kabar kepada panitia"),
        ]),
        "option_scores": {"A": 2, "B": 1, "C": 5, "D": 3, "E": 4},
        "correct_answer": "C",
        "explanation": {"content": txt("Kepentingan layanan publik harus diutamakan dibanding acara seremonial. Komunikasi santun kepada panitia dan upaya menyusul setelah tugas tuntas menjaga profesionalisme sekaligus hubungan kerja.\n\n**Urutan skor:** C(5) → E(4) → D(3) → A(2) → B(1)."), "key_concept": "Mendahulukan layanan publik saat jadwal bentrok", "tip": "Pilih opsi yang menjaga hak layanan masyarakat tanpa memutus etika komunikasi."},
    },
    "TKP-PR-065": {
        "difficulty": "medium",
        "indicator": "Menyelesaikan bentrok dua rapat lintas unit dengan pembagian peran tim",
        "question": {"type": "text", "content": txt("Tim kecil Anda hanya beranggotakan dua orang. Besok pagi, dua undangan rapat evaluasi proyek berlangsung bersamaan di gedung berbeda dan keduanya membutuhkan laporan teknis unit Anda. Langkah yang paling tepat adalah ....")},
        "options": opts([
            ("A", "Membatalkan salah satu rapat secara sepihak melalui pesan singkat pada pagi hari"),
            ("B", "Mengirim berkas saja ke kedua rapat tanpa ada perwakilan yang menjelaskan"),
            ("C", "Menghadiri kedua rapat bersama-sama secara bergantian setengah-setengah"),
            ("D", "Membagi penugasan sehingga Anda menghadiri satu rapat dan rekan Anda mewakili rapat lainnya dengan bahan singkat yang disiapkan bersama, lalu melakukan sinkronisasi hasil setelah rapat"),
            ("E", "Menghadiri rapat yang paling dekat lokasinya dan membiarkan rapat lainnya kosong"),
        ]),
        "option_scores": {"A": 2, "B": 3, "C": 4, "D": 5, "E": 1},
        "correct_answer": "D",
        "explanation": {"content": txt("Pembagian peran yang terencana disertai briefing singkat dan sinkronisasi pasca-rapat memungkinkan kedua agenda terwakili secara utuh tanpa mengorbankan kualitas penyampaian laporan.\n\n**Urutan skor:** D(5) → C(4) → B(3) → A(2) → E(1)."), "key_concept": "Delegasi terukur & sinkronisasi hasil", "tip": "Manfaatkan kapasitas tim dengan pembagian jelas dan tindak lanjut tertulis."},
    },
    "TKP-PR-066": {
        "difficulty": "easy",
        "indicator": "Menjaga komitmen tugas ketika ada bentrok undangan eksternal dan tenggat audit internal",
        "question": {"type": "text", "content": txt("Anda dijadwalkan menjadi moderator diskusi komunitas pada sore hari, namun secara mendadak tim audit internal meminta pendampingan verifikasi berkas yang tenggatnya berakhir pada sore hari itu juga. Bagaimana sikap Anda?")},
        "options": opts([
            ("A", "Mematikan ponsel agar tidak terganggu oleh salah satu pihak"),
            ("B", "Mengabaikan permintaan audit internal karena tidak ada di jadwal awal Anda"),
            ("C", "Menyelesaikan diskusi komunitas dahulu dan baru menanggapi audit keesokan harinya"),
            ("D", "Meminta panitia komunitas mencarikan pengganti tanpa memberi bahan panduan"),
            ("E", "Menjelaskan situasi secara terbuka kepada kedua pihak, memprioritaskan verifikasi audit yang berdampak pada akuntabilitas instansi, serta menyiapkan pengganti moderator beserta panduan acara agar diskusi tetap berjalan lancar"),
        ]),
        "option_scores": {"A": 1, "B": 2, "C": 3, "D": 4, "E": 5},
        "correct_answer": "E",
        "explanation": {"content": txt("Audit internal bersifat mendesak dan menyangkut akuntabilitas instansi. Menangani prioritas sambil menyiapkan pengganti lengkap beserta panduan acara menjaga tanggung jawab di kedua sisi.\n\n**Urutan skor:** E(5) → D(4) → C(3) → B(2) → A(1)."), "key_concept": "Akuntabilitas & mitigasi risiko bentrok jadwal", "tip": "Opsi terbaik tidak meninggalkan kekosongan di acara yang ditinggalkan."},
    },
    "TKP-PR-067": {
        "difficulty": "hard",
        "indicator": "Menyikapi bentrok antara jadwal pelatihan pengembangan diri dan rapat krisis instansi",
        "question": {"type": "text", "content": txt("Anda tengah mengikuti pelatihan sertifikasi daring wajib selama dua hari. Pada hari kedua, pimpinan meminta Anda menghadiri rapat penanganan gangguan sistem layanan yang berlangsung tepat pada sesi materi inti pelatihan. Sikap paling tepat adalah ....")},
        "options": opts([
            ("A", "Keluar diam-diam dari pelatihan dan tidak mengikuti ujian sertifikasi"),
            ("B", "Menolak menghadiri rapat krisis tanpa memberikan alternatif solusi sama sekali"),
            ("C", "Mengikuti rapat sambil membuka layar pelatihan sehingga tidak fokus di keduanya"),
            ("D", "Berkoordinasi dengan pimpinan dan fasilitator pelatihan: hadir penuh menangani gangguan sistem yang mendesak, menugaskan staf cadangan untuk mencatat sesi pelatihan, dan mengajukan izin mengikuti rekaman/sesi susulan"),
            ("E", "Meminta fasilitator menghentikan pelatihan sampai rapat selesai"),
        ]),
        "option_scores": {"A": 2, "B": 1, "C": 3, "D": 5, "E": 4},
        "correct_answer": "D",
        "explanation": {"content": txt("Gangguan sistem layanan berdampak langsung pada masyarakat sehingga harus ditangani segera. Koordinasi resmi dengan fasilitator pelatihan untuk rekaman/sesi susulan menjaga target kompetensi tanpa mengorbankan layanan.\n\n**Urutan skor:** D(5) → E(4) → C(3) → A(2) → B(1)."), "key_concept": "Tanggap krisis layanan & kesinambungan belajar", "tip": "Utamakan penyelesaian masalah mendesak lalu pastikan kewajiban pengembangan diri dikejar lewat mekanisme resmi."},
    },
}

for fname, patches in [
    ("tiu_numerik.json", tiu_patches),
    ("twk_konsensus.json", twk_patches),
    ("tkp_profesionalisme.json", tkp_patches),
]:
    p = DATA / fname
    data = json.loads(p.read_text(encoding="utf-8"))
    hit = 0
    for q in data:
        if q["id"] in patches:
            q.update(patches[q["id"]])
            hit += 1
    assert hit == len(patches), f"{fname}: expected {len(patches)} hits, got {hit}"
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"OK: {fname} patched {hit} items")
