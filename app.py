import streamlit as st

# Konfigurasi Halaman
st.set_page_config(page_title="Tes Verbal Menengah", page_icon="📚", layout="centered")

st.title("📚 Simulasi Tes Verbal (Tingkat Menengah)")
st.write("Terdiri dari Analogi, Sinonim, Antonim, Silogisme (Logika Verbal), dan Pemahaman Bacaan. Jawablah dengan teliti dan tekan tombol **Kumpulkan Jawaban** di akhir formulir.")

# Data 100 Soal Verbal (Format: Pertanyaan|OpsiA|OpsiB|OpsiC|OpsiD|OpsiE|IndexJawabanBenar)
raw_data = """1. Kertas : Kayu = Kaca : ...|Keramik|Bening|Pasir|Jendela|Cermin|2
2. Bait : Puisi = Bab : ...|Buku|Halaman|Paragraf|Penulis|Teks|0
3. Teleskop : Astronom = Mikroskop : ...|Dokter|Laboratorium|Biolog|Bakteri|Peneliti|2
4. Karnivora : Daging = Herbivora : ...|Susu|Tumbuhan|Hewan|Omnivora|Hutan|1
5. Suap : Politik = Doping : ...|Olahraga|Kesehatan|Uang|Obat|Kejahatan|0
6. Gelap : Cahaya = Lapar : ...|Haus|Makanan|Piring|Kenyang|Diet|1
7. Panas : Memuai = Beku : ...|Mencair|Menyusut|Air|Es|Dingin|1
8. Roda : Sepeda = Layar : ...|Film|Angin|Perahu|Kain|Bioskop|2
9. Vitamin : Sehat = Kuman : ...|Bersih|Kotor|Penyakit|Dokter|Obat|2
10. Telinga : Bising = Mata : ...|Buta|Silau|Cahaya|Kacamata|Melihat|1
11. Kulit : Sisik = Atap : ...|Rumah|Bocor|Genting|Kayu|Plavon|2
12. Uang : Brankas = Air : ...|Dingin|Minum|Waduk|Ember|Hujan|2
13. Pelukis : Kanvas = Pematung : ...|Batu|Kuas|Pahat|Seni|Museum|0
14. Pedas : Cabai = Manis : ...|Gula|Sirup|Kopi|Rasa|Lidah|0
15. Kayu : Serut = Besi : ...|Palu|Paku|Kikir|Las|Gergaji|2
16. Hutan : Pohon = Gurun : ...|Unta|Panas|Kering|Pasir|Oasis|3
17. Kering : Gurun = Basah : ...|Hujan|Rawa|Air|Laut|Sungai|1
18. Beras : Nasi = Gandum : ...|Tepung|Jagung|Roti|Kue|Sereal|2
19. Mobil : Garasi = Pesawat : ...|Bandara|Landasan|Hanggar|Pilot|Terbang|2
20. Penjahit : Benang = Montir : ...|Bengkel|Mobil|Kunci|Oli|Mesin|2
21. Bunga : Riba = Hemat : ...|Uang|Pelit/Kikir|Kaya|Rajin|Boros|1
22. Kacamata : Mata = Tongkat : ...|Tua|Jalan|Kaki|Lansia|Kayu|2
23. Api : Asap = Air : ...|Es|Mengalir|Uap|Basah|Dingin|2
24. Guru : Murid = Dokter : ...|Perawat|Pasien|Obat|Penyakit|Rumah Sakit|1
25. Janji : Bukti = Ucapan : ...|Suara|Tindakan|Dusta|Bibir|Fakta|1
26. Gula : Semut = Bangkai : ...|Bau|Lalat|Kuburan|Kotor|Kematian|1
27. Bus : Supir = Delman : ...|Kuda|Roda|Kusir|Penumpang|Jalan|2
28. Sikat : Gigi = Sisir : ...|Rambut|Kepala|Kutu|Kaca|Rapi|0
29. Cacing : Tanah = Burung : ...|Sayap|Udara|Pohon|Telur|Sangkar|1
30. Lulus : Senang = Gagal : ...|Ujian|Sedih|Menangis|Marah|Coba lagi|1
31. Sinonim dari kata **Insinuasi** adalah...|Sanjungan|Kritik|Sindiran|Pujian|Teguran|2
32. Sinonim dari kata **Tentatif** adalah...|Pasti|Sementara|Teguh|Akhir|Mutlak|1
33. Sinonim dari kata **Kulminasi** adalah...|Puncak|Awal|Penurunan|Dasar|Pertengahan|0
34. Sinonim dari kata **Anomali** adalah...|Keteraturan|Kebiasaan|Penyimpangan|Persamaan|Keumuman|2
35. Sinonim dari kata **Fusi** adalah...|Pemisahan|Pembelahan|Ledakan|Gabungan|Penyebaran|3
36. Sinonim dari kata **Deforestasi** adalah...|Reboisasi|Penghijauan|Penebangan hutan|Perkebunan|Pembibitan|2
37. Sinonim dari kata **Afirmasi** adalah...|Penolakan|Pertanyaan|Penegasan|Bantahan|Hukuman|2
38. Sinonim dari kata **Kompilasi** adalah...|Karangan|Kumpulan|Pisahan|Cerita|Buku|1
39. Sinonim dari kata **Agitasi** adalah...|Hasutan|Peredaan|Kedamaian|Pertunjukan|Penipuan|0
40. Sinonim dari kata **Paradigma** adalah...|Kepercayaan|Kerangka berpikir|Aturan|Hukum|Teori|1
41. Sinonim dari kata **Stagnan** adalah...|Maju|Mundur|Mandek/Berhenti|Berkembang|Cepat|2
42. Sinonim dari kata **Sinyalemen** adalah...|Bukti|Dugaan|Fakta|Kepastian|Kabar burung|1
43. Sinonim dari kata **Konduite** adalah...|Keuangan|Perilaku|Hukum|Kesehatan|Pendapatan|1
44. Sinonim dari kata **Rekonsiliasi** adalah...|Perpisahan|Perselisihan|Perdamaian|Perceraian|Pertikaian|2
45. Sinonim dari kata **Mandat** adalah...|Permintaan|Perintah/Wewenang|Larangan|Saran|Tugasan|1
46. Sinonim dari kata **Elaborasi** adalah...|Ringkasan|Penyusutan|Penjelasan terperinci|Penghapusan|Penyatuan|2
47. Sinonim dari kata **Disparitas** adalah...|Persamaan|Keseragaman|Perbedaan/Kesenjangan|Kesatuan|Keadilan|2
48. Sinonim dari kata **Fluktuatif** adalah...|Stabil|Tetap|Naik Turun|Lurus|Kaku|2
49. Sinonim dari kata **Sporadis** adalah...|Teratur|Jarang/Tidak Tentu|Sering|Pasti|Berurutan|1
50. Sinonim dari kata **Implisit** adalah...|Terang|Jelas|Tersurat|Tersirat/Terkandung|Nyata|3
51. Antonim dari kata **Ortodoks** adalah...|Kuno|Lama|Modern|Tradisional|Biasa|2
52. Antonim dari kata **Dependen** adalah...|Bergantung|Terkait|Independen/Mandiri|Lemah|Tunduk|2
53. Antonim dari kata **Konveks** adalah...|Cekung/Konkaf|Datar|Cembung|Bulat|Lurus|0
54. Antonim dari kata **Apatis** adalah...|Pesimis|Masa bodoh|Antusias/Peduli|Diam|Malas|2
55. Antonim dari kata **Deduksi** adalah...|Reduksi|Induksi|Konklusi|Asumsi|Silogisme|1
56. Antonim dari kata **Makar** adalah...|Jujur|Setia|Bohong|Tipu|Curang|1
57. Antonim dari kata **Kapabel** adalah...|Mampu|Ahli|Bodoh/Tidak Mampu|Pintar|Rajin|2
58. Antonim dari kata **Plural** adalah...|Banyak|Ganda|Tunggal|Jamak|Aneka|2
59. Antonim dari kata **Chaos** adalah...|Kacau|Ribut|Normal/Keteraturan|Bising|Hancur|2
60. Antonim dari kata **Monoton** adalah...|Tetap|Sama|Berubah-ubah|Membosankan|Datar|2
61. Antonim dari kata **Eksplisit** adalah...|Tersurat|Nyata|Tersirat/Implisit|Jelas|Gamblang|2
62. Antonim dari kata **Perintis** adalah...|Pelopor|Pembuka|Pewaris/Penerus|Pencipta|Penemu|2
63. Antonim dari kata **Kendala** adalah...|Hambatan|Rintangan|Dukungan|Halangan|Batas|2
64. Antonim dari kata **Fiktif** adalah...|Khayalan|Imajinasi|Nyata/Faktual|Palsu|Karangan|2
65. Antonim dari kata **Progresif** adalah...|Maju|Berkembang|Regresif/Mundur|Cepat|Aktif|2
66. Antonim dari kata **Antipati** adalah...|Benci|Simpati|Apatis|Marah|Kecewa|1
67. Antonim dari kata **Heterogen** adalah...|Bermacam|Beragam|Homogen|Campuran|Beda|2
68. Antonim dari kata **Apriori** adalah...|Aposteriori|Asumsi|Prasangka|Dugaan|Awal|0
69. Antonim dari kata **Nisbi** adalah...|Relatif|Bergantung|Mutlak/Absolut|Berubah|Sementara|2
70. Antonim dari kata **Rasional** adalah...|Masuk akal|Logis|Irasional|Pintar|Benar|2
71. (Logika) Semua karyawan memakai seragam. Sebagian karyawan memakai kacamata. Kesimpulan...|Semua karyawan memakai kacamata.|Sebagian karyawan memakai seragam.|Sebagian karyawan berseragam dan memakai kacamata.|Semua yang memakai kacamata adalah karyawan.|Tidak ada karyawan yang berkacamata.|2
72. (Logika) Jika hari ini hujan, maka Budi membawa payung. Budi tidak membawa payung. Kesimpulan...|Hari ini hujan.|Hari ini tidak hujan.|Budi lupa payung.|Hujan sudah reda.|Payung Budi hilang.|1
73. (Logika) Semua burung bisa terbang. Burung unta adalah burung. Burung unta tidak bisa terbang. Kesimpulan...|Burung unta bukan burung.|Beberapa burung tidak bisa terbang.|Pernyataan pertama salah (premis tidak valid mutlak).|Semua burung unta bisa terbang.|Burung unta adalah mamalia.|2
74. (Logika) Tidak ada mahasiswa yang malas membaca. Anton adalah mahasiswa. Kesimpulan...|Anton mungkin malas membaca.|Anton rajin membaca.|Anton bukan mahasiswa.|Anton kadang malas.|Semua yang malas bukan Anton.|1
75. (Logika) Jika harga BBM naik, harga sembako naik. Harga BBM naik. Kesimpulan...|Harga sembako turun.|Harga sembako tetap.|Harga sembako naik.|BBM dan sembako tidak berhubungan.|Harga sembako mungkin naik.|2
76. (Logika) Semua anak suka permen. Sebagian anak suka cokelat. Kesimpulan...|Semua anak suka cokelat dan permen.|Sebagian anak suka permen tetapi tidak suka cokelat.|Semua anak tidak suka cokelat.|Anak yang suka cokelat pasti tidak suka permen.|Sebagian cokelat disukai anak-anak.|1
77. (Logika) Jika Tono rajin belajar, ia lulus ujian. Jika Tono lulus ujian, ayah membelikan sepeda. Kesimpulan...|Jika Tono rajin belajar, ayah membelikan sepeda.|Tono mendapat sepeda karena ayah.|Tono tidak rajin belajar.|Ayah membelikan sepeda walau Tono tidak lulus.|Tono pasti lulus ujian.|0
78. (Logika) Semua buah mengandung vitamin. Jeruk adalah buah. Kesimpulan...|Jeruk tidak mengandung vitamin.|Sebagian jeruk mengandung vitamin.|Hanya jeruk yang mengandung vitamin.|Jeruk mengandung vitamin.|Semua vitamin ada di jeruk.|3
79. (Logika) Ada ikan yang hidup di air tawar. Semua ikan bernapas dengan insang. Kesimpulan...|Semua ikan di air tawar bernapas dengan paru-paru.|Ikan air tawar tidak bernapas dengan insang.|Ada ikan di air tawar yang bernapas dengan insang.|Hanya ikan air laut yang bernapas dengan insang.|Semua ikan hidup di air tawar.|2
80. (Logika) Semua dokter ahli dalam medis. Sebagian dokter hobi melukis. Kesimpulan...|Semua yang ahli medis hobi melukis.|Sebagian yang ahli medis hobi melukis.|Semua pelukis adalah dokter.|Tidak ada dokter yang ahli medis.|Sebagian dokter tidak ahli medis.|1
81. (Logika) Jika lampu mati, kipas angin berhenti. Kipas angin menyala. Kesimpulan...|Lampu mati.|Lampu menyala.|Kipas angin rusak.|Listrik padam.|Kipas angin punya baterai.|1
82. (Logika) Semua jalan tol bebas hambatan. Sebagian jalan di Jakarta adalah jalan tol. Kesimpulan...|Semua jalan di Jakarta bebas hambatan.|Sebagian jalan di Jakarta bebas hambatan.|Jalan tol di Jakarta penuh hambatan.|Tidak ada jalan tol di Jakarta.|Sebagian jalan tol bukan di Jakarta.|1
83. (Logika) Tidak ada gajah yang bertelur. Semua hewan yang bertelur bersisik. Kesimpulan...|Semua gajah bersisik.|Sebagian gajah bertelur.|Tidak ada gajah yang bersisik (berdasarkan premis gajah bukan hewan bertelur).|Semua hewan bersisik adalah gajah.|Gajah adalah reptil.|2
84. (Logika) Setiap hari Minggu perpustakaan tutup. Hari ini perpustakaan buka. Kesimpulan...|Hari ini bukan hari Minggu.|Hari ini hari Minggu.|Perpustakaan buka setiap hari.|Petugas perpustakaan libur.|Besok hari Senin.|0
85. (Logika) Sebagian mahasiswa memakai kemeja. Semua mahasiswa memakai sepatu. Kesimpulan...|Semua yang memakai kemeja memakai sepatu.|Sebagian mahasiswa memakai kemeja dan sepatu.|Semua mahasiswa memakai kemeja.|Tidak ada mahasiswa yang memakai kemeja dan sepatu.|Sebagian yang memakai sepatu tidak memakai kemeja.|1
86. (Teks 1) Ide pokok teks tersebut adalah...|A. Manfaat transportasi massal|B. Solusi kemacetan Jakarta|C. Kemacetan lalu lintas sebagai masalah urban|D. Pembangunan jalan tol|E. Polusi udara|2
87. (Teks 1) Kata "Signifikan" bersinonim dengan...|A. Sedikit|B. Buruk|C. Biasa|D. Berarti/Nyata|E. Samar|3
88. (Teks 1) Menurut teks, apa penyebab utama kemacetan urban?|A. Harga mobil murah|B. Kurangnya lahan parkir|C. Pertumbuhan volume kendaraan bermotor yang tidak sebanding dengan kapasitas jalan|D. Lampu lalu lintas rusak|E. Pejalan kaki yang sembarangan|2
89. (Teks 1) Upaya yang disarankan untuk mengurangi kemacetan adalah...|A. Membangun lebih banyak jalan tol|B. Melarang produksi mobil|C. Pengembangan transportasi massal yang memadai|D. Menaikkan harga bahan bakar|E. Menghapus pajak kendaraan|2
90. (Teks 1) Kesimpulan yang paling tepat dari teks tersebut adalah...|A. Kemacetan tidak bisa diatasi|B. Kemacetan menuntut solusi integratif seperti transportasi massal|C. Semua warga harus bersepeda|D. Jalan raya harus dilebarkan|E. Kendaraan pribadi adalah musuh negara|1
91. (Teks 2) Gagasan utama pada Teks 2 adalah...|A. Efek rumah kaca|B. Perubahan iklim dan dampaknya terhadap pertanian|C. Cara menanam padi|D. Musim kemarau di Indonesia|E. Harga beras naik|1
92. (Teks 2) Kata "Anomali" dalam teks merujuk pada...|A. Keteraturan cuaca|B. Musim hujan|C. Penyimpangan atau ketidaknormalan cuaca|D. Perubahan cuaca musiman|E. Prakiraan cuaca akurat|2
93. (Teks 2) Dampak langsung perubahan iklim bagi petani menurut teks adalah...|A. Tanah menjadi subur|B. Harga pupuk naik|C. Risiko gagal panen akibat kekeringan ekstrim atau banjir|D. Petani mendapat bantuan pemerintah|E. Petani beralih profesi|2
94. (Teks 2) Solusi yang disebutkan dalam teks untuk menghadapi masalah tersebut adalah...|A. Berhenti bertani|B. Membangun waduk besar|C. Inovasi varietas benih tahan cuaca ekstrim|D. Mengimpor beras|E. Menggunakan pestisida kimia|2
95. (Teks 2) Antonim dari kata "Rentannya" pada kalimat pertama adalah...|A. Lemahnya|B. Kuatnya/Ketahanannya|C. Mudahnya|D. Bahayanya|E. Rusaknya|1
96. (Teks 3) Inti dari Teks 3 adalah mengenai...|A. Penjualan smartphone|B. Kecepatan internet di Indonesia|C. Literasi digital sebagai tameng dari hoaks|D. Undang-undang ITE|E. Sosial media|2
97. (Teks 3) Menurut teks, mengapa kemudahan akses informasi menjadi pedang bermata dua?|A. Karena internet sangat mahal|B. Karena tidak semua orang punya smartphone|C. Karena selain info positif, ia juga memicu peredaran disinformasi (hoaks)|D. Karena membuat orang malas|E. Karena pemerintah membatasi akses|2
98. (Teks 3) Apa yang dimaksud dengan "Filter kognitif" dalam konteks bacaan?|A. Alat penyaring air|B. Kacamata anti radiasi|C. Kemampuan nalar/pikiran untuk menyaring informasi yang masuk|D. Aplikasi pemblokir iklan|E. Undang-undang sensor|2
99. (Teks 3) Teks menyarankan bahwa literasi digital seharusnya...|A. Dilarang di sekolah|B. Diabaikan oleh orang dewasa|C. Ditanamkan dalam kurikulum pendidikan dasar|D. Diberlakukan hanya untuk pejabat|E. Digantikan dengan literasi buku fisik|2
100. (Teks 3) Kesimpulan akhir dari teks tersebut adalah...|A. Media sosial harus ditutup|B. Literasi digital mutlak diperlukan agar masyarakat kritis terhadap informasi|C. Hoaks tidak berbahaya|D. Berita di internet semuanya bohong|E. Teknologi membuat manusia lebih pintar secara otomatis|1"""

