-- ============================================================
-- TOOTH — Sistem Pakar Diagnosis Penyakit Gigi dan Mulut
-- Database: db_penyakit_gigi
-- CF Pakar values bersumber dari: knowledge_base.md
-- ============================================================

CREATE DATABASE IF NOT EXISTS db_penyakit_gigi
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE db_penyakit_gigi;

-- ============================================================
-- TABEL tb_user
-- ============================================================
DROP TABLE IF EXISTS tb_riwayat;
DROP TABLE IF EXISTS tb_aturan;
DROP TABLE IF EXISTS tb_gejala;
DROP TABLE IF EXISTS tb_penyakit;
DROP TABLE IF EXISTS tb_user;

CREATE TABLE tb_user (
  id_user       INT PRIMARY KEY AUTO_INCREMENT,
  nama          VARCHAR(100) NOT NULL,
  email         VARCHAR(100) UNIQUE NOT NULL,
  password_hash VARCHAR(255) NOT NULL,
  role          ENUM('user','admin') DEFAULT 'user',
  created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================================
-- TABEL tb_penyakit
-- ============================================================
CREATE TABLE tb_penyakit (
  kode_penyakit VARCHAR(5)   PRIMARY KEY,
  nama_penyakit VARCHAR(100) NOT NULL,
  deskripsi     TEXT,
  solusi        TEXT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO tb_penyakit (kode_penyakit, nama_penyakit, deskripsi, solusi) VALUES
('D1', 'Karies Gigi',
 'Karies gigi merupakan kerusakan jaringan keras gigi akibat aktivitas bakteri yang menghasilkan asam dari sisa makanan. Kerusakan ini dapat menyebabkan terbentuknya lubang pada gigi dan menimbulkan rasa nyeri.',
 'Segera kunjungi dokter gigi untuk penambalan gigi. Bila kerusakan mencapai pulpa, diperlukan perawatan saluran akar. Pada kondisi parah, pencabutan mungkin dibutuhkan. Kurangi makanan/minuman manis dan sikat gigi minimal 2×/hari.'),

('D2', 'Kalkulus Gigi (Tartar)',
 'Kalkulus gigi atau karang gigi merupakan plak yang mengalami mineralisasi sehingga mengeras dan menempel pada permukaan gigi maupun garis gusi. Penumpukan karang gigi dapat memicu peradangan gusi.',
 'Lakukan scaling (pembersihan karang gigi) oleh dokter gigi minimal 6 bulan sekali. Gunakan benang gigi (dental floss) setiap hari dan sikat gigi dengan teknik yang benar.'),

('D3', 'Gingivitis',
 'Gingivitis merupakan peradangan pada jaringan gusi yang umumnya disebabkan oleh penumpukan plak bakteri pada permukaan gigi dan gusi. Bila tidak ditangani dapat berkembang menjadi periodontitis.',
 'Pembersihan karang gigi secara profesional dan perbaikan kebersihan mulut di rumah. Gunakan obat kumur antiseptik (chlorhexidine). Konsultasikan ke dokter gigi jika gejala tidak membaik dalam 2 minggu.'),

('D4', 'Diskolorisasi Gigi (Tooth Discoloration)',
 'Diskolorisasi gigi merupakan perubahan warna gigi yang dapat disebabkan oleh faktor ekstrinsik (pewarna dari makanan, minuman, rokok) maupun intrinsik (dari dalam struktur gigi, mis. konsumsi tetrasiklin, fluorosis).',
 'Untuk noda ekstrinsik: bleaching (pemutihan) profesional atau di rumah, scaling. Untuk noda intrinsik: veneer porselen atau mahkota gigi. Hindari konsumsi berlebihan kopi, teh, dan rokok.'),

('D5', 'Ulkus Mulut (Mouth Ulcer)',
 'Ulkus mulut merupakan luka terbuka pada jaringan lunak rongga mulut yang dapat menimbulkan rasa nyeri dan ketidaknyamanan saat makan, minum, atau berbicara. Penyebab umum: stres, trauma, defisiensi vitamin.',
 'Gunakan obat kumur antiseptik dan gel/salep kortikosteroid topikal pada area luka. Hindari makanan pedas, asam, dan panas. Pastikan asupan vitamin B12 dan zinc cukup. Kunjungi dokter bila tidak sembuh dalam 2 minggu.'),

('D6', 'Hipodontia (Hypodontia)',
 'Hipodontia merupakan kondisi tidak tumbuhnya satu atau lebih gigi permanen akibat gangguan perkembangan gigi. Kondisi ini bersifat genetik dan merupakan anomali dental perkembangan yang cukup umum.',
 'Konsultasi dengan dokter gigi spesialis ortodonti dan prostodonti. Pilihan penanganan meliputi: gigi tiruan lepasan, jembatan gigi, implan gigi, atau perawatan ortodontik untuk meratakan ruang. Penanganan lebih baik dimulai sejak dini.');

-- ============================================================
-- TABEL tb_gejala  (43 gejala, G01–G43)
-- ============================================================
CREATE TABLE tb_gejala (
  kode_gejala VARCHAR(5)   PRIMARY KEY,
  nama_gejala VARCHAR(200) NOT NULL,
  keterangan  TEXT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO tb_gejala (kode_gejala, nama_gejala, keterangan) VALUES
-- ── D1 Karies Gigi (G01–G07) ──────────────────────────────
('G01','Nyeri atau sakit pada gigi, terutama saat menggigit atau mengunyah',
 'Rasa nyeri tajam atau ngilu yang dirasakan saat gigi digunakan untuk menggigit atau mengunyah makanan'),
('G02','Sensitivitas gigi terhadap makanan/minuman manis, panas, atau dingin',
 'Gigi terasa ngilu atau sakit saat terpapar stimulus manis, panas, atau dingin'),
('G03','Terdapat lubang yang terlihat pada permukaan gigi',
 'Kerusakan struktural yang terlihat secara visual berupa lubang atau cekungan pada gigi'),
('G04','Noda putih, coklat, atau hitam pada permukaan gigi',
 'Perubahan warna lokal pada permukaan gigi yang merupakan tanda awal atau lanjutan karies'),
('G05','Nyeri gigi yang muncul secara spontan tanpa penyebab yang jelas',
 'Rasa sakit yang datang tiba-tiba tanpa ada stimulus eksternal yang memicunya'),
('G06','Bau mulut (halitosis)',
 'Bau mulut tidak sedap yang dapat disebabkan oleh aktivitas bakteri pada lubang gigi'),
('G07','Rasa tidak nyaman atau ngilu saat mengunyah makanan keras',
 'Ketidaknyamanan spesifik saat gigi mendapat tekanan dari mengunyah makanan bertekstur keras'),

-- ── D2 Kalkulus (G08–G14) ─────────────────────────────────
('G08','Penumpukan karang gigi yang terlihat pada gigi',
 'Deposit keras berwarna kuning hingga coklat yang terlihat menempel pada permukaan gigi'),
('G09','Perubahan warna gigi menjadi kuning atau coklat akibat karang gigi',
 'Perubahan warna gigi yang disebabkan oleh mineralisasi plak menjadi karang gigi'),
('G10','Gusi tampak merah dan bengkak di sekitar area karang gigi',
 'Respons inflamasi gusi terhadap iritasi dari karang gigi yang menempel'),
('G11','Bau mulut yang persisten',
 'Bau mulut yang sulit dihilangkan meskipun sudah menyikat gigi'),
('G12','Gusi mudah berdarah saat menyikat gigi',
 'Perdarahan gusi yang terjadi dengan mudah saat ada gesekan ringan dari sikat gigi'),
('G13','Permukaan gigi terasa kasar saat disentuh dengan lidah',
 'Sensasi tekstur kasar yang dapat dirasakan saat lidah menyentuh permukaan gigi'),
('G14','Gusi tampak menyurut (resesi gingiva)',
 'Kondisi di mana garis gusi turun sehingga akar gigi menjadi lebih terekspos'),

-- ── D3 Gingivitis (G15–G21) ───────────────────────────────
('G15','Gusi berwarna merah terang atau merah gelap',
 'Perubahan warna gusi dari merah muda normal menjadi merah terang/gelap akibat peradangan'),
('G16','Gusi bengkak atau tampak lebih besar dari biasanya',
 'Pembengkakan pada jaringan gusi akibat akumulasi cairan inflamasi'),
('G17','Gusi mudah berdarah saat menyikat gigi atau menggunakan benang gigi',
 'Perdarahan yang terjadi dengan mudah akibat peradangan yang membuat pembuluh darah gusi rapuh'),
('G18','Bau mulut yang tidak hilang meski sudah gosok gigi',
 'Halitosis persisten akibat aktivitas bakteri yang berkaitan dengan peradangan gusi'),
('G19','Gusi terasa lunak atau nyeri saat disentuh',
 'Sensitivitas dan nyeri pada gusi yang terinflamasi saat mendapat tekanan atau sentuhan'),
('G20','Gusi tampak mengkilap atau terlihat berlebihan',
 'Perubahan tekstur gusi menjadi mengkilap akibat peregangan jaringan yang membengkak'),
('G21','Gusi tampak surut sehingga gigi terlihat lebih panjang',
 'Resesi gingiva yang membuat mahkota gigi tampak lebih panjang dari normal'),

-- ── D4 Diskolorisasi (G22–G27) ────────────────────────────
('G22','Warna gigi berubah menjadi kuning, coklat, abu-abu, atau hitam',
 'Perubahan warna gigi secara signifikan dari warna putih normal ke warna yang lebih gelap'),
('G23','Terdapat noda atau bercak pada permukaan gigi',
 'Deposit warna pada permukaan luar gigi yang berasal dari makanan, minuman, atau rokok'),
('G24','Perubahan warna merata pada seluruh permukaan gigi',
 'Perubahan warna yang terjadi secara merata di seluruh permukaan mahkota gigi'),
('G25','Gigi tampak kusam dan tidak berkilau',
 'Kehilangan kilap alami gigi yang membuat penampilan gigi tampak kusam'),
('G26','Perubahan warna dari dalam gigi (intrinsik)',
 'Perubahan warna yang berasal dari dalam struktur gigi dan tidak dapat dibersihkan dari luar'),
('G27','Warna gigi tidak merata atau berbercak',
 'Perubahan warna yang tidak merata menimbulkan pola berbercak pada permukaan gigi'),

-- ── D5 Ulkus Mulut (G28–G35) ──────────────────────────────
('G28','Luka atau borok terbuka di dalam rongga mulut',
 'Luka terbuka yang terbentuk pada mukosa mulut (lidah, pipi bagian dalam, atau gusi)'),
('G29','Nyeri pada area luka saat makan atau minum',
 'Rasa sakit yang meningkat saat area ulkus bersentuhan dengan makanan atau minuman'),
('G30','Sensasi terbakar atau kesemutan sebelum luka muncul',
 'Tanda prodromal berupa sensasi tidak nyaman yang muncul sebelum ulkus terbentuk secara visual'),
('G31','Luka berwarna putih atau kuning dengan tepi kemerahan',
 'Ciri khas ulkus mulut: area putih/kuning di tengah dikelilingi halo kemerahan'),
('G32','Kesulitan makan, menelan, atau berbicara akibat rasa sakit',
 'Gangguan fungsional akibat nyeri yang ditimbulkan oleh luka di rongga mulut'),
('G33','Pembengkakan di jaringan sekitar luka',
 'Edema pada jaringan di sekitar area ulkus akibat respons inflamasi lokal'),
('G34','Demam ringan disertai luka mulut',
 'Peningkatan suhu tubuh ringan yang menyertai timbulnya ulkus, menandakan respons sistemik'),
('G35','Pembesaran kelenjar getah bening di sekitar leher atau rahang',
 'Limfadenopati regional sebagai respons imun terhadap infeksi/peradangan di rongga mulut'),

-- ── D6 Hipodontia (G36–G43) ───────────────────────────────
('G36','Jumlah gigi permanen kurang dari normal',
 'Seseorang memiliki jumlah gigi permanen kurang dari 28 gigi (tidak termasuk gigi bungsu)'),
('G37','Gigi permanen tidak tumbuh menggantikan gigi susu',
 'Gigi susu yang sudah waktunya diganti tidak memiliki gigi permanen pengganti di bawahnya'),
('G38','Gigi susu tidak tanggal pada usia yang semestinya',
 'Retensi gigi susu melewati usia normal tanggal karena tidak ada tekanan dari gigi permanen pengganti'),
('G39','Terdapat celah atau ruang tidak normal antargigi',
 'Diastema atau ruang kosong yang muncul akibat gigi yang hilang dari lengkung gigi'),
('G40','Ukuran satu atau lebih gigi lebih kecil dari normal (mikrodontia)',
 'Kondisi di mana satu atau beberapa gigi tumbuh dengan ukuran yang lebih kecil dari normal'),
('G41','Bentuk gigi tampak abnormal',
 'Gigi tumbuh dengan morfologi yang berbeda dari bentuk normal pada posisi tersebut'),
('G42','Kesulitan mengunyah akibat gigi yang tidak lengkap',
 'Gangguan fungsi mastikasi karena jumlah gigi tidak mencukupi untuk mengunyah dengan baik'),
('G43','Riwayat keluarga dengan kondisi gigi tidak lengkap',
 'Adanya anggota keluarga yang juga mengalami kondisi serupa, menunjukkan faktor genetik');

-- ============================================================
-- TABEL tb_aturan  (43 rule, CF nilai dari knowledge_base.md)
-- IF [kode_gejala] THEN [kode_penyakit]  [CF = nilai_cf_pakar]
-- ============================================================
CREATE TABLE tb_aturan (
  id_aturan      INT PRIMARY KEY AUTO_INCREMENT,
  kode_gejala    VARCHAR(5) NOT NULL,
  kode_penyakit  VARCHAR(5) NOT NULL,
  nilai_cf_pakar DECIMAL(3,2) NOT NULL,
  FOREIGN KEY (kode_gejala)   REFERENCES tb_gejala(kode_gejala)   ON DELETE CASCADE ON UPDATE CASCADE,
  FOREIGN KEY (kode_penyakit) REFERENCES tb_penyakit(kode_penyakit) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO tb_aturan (kode_gejala, kode_penyakit, nilai_cf_pakar) VALUES
-- ── D1 Karies Gigi ────────────────────────────────────────
('G01','D1',0.40),  -- R01
('G02','D1',0.40),  -- R02
('G03','D1',0.60),  -- R03
('G04','D1',0.60),  -- R04
('G05','D1',0.40),  -- R05
('G06','D1',0.40),  -- R06
('G07','D1',0.60),  -- R07
-- ── D2 Kalkulus ───────────────────────────────────────────
('G08','D2',0.80),  -- R08
('G09','D2',0.80),  -- R09
('G10','D2',0.40),  -- R10
('G11','D2',0.60),  -- R11
('G12','D2',0.40),  -- R12
('G13','D2',0.80),  -- R13
('G14','D2',0.40),  -- R14
-- ── D3 Gingivitis ─────────────────────────────────────────
('G15','D3',0.80),  -- R15
('G16','D3',0.80),  -- R16
('G17','D3',0.80),  -- R17
('G18','D3',0.40),  -- R18
('G19','D3',0.80),  -- R19
('G20','D3',0.60),  -- R20
('G21','D3',0.40),  -- R21
-- ── D4 Diskolorisasi ──────────────────────────────────────
('G22','D4',1.00),  -- R22
('G23','D4',0.60),  -- R23
('G24','D4',0.80),  -- R24
('G25','D4',0.60),  -- R25
('G26','D4',0.80),  -- R26
('G27','D4',0.80),  -- R27
-- ── D5 Ulkus Mulut ────────────────────────────────────────
('G28','D5',0.80),  -- R28
('G29','D5',0.80),  -- R29
('G30','D5',0.60),  -- R30
('G31','D5',1.00),  -- R31
('G32','D5',0.40),  -- R32
('G33','D5',0.40),  -- R33
('G34','D5',0.40),  -- R34
('G35','D5',0.40),  -- R35
-- ── D6 Hipodontia ─────────────────────────────────────────
('G36','D6',1.00),  -- R36
('G37','D6',0.60),  -- R37
('G38','D6',0.40),  -- R38
('G39','D6',0.40),  -- R39
('G40','D6',0.60),  -- R40
('G41','D6',0.40),  -- R41
('G42','D6',0.40),  -- R42
('G43','D6',0.80);  -- R43

-- ============================================================
-- TABEL tb_riwayat
-- ============================================================
CREATE TABLE tb_riwayat (
  id_riwayat  INT PRIMARY KEY AUTO_INCREMENT,
  id_user     INT,
  tanggal     TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  gejala_input JSON,
  hasil_cf     JSON,
  diagnosis    VARCHAR(200),
  FOREIGN KEY (id_user) REFERENCES tb_user(id_user) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================================
-- Setelah import SQL ini, jalankan:  python seed_admin.py
-- ============================================================
