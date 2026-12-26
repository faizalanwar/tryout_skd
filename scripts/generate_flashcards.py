"""
Generator 90 Flashcard Kurasi Kisi-Kisi SKD CPNS 2026 (KepmenPANRB No. 674 Tahun 2026)
- 30 TWK (Nasionalisme, Integritas, Bela Negara, Empat Konsensus, Bahasa Indonesia)
- 30 TIU (Verbal, Numerik, Figural)
- 30 TKP (Pelayanan Publik, Jejaring Kerja, Sosial Budaya, Adaptasi TIK, Profesionalisme, Anti Radikalisme)
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "bank" / "flashcards.json"
OUT.parent.mkdir(parents=True, exist_ok=True)

CARDS = [
    # --- TWK (30) ---
    ("TWK", "Nasionalisme", "Apa perbedaan utama nasionalisme dan chauvinisme?", "Nasionalisme mencintai bangsa sendiri dengan tetap menghormati bangsa lain; chauvinisme berlebihan dan merendahkan bangsa lain.", "Dalam soal TWK, pilih selalu opsi cinta tanah air yang terbuka, konstruktif, dan non-xenofobia."),
    ("TWK", "Nasionalisme", "Bagaimana wujud cinta tanah air dalam pengadaan barang/jasa instansi?", "Memprioritaskan produk dalam negeri berstandar mutu (SNI/TKDN) melalui mekanisme resmi.", "Nasionalisme birokrasi selalu berjalan seiring dengan mutu dan transparansi."),
    ("TWK", "Nasionalisme", "Apa makna kedaulatan bahasa dalam pelayanan publik?", "Mengutamakan penggunaan Bahasa Indonesia baku pada dokumen, aplikasi, dan informasi resmi.", "Berlandaskan Pasal 36 UUD NRI 1945 dan UU No. 24/2009."),
    ("TWK", "Nasionalisme", "Bagaimana menyikapi kritik warga berbasis data terhadap kebijakan pemerintah?", "Menerimanya sebagai partisipasi konstruktif warga negara untuk perbaikan kebijakan.", "Kritik berbasis fakta bukan sikap anti-negara, melainkan kontrol sosial demokratis."),
    ("TWK", "Nasionalisme", "Apa sikap terbaik ASN menghadapi polarisasi politik pasca-pemilu?", "Menjaga netralitas dan memfokuskan seluruh energi kerja pada pelayanan publik setara.", "ASN adalah perekat persatuan bangsa di atas kepentingan golongan."),
    ("TWK", "Nasionalisme", "Bagaimana nasionalisme menghadapi arus budaya populer global?", "Selektif, adaptif, dan memanfaatkan media digital untuk memajukan jati diri budaya Nusantara.", "Hindari isolasionisme tertutup maupun westernisasi tanpa filter."),
    ("TWK", "Integritas", "Apa arti inti dari integritas bagi seorang ASN?", "Keselarasan antara pikiran, perkataan, sikap, dan tindakan berdasarkan kejujuran.", "Integritas diuji paling nyata ketika tidak ada pengawasan langsung."),
    ("TWK", "Integritas", "Berapa batas waktu wajib lapor gratifikasi ke KPK/UPG?", "Paling lambat 30 hari kerja sejak tanggal gratifikasi diterima.", "Pemberian terkait jabatan/layanan wajib ditolak atau dilaporkan."),
    ("TWK", "Integritas", "Apa yang harus dilakukan bila saudara kandung ikut seleksi yang Anda nilai?", "Mengungkapkan benturan kepentingan secara tertulis dan mengundurkan diri dari penilaian paket itu.", "Deklarasi dan penarikan diri melindungi objektivitas institusi."),
    ("TWK", "Integritas", "Apa prinsip pertanggungjawaban biaya perjalanan dinas *at cost*?", "Berdasarkan bukti pengeluaran riil; seluruh sisa dana wajib dikembalikan ke kas.", "Menolak penggelembungan anggaran maupun kuitansi fiktif."),
    ("TWK", "Integritas", "Kapan kewajiban netralitas politik ASN berlaku?", "Berlaku penuh di dalam maupun di luar jam kerja, baik luring maupun media sosial.", "Termasuk larangan simbol dukungan, like/share kampanye, dan lobi suara."),
    ("TWK", "Integritas", "Apa tindakan benar bila menemukan kesalahan kecil pada data sebelum diserahkan?", "Mengakui jujur, memperbaiki dari bukti asli, dan melaporkan revisinya secara transparan.", "Integritas tidak mengenal kompromi pada manipulasi angka."),
    ("TWK", "Bela Negara", "Sebutkan 5 nilai dasar bela negara!", "Cinta tanah air; sadar berbangsa-bernegara; setia Pancasila; rela berkorban; kemampuan awal bela negara.", "Dasar hukum: UU No. 23 Tahun 2019."),
    ("TWK", "Bela Negara", "Apa saja contoh ancaman non-militer di ruang kerja ASN modern?", "Serangan siber (*phishing*), korupsi, penyalahgunaan narkotika, hoaks, dan paham ekstremisme.", "Bela negara ASN dilakukan melalui profesi, integritas, dan kewaspadaan."),
    ("TWK", "Bela Negara", "Langkah pertama menerima surel *phishing* mengatasnamakan admin TI?", "Jangan klik tautan, verifikasi lewat kanal resmi, lalu laporkan ke tim TI/CSIRT.", "Memutus rantai sebaran melindungi seluruh sistem instansi."),
    ("TWK", "Bela Negara", "Apa 3 cek cepat sebelum membagikan berita yang memicu emosi?", "Cek sumber resmi, tanggal kejadian, dan kesesuaian lokasi/konteks.", "Prinsip saring sebelum sharing mencegah polarisasi digital."),
    ("TWK", "Bela Negara", "Apa bentuk kemampuan awal bela negara secara non-fisik?", "Menjaga kesehatan fisik/mental, literasi hukum, kesiapsiagaan bencana, dan disiplin kerja.", "Tidak terbatas pada latihan militer bersenjata."),
    ("TWK", "Bela Negara", "Apa peran arsiparis atau analis data dalam bela negara?", "Melindungi aset informasi negara dan memastikan bantuan/kebijakan tepat sasaran.", "Setiap profesi memiliki kontribusi nyata menjaga ketahanan nasional."),
    ("TWK", "Empat Konsensus Kebangsaan", "Sebutkan 3 dimensi ideologi terbuka pada Pancasila!", "Nilai dasar (tetap), nilai instrumental (UU/kebijakan dinamis), dan nilai praksis (perilaku harian).", "Dimensi idealisme, normatif, dan realitas juga menjadi ciri ideologi terbuka."),
    ("TWK", "Empat Konsensus Kebangsaan", "Isi pokok Pasal 1 ayat (1)–(3) UUD NRI Tahun 1945?", "(1) Negara Kesatuan berbentuk Republik; (2) Kedaulatan rakyat menurut UUD; (3) Negara hukum.", "Tiga fondasi utama sistem ketatanegaraan Indonesia."),
    ("TWK", "Empat Konsensus Kebangsaan", "Pasal mana yang mengatur kesetaraan di hukum serta hak-wajib bela negara?", "Pasal 27 ayat (1) = kesetaraan hukum; Pasal 27 ayat (2) = pekerjaan layak; Pasal 27 ayat (3) = bela negara.", "Pasal wajib hafal SKD."),
    ("TWK", "Empat Konsensus Kebangsaan", "Pasal apa yang menegaskan batasan pelaksanaan HAM di Indonesia?", "Pasal 28J ayat (2) UUD NRI Tahun 1945.", "HAM tidak bebas tanpa batas; tunduk pada hukum dan hak orang lain."),
    ("TWK", "Empat Konsensus Kebangsaan", "Berapa minimal prioritas anggaran pendidikan menurut Pasal 31 ayat (4)?", "Sekurang-kurangnya 20% dari APBN dan APBD.", "Amanat konstitusi untuk mencerdaskan kehidupan bangsa."),
    ("TWK", "Empat Konsensus Kebangsaan", "Apa yang tidak dapat diubah menurut Pasal 37 ayat (5) UUD NRI 1945?", "Bentuk Negara Kesatuan Republik Indonesia (NKRI).", "Final dan mengikat seluruh penyelenggara negara."),
    ("TWK", "Empat Konsensus Kebangsaan", "Apa perbedaan NKRI berotonomi daerah dengan negara federal?", "NKRI memiliki satu konstitusi dan kedaulatan tunggal di pusat; otonomi adalah pelimpahan urusan layanan.", "Urusan hankam, luar negeri, moneter tetap kewenangan pusat."),
    ("TWK", "Empat Konsensus Kebangsaan", "Apa makna utama Bhinneka Tunggal Ika dalam kebijakan publik?", "Persatuan tanpa menyeragamkan identitas budaya; menghormati keragaman secara inklusif.", "Keragaman adalah modal kreatif, bukan hambatan modernisasi."),
    ("TWK", "Bahasa Indonesia", "Kapan kata *di* ditulis terpisah dan kapan serangkai?", "Terpisah bila menyatakan tempat (*di kantor, di dalam*); serangkai bila awalan verba pasif (*disimpan, ditandatangani*).", "Salah satu jebakan EYD V paling sering diuji."),
    ("TWK", "Bahasa Indonesia", "Manakah bentuk baku KBBI: *aktifitas/aktivitas*, *resiko/risiko*, *menganalisa/menganalisis*?", "Baku: **aktivitas**, **risiko**, dan **menganalisis** (juga: kualitas, praktik, sistem, antre, apotek).", "Pola serapan *-ivity* selalu menjadi *-ivitas* dengan huruf **v**."),
    ("TWK", "Bahasa Indonesia", "Mengapa kalimat 'Bagi peserta yang terlambat dilarang masuk' tidak efektif?", "Kehilangan subjek eksplisit karena diawali preposisi *bagi*.", "Perbaikan: 'Peserta yang terlambat dilarang masuk.'"),
    ("TWK", "Bahasa Indonesia", "Bagaimana penulisan penutup & tanggal surat dinas yang baku?", "'Atas perhatian dan kerja sama Saudara, kami ucapkan terima kasih.' Tanggal tanpa titik di akhir: `14 Agustus 2026`.", "*Kerja sama* dan *terima kasih* ditulis terpisah; hindari *-nya* ambigu."),

    # --- TIU (30) ---
    ("TIU", "Verbal", "Rumus Modus Ponens & Modus Tollens dalam Silogisme?", "Ponens: P → Q, P ⊢ Q. Tollens: P → Q, ~Q ⊢ ~P.", "Hati-hati sesat pikir: P → Q, ~P TIDAK otomatis menghasilkan ~Q."),
    ("TIU", "Verbal", "Apa bentuk ekuivalen (kontraposisi) dari implikasi P → Q?", "P → Q ≡ ~Q → ~P ≡ ~P ∨ Q.", "Gunakan trik ini saat tidak ada opsi yang persis berbentuk premis."),
    ("TIU", "Verbal", "Apa negasi dari pernyataan 'Semua pegawai hadir tepat waktu'?", "'Ada/sebagian pegawai yang tidak hadir tepat waktu' (bukan 'Tidak ada pegawai hadir').", "Negasi kuantor universal selalu berupa kuantor partikular negatif."),
    ("TIU", "Verbal", "Apa kaidah emas kuantor 'Semua + Sebagian'?", "Jika satu premis memakai 'sebagian', kesimpulan sah juga memakai 'sebagian'.", "Singkirkan opsi yang melompat menjadi 'semua'."),
    ("TIU", "Verbal", "Apa fokus **Penalaran Induktif** (materi baru TIU 2026)?", "Menarik generalisasi atau pola paling proporsional & berpeluang benar dari sejumlah observasi.", "Waspadai kata mutlak pengecoh: *selalu, pasti, tidak pernah, satu-satunya*."),
    ("TIU", "Verbal", "Apa bukti terkuat untuk menguji argumen sebab-akibat induktif?", "Keberadaan kelompok pembanding/kontrol serupa tanpa perlakuan.", "Juga periksa durasi pengamatan dan faktor perancu lain."),
    ("TIU", "Verbal", "Urutan mengisi soal **Penalaran Analitis** posisi/urutan?", "1) **Posisi pasti** → 2) **Blok** (berdampingan) → 3) **Hitung tempat sisa** → 4) **Larangan** (tidak di X / tidak bersebelahan).", "Isi posisi tetap dulu, tempel blok bersebelahan, cek ruang kosong tersisa untuk menempatkan blok, lalu eliminasi kemungkinan lewat syarat larangan."),
    ("TIU", "Verbal", "Kapan dua premis tidak bisa ditarik kesimpulan pasti?", "Ketika term penghubung (penengah) tidak terdistribusi sama sekali atau keduanya partikular/negatif.", "Contoh: 'Sebagian A adalah B' + 'Sebagian B adalah C' → tidak bisa disimpulkan."),
    ("TIU", "Numerik", "Sebutkan 3 identitas aljabar cepat wajib TIU!", "a²−b² = (a−b)(a+b); (a+b)² = a²+2ab+b²; (a−b)² = a²−2ab+b².", "Memotong waktu hitung kuadrat besar dari 1 menit menjadi 5 detik."),
    ("TIU", "Numerik", "Konversi cepat persentase istimewa ke pecahan!", "12,5%=1/8; 25%=1/4; 33⅓%=1/3; 37,5%=3/8; 62,5%=5/8; 66⅔%=2/3; 75%=3/4.", "Ubah % menjadi pecahan sebelum mengalikan bilangan besar."),
    ("TIU", "Numerik", "Apakah diskon 20% lalu 10% sama dengan diskon tunggal 30%?", "TIDAK. Diskon beruntun = 1 − (0,8 × 0,9) = 28% (lebih kecil dari 30%).", "Jebakan klasik pada soal Perbandingan Kuantitatif."),
    ("TIU", "Numerik", "Cara menghitung harga beli (HB) dari harga jual (HJ) & untung p%?", "HB = HJ × 100 / (100 + p).", "Jangan mengalikan p% langsung dari HJ!"),
    ("TIU", "Numerik", "Urutan uji pola cepat untuk soal **Deret Angka**?", "1) Selisih tetap; 2) Bertingkat 2; 3) Loncat 1 suku (selang-seling); 4) Operasi ×,+; 5) Fibonacci/prima/kuadrat.", "Jika angka naik-turun, langsung curigai deret selang-seling."),
    ("TIU", "Numerik", "Sebutkan 12 bilangan prima pertama!", "2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37.", "1 BUKAN bilangan prima; 2 satu-satunya prima genap."),
    ("TIU", "Numerik", "Rumus waktu **berpapasan** dan **menyusul**?", "Berpapasan = Jarak ÷ (v₁+v₂). Menyusul = Selisih jarak awal ÷ (v₂−v₁).", "Pastikan satuan jarak dan kecepatan konsisten (km & km/jam)."),
    ("TIU", "Numerik", "Jalan pintas waktu kerja bersama 2 pekerja (a dan b jam)?", "t = (a × b) ÷ (a + b).", "Jauh lebih cepat daripada menyamakan penyebut 1/a + 1/b."),
    ("TIU", "Numerik", "Rumus perbandingan berbalik nilai (pekerja & waktu)?", "P₁ × T₁ = P₂ × T₂.", "Pekerja bertambah → waktu selesai berkurang."),
    ("TIU", "Numerik", "Rumus irisan dua himpunan (Diagram Venn)?", "Total = A + B − (A∩B) + Tidak keduanya.", "Hati-hati membedakan 'hanya A' dengan 'A'."),
    ("TIU", "Numerik", "Rumus kombinasi C(n, r) vs permutasi P(n, r)?", "Kombinasi (urutan diabaikan): n! / (r!(n−r)!). Permutasi (urutan penting): n! / (n−r)!.", "Pemilihan tim tanpa jabatan = Kombinasi; juara 1-2-3 = Permutasi."),
    ("TIU", "Numerik", "Strategi soal **Perbandingan Kuantitatif 3 data (P, Q, R)**?", "Hitung nilai paling mudah dahulu, lalu bandingkan dua lainnya relatif tanpa harus dihitung penuh jika selisihnya jelas.", "Sesuai pembaruan kisi-kisi SKD 2026."),
    ("TIU", "Figural", "Strategi cepat mengerjakan **Analogi Gambar** (A:B :: C:?)?", "Lacak 1 atribut tiap kali: rotasi → inversi warna/arsiran → gaya garis → posisi titik kecil.", "Eliminasi opsi langsung begitu menemukan 1 atribut tidak cocok."),
    ("TIU", "Figural", "Apa yang berubah pada pola **Serial Gambar** yang memiliki dua jarum?", "Masing-masing jarum berputar dengan sudut/arah independen (mis. +45° CW dan −90° CCW).", "Lacak jarum pendek dahulu, baru jarum panjang."),
    ("TIU", "Figural", "Trik menaklukkan **Serial Grid 3×3** (titik/sel bergerak)?", "Ubah posisi sel menjadi koordinat (baris, kolom) untuk menemukan pola belok atau lompat.", "Periksa apakah sel membentuk jejak 2 kotak atau hanya 1 kotak pindah."),
    ("TIU", "Figural", "Apa prinsip **Latin Square** pada **Penalaran Matriks 3×3** (materi baru 2026)?", "Setiap baris dan kolom memuat tepat satu dari tiap bentuk/warna/jumlah tanpa pengulangan.", "Tentukan atribut yang 'hilang' pada baris ke-3 dan kolom ke-3."),
    ("TIU", "Figural", "Bagaimana membedakan operasi **UNION** vs **XOR** di Penalaran Matriks?", "Cek 1 ruas yang ada di Kol 1 dan Kol 2: bila tetap muncul di Kol 3 → UNION; bila hilang → XOR.", "Teknik 3 detik paling ampuh untuk matriks ruas garis."),
    ("TIU", "Figural", "Apa yang harus dicek pada matriks titik/elemen aritmetika?", "Apakah Kol 1 + Kol 2 = Kol 3 (atau Kol 1 − Kol 2), baik arah horizontal maupun vertikal.", "Konversi elemen visual ke angka di kertas buram."),
    ("TIU", "Figural", "Bagaimana melacak rotasi ruas garis 8 arah mata angin?", "Pilih 1 ruas paling terpisah/unik, lalu hitung kelipatan 45° searah atau berlawanan jarum jam.", "Cek juga apakah jumlah total ruas tetap atau bertambah."),
    ("TIU", "Figural", "Jenis soal figural apa yang DIHAPUS pada KepmenPANRB 674/2026?", "Ketidaksamaan gambar dihapus dan diganti dengan **Penalaran Matriks**.", "Analogi kata pada verbal juga diganti dengan **Penalaran Induktif**."),
    ("TIU", "Figural", "Trik hemat waktu pada soal pertukaran bangun luar–dalam?", "Pastikan apakah warna isian ikut berpindah mengikuti bangunnya atau menetap di posisinya.", "Pengecoh utama biasanya menukar bentuk tanpa memindahkan warnanya."),
    ("TIU", "Figural", "Berapa alokasi waktu ideal per soal TIU saat ujian 100 menit?", "Rata-rata ±55 detik per soal; tandai ragu dan lewati sementara bila mentok lebih dari 75 detik.", "Kumpulkan poin mudah lebih dahulu agar tidak kehabisan waktu."),

    # --- TKP (30) ---
    ("TKP", "Pelayanan Publik", "Apa ciri utama opsi **skor 5** pada Pelayanan Publik?", "Proaktif, empatik, tuntas di tempat, transparan, adil tanpa diskriminasi, dan tetap taat prosedur.", "Opsi 'mengarahkan ke rekan/tunggu dulu' biasanya skor 3–4."),
    ("TKP", "Pelayanan Publik", "Bagaimana urutan emas menangani warga yang marah karena keterlambatan?", "Dengar aktif tanpa menyela → minta maaf empatik → cek fakta status → beri solusi & kepastian waktu.", "Jangan membela diri atau menyalahkan unit lain."),
    ("TKP", "Pelayanan Publik", "Bagaimana melayani kelompok rentan (lansia/disabilitas/ibu membawa bayi)?", "Berikan pendampingan proaktif & jalur prioritas secara transparan agar tidak memicu rasa tidak adil.", "Empati + kepastian aturan = skor 5."),
    ("TKP", "Pelayanan Publik", "Apa sikap terbaik saat menerima keluhan berulang soal alur layanan?", "Dokumentasikan pola keluhan dan usulkan perbaikan sistemik (panduan visual/penyederhanaan alur).", "Bukan sekadar sabar menjawab ulang setiap hari."),
    ("TKP", "Pelayanan Publik", "Bagaimana menyikapi kenalan dekat yang minta didahulukan antreannya?", "Tolak dengan santun, jelaskan prinsip keadilan antrean, arahkan mengambil nomor resmi.", "Integritas layanan berlaku tanpa favoritisme."),
    ("TKP", "Jejaring Kerja", "Apa ciri utama opsi **skor 5** pada Jejaring Kerja?", "Inisiatif koordinasi, berbagi informasi terbuka, tujuan bersama, dan pembagian peran yang adil.", "Lebih unggul daripada bekerja sendiri maupun melempar tugas."),
    ("TKP", "Jejaring Kerja", "Bila rekan satu tim jatuh sakit menjelang tenggat paparan, apa langkah terbaik?", "Koordinasi membagi ulang tugas secara proporsional bersama tim agar target tetap tercapai.", "Mengerjakan semuanya sendirian biasanya hanya skor 4."),
    ("TKP", "Jejaring Kerja", "Bagaimana mengatasi miskomunikasi nada bicara yang tegang lewat pesan teks?", "Ajak bicara langsung/telepon secara tenang untuk meluruskan maksud dan memulihkan suasana tim.", "Pesan teks mudah kehilangan intonasi."),
    ("TKP", "Jejaring Kerja", "Kapan mitra eksternal/komunitas sebaiknya dilibatkan dalam program?", "Sejak tahap perencanaan sebagai mitra setara sesuai peran masing-masing.", "Meningkatkan rasa memiliki dan keberlanjutan program."),
    ("TKP", "Jejaring Kerja", "Apa yang dilakukan saat terjadi perbedaan metode di antara dua tim proyek?", "Kembali ke indikator tujuan bersama, bandingkan kelebihan secara objektif, sepakati pendekatan terbaik.", "Hindari ego kubu maupun voting tergesa-gesa."),
    ("TKP", "Sosial Budaya", "Apa ciri utama opsi **skor 5** pada Sosial Budaya?", "Adaptif, terbuka, inklusif, menghormati adat/keyakinan tanpa merendahkan, dan aktif meredam konflik.", "Tidak hanya pasif menghindar."),
    ("TKP", "Sosial Budaya", "Apa sikap terbaik saat ditempatkan di daerah dengan budaya lokal baru?", "Aktif mempelajari dan menghormati kebiasaan setempat sambil tetap menjaga profesionalitas kerja.", "Merendahkan tradisi lokal adalah skor 1."),
    ("TKP", "Sosial Budaya", "Bagaimana menyikapi rekan kerja penyandang disabilitas di tim?", "Tanya kebutuhan aksesibilitas dengan sopan dan berikan tugas setara berdasarkan kompetensi.", "Hindari meremehkan kapasitasnya atas dasar rasa kasihan."),
    ("TKP", "Sosial Budaya", "Bagaimana posisi ASN saat dua kelompok warga berselisih di ruang tunggu?", "Netral, tenang, verifikasi fakta secara terbuka, dan fokus pada penyelesaian layanan.", "Jangan memihak atau menyuruh keamanan mengusir tanpa penjelasan."),
    ("TKP", "Sosial Budaya", "Bagaimana menyikapi program pembangunan yang bersinggungan dengan ruang adat?", "Dialog partisipatif bersama tokoh adat untuk mencari penyesuaian konstruktif yang bermanfaat bersama.", "Musyawarah mencegah konflik jangka panjang."),
    ("TKP", "Adaptasi terhadap Perkembangan TIK", "Apa dua pagar wajib ASN saat memakai AI untuk pekerjaan?", "Selalu verifikasi kebenaran fakta/bahasa baku dan dilarang keras memasukkan data rahasia negara.", "Teknologi adalah alat bantu; akuntabilitas tetap pada manusia."),
    ("TKP", "Adaptasi terhadap Perkembangan TIK", "Apa yang dilakukan ketika melihat komputer loket terbuka tanpa dikunci saat istirahat?", "Kunci layar perangkat sesuai prosedur dan ingatkan rekan secara sopan demi melindungi data warga.", "Disiplin keamanan fisik perangkat adalah inti perlindungan data."),
    ("TKP", "Adaptasi terhadap Perkembangan TIK", "Mengapa mencadangkan berkas di folder berbeda pada komputer yang sama tidak aman?", "Tidak melindungi dari kerusakan *hard disk* atau serangan *ransomware*.", "Gunakan jadwal cadangan terenkripsi di media resmi terpisah."),
    ("TKP", "Adaptasi terhadap Perkembangan TIK", "Apa sikap skor 5 ketika aplikasi kerja baru diluncurkan mendekati tenggat?", "Uji coba mandiri lebih awal dengan data contoh, catat kendala, dan bantu rekan beradaptasi.", "Inisiatif belajar + *knowledge sharing*."),
    ("TKP", "Adaptasi terhadap Perkembangan TIK", "Bila menemukan *flashdisk* asing di lobi kantor, apa langkah paling aman?", "Cegah pemasangan ke komputer jaringan dinas dan serahkan ke tim TI/keamanan resmi.", "USB asing rawan membawa *malware* berbahaya."),
    ("TKP", "Profesionalisme", "Bagaimana menyikapi tiga tugas penting dengan tenggat berdekatan?", "Petakan urgensi & dampak, susun jadwal terukur, lalu komunikasikan prioritas kepada atasan.", "Komunikasi dini mencegah kegagalan tenggat."),
    ("TKP", "Profesionalisme", "Apa yang dilakukan saat hasil evaluasi menunjukkan program Anda kurang optimal?", "Akui fakta data secara jujur, cari akar kendala, dan ajukan penyesuaian berbasis bukti.", "Jangan menutupi angka kurang baik."),
    ("TKP", "Profesionalisme", "Bila atasan meminta melewati satu tahap verifikasi demi kecepatan?", "Tolak santun, jelaskan risiko hukumnya, dan tawarkan percepatan legal sesuai aturan.", "Kepatuhan prosedur melindungi Anda dan instansi."),
    ("TKP", "Profesionalisme", "Bagaimana sikap terbaik ketika proposal inovasi Anda belum lolos?", "Minta umpan balik penilai, evaluasi objektif, dan sempurnakan untuk kesempatan berikutnya.", "Wujud *growth mindset* & ketangguhan kerja."),
    ("TKP", "Profesionalisme", "Bagaimana menilai kinerja dua anggota yang salah satunya teman dekat?", "Gunakan indikator objektif & bukti capaian yang sama secara adil.", "Objektivitas menjaga kepercayaan tim."),
    ("TKP", "Anti Radikalisme", "Apa sikap skor 5 saat diajak masuk grup yang menolak Pancasila?", "Tolak tegas dan sopan, jangan sebarkan materinya, laporkan resmi bila berisiko mengancam lingkungan kerja.", "Penolakan pasif tanpa kewaspadaan biasanya skor lebih rendah."),
    ("TKP", "Anti Radikalisme", "Apa yang dilakukan saat menemukan selebaran provokatif tanpa identitas di lobi?", "Amankan sebagai bukti tanpa disebarkan ke grup, lalu laporkan ke pimpinan/keamanan resmi.", "Jangan viralkan konten provokatif."),
    ("TKP", "Anti Radikalisme", "Mengapa menekan *like* atau *share* pada unggahan kebencian dilarang bagi ASN?", "Interaksi digital memperluas jangkauan algoritma konten dan mencederai etika netralitas ASN.", "Waspadai jejak digital meski di luar jam kerja."),
    ("TKP", "Anti Radikalisme", "Bagaimana menyikapi rekan yang menolak bekerja sama karena perbedaan latar?", "Ingatkan secara tenang tentang komitmen ASN melayani dan berkolaborasi tanpa diskriminasi.", "Menyetujui pemisahan kelompok = skor 1."),
    ("TKP", "Anti Radikalisme", "Apa respons terbaik saat menjumpai akun palsu mengatasnamakan instansi menyebar ujaran kebencian?", "Verifikasi bersama humas/TI, rilis klarifikasi resmi, dan laporkan penertiban akun.", "Cepat, faktual, dan lewat kanal resmi."),
]


def main():
    cards = [
        {"id": f"FC-{i + 1:03d}", "category": cat, "competency": comp, "front": fr, "back": bk, "explanation": ex}
        for i, (cat, comp, fr, bk, ex) in enumerate(CARDS)
    ]
    OUT.write_text(json.dumps(cards, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"OK: Generated {len(cards)} flashcards in {OUT}")


if __name__ == "__main__":
    main()