# Teks Bacaan untuk soal Pemahaman Bacaan
teks_bacaan = {
    85: "**Teks 1 (Untuk Soal 86-90)**\nKemacetan lalu lintas merupakan masalah urban yang kompleks dan terus membayangi kota-kota besar. Pertumbuhan volume kendaraan bermotor yang sangat pesat tidak sebanding dengan kapasitas jalan raya yang pertumbuhannya cenderung stagnan. Dampak yang ditimbulkan tidak hanya berupa kerugian waktu dan bahan bakar, tetapi juga penurunan kualitas udara secara signifikan. Oleh karena itu, pengembangan transportasi massal yang memadai dan terintegrasi menjadi urgensi yang tidak dapat ditunda lagi.",
    90: "**Teks 2 (Untuk Soal 91-95)**\nPerubahan iklim global berdampak serius terhadap sektor agraris. Anomali cuaca yang sulit diprediksi membuat kalender tanam tradisional tidak lagi sepenuhnya relevan. Petani dihadapkan pada risiko gagal panen akibat kekeringan ekstrim di satu musim dan banjir bandang di musim berikutnya. Menghadapi tantangan ini, inovasi di bidang bioteknologi pertanian, seperti pengembangan varietas benih yang tahan terhadap kondisi cuaca ekstrim, menjadi salah satu solusi adaptasi yang esensial.",
    95: "**Teks 3 (Untuk Soal 96-100)**\nDi era disrupsi teknologi, kemudahan akses informasi bagaikan pedang bermata dua. Di satu sisi, arus informasi mempermudah transfer pengetahuan. Di sisi lain, hal ini memicu peredaran disinformasi atau hoaks yang masif di media sosial. Tanpa literasi digital yang memadai, masyarakat rentan terprovokasi oleh narasi fiktif. Oleh karena itu, penanaman literasi digital—sebagai filter kognitif—seharusnya sudah menjadi bagian tak terpisahkan dari kurikulum pendidikan dasar."
}

# Parsing data soal ke dalam list of dictionaries
questions = []
for line in raw_data.strip().split("\n"):
    parts = line.split("|")
    if len(parts) == 7:
        questions.append({
            "q": parts[0],
            "opts": parts[1:6],
            "ans_idx": int(parts[6])
        })

# Membuat Form Kuis
with st.form("quiz_verbal_menengah"):
    user_answers = []
    
    for i, item in enumerate(questions):
        # Pembagian Kategori Soal
        if i == 0:
            st.subheader("Bagian 1: Analogi Kata (Soal 1-30)")
            st.caption("Tentukan hubungan yang paling setara dengan pasangan kata pada soal.")
        elif i == 30:
            st.markdown("---")
            st.subheader("Bagian 2: Sinonim/Persamaan Kata (Soal 31-50)")
        elif i == 50:
            st.markdown("---")
            st.subheader("Bagian 3: Antonim/Lawan Kata (Soal 51-70)")
        elif i == 70:
            st.markdown("---")
            st.subheader("Bagian 4: Silogisme & Logika Verbal (Soal 71-85)")
            st.caption("Tariklah kesimpulan logis dari premis-premis yang diberikan.")
        elif i == 85:
            st.markdown("---")
            st.subheader("Bagian 5: Pemahaman Bacaan (Soal 86-100)")
            
        # Menampilkan Teks Bacaan Jika Ada
        if i in teks_bacaan:
            st.info(teks_bacaan[i])
            
        # Menampilkan Pertanyaan dan Opsi (A, B, C, D, E)
        options_with_labels = [opt if opt.startswith(("A.", "B.", "C.", "D.", "E.")) else f"{chr(65+j)}. {opt}" for j, opt in enumerate(item["opts"])]
        
        ans = st.radio(item["q"], options_with_labels, index=None, key=f"verbal_med_{i}")
        user_answers.append(ans)
        st.write("") 

    st.markdown("---")
    submitted = st.form_submit_button("Kumpulkan Jawaban & Cek Skor")

# Logika Penilaian
if submitted:
    score = 0
    salah = []
    
    for i, item in enumerate(questions):
        opt_text = item['opts'][item['ans_idx']]
        correct_option_label = opt_text if opt_text.startswith(("A.", "B.", "C.", "D.", "E.")) else f"{chr(65+item['ans_idx'])}. {opt_text}"
        
        if user_answers[i] == correct_option_label:
            score += 1
        else:
            salah.append({
                "no": i + 1,
                "kategori": "Analogi" if i < 30 else ("Sinonim" if i < 50 else ("Antonim" if i < 70 else ("Logika Silogisme" if i < 85 else "Pemahaman Bacaan"))),
                "jawaban_user": user_answers[i] if user_answers[i] else "Tidak diisi",
                "jawaban_benar": correct_option_label
            })
            
    # Tampilkan Hasil
    st.success(f"📚 Skor Tes Verbal (Menengah) Kamu: {score} / 100")
    
    if score < 100:
        with st.expander("Lihat Soal yang Dijawab Salah & Kunci Jawabannya"):
            for err in salah:
                st.write(f"**Soal {err['no']}** ({err['kategori']})")
                st.write(f"❌ Jawabanmu: {err['jawaban_user']}")
                st.write(f"✅ Seharusnya: {err['jawaban_benar']}")
                st.write("---")
