# AI_LOG - Catatan Penggunaan AI

Dokumen ini mencatat penggunaan AI selama pembuatan projek **NETCHECK PRO**.
Tujuannya supaya bantuan AI tercatat jujur: AI dipakai sebagai tutor/asisten, bukan untuk menggantikan pemahaman saya.

## Ringkasan

| No | Tanggal | Tool AI | Tujuan | Bagian yang dibantu | Bagian yang saya kerjakan/putuskan sendiri |
|----|---------|---------|--------|---------------------|--------------------------------------------|
| 1 | 4 Des 2026 | OpenCode (model Big Pickle) | Merapikan repository agar sesuai juknis | Struktur folder, README, AI_LOG, flowchart, panduan video, `.gitignore` | Pemilihan challenge, data diri, uji aplikasi, dan rekaman video |

## Entri 1 - Perapian Repository (4 Desember 2026)

**Tool:** OpenCode (agen AI dengan model Big Pickle)

**Tujuan:** Meminta bantuan merapikan repository `PROJEKK_NETCHECK` supaya memenuhi ketentuan repository pada juknis (main.py di root, README, folder `docs/`, `AI_LOG.md`, `.gitignore`, riwayat commit).

**Contoh prompt yang saya tulis (apa adanya):**

> `https://github.com/pentatkjsmeksa25/PROJEKK_NETCHECK` `https://docs.google.com/document/d/11_bDxzoUnj_WY1ZfFSBYUpDc_Z6e3vlhqYKhO1FeW9A/edit?usp=sharing` bantu aku biar sesuai dengan juknis itu

**Yang dibantu AI:**

- Memindahkan `main.py`, `netcheck_app.py`, `network_utils.py`, `validators.py`, `config.py` dari folder `NETCHECK_PRO_MODULAR/` ke root repository.
- Menghapus folder `__pycache__` dari repository dan menambahkan `.gitignore`.
- Menulis draft `README.md`, `AI_LOG.md`, `docs/FLOWCHART.md`, `docs/PANDUAN_VIDEO.md`, dan `run.bat`.
- Membuat gambar `docs/flowchart.png` dari alur program yang sudah ada.

**Yang saya kerjakan dan putuskan sendiri:**

- Menentukan challenge yang dipakai di video (nomor 5 - Tambah Validasi Input).
- Mengisi data diri (nama, kelas, nomor absen) dan memilih challenge.
- Membaca ulang seluruh file hasil bantuan AI sebelum di-commit.
- Merekam video presentasi dan mengerjakan challenge tanpa bantuan AI.

**Verifikasi yang sudah dilakukan:**

- Program dijalankan ulang dengan `py main.py` setelah struktur folder diubah; jendela aplikasi tampil normal dan screenshot diambil untuk `docs/screenshot-utama.png`.
- Isi `docs/FLOWCHART.md` dicocokkan dengan urutan fungsi dan percabangan di `netcheck_app.py`.
- `git status` diperiksa untuk memastikan tidak ada folder `__pycache__`, password, atau token yang ikut ter-commit.

**Yang masih saya lakukan sendiri sebelum mengumpulkan:**

- Membaca ulang README, AI_LOG, dan panduan video, lalu menyesuaikan kalimat yang tidak sesuai dengan pengalaman saya.
- Mencoba setiap tombol aplikasi (Ping, DNS, Port, Internet, Export) di komputer sendiri.
- Merekam video 11 bagian dan mengerjakan challenge nomor 5 dalam satu kali rekaman.

**Yang saya ubah atau tolak dari jawaban AI:**

- AI sempat menyarankan mengganti nama repository menjadi `netcheck-pro-python`. Saya pertimbangkan dulu karena tautan repository sudah dipakai; nama akhirnya disesuaikan sendiri.
- AI tidak mengubah logika aplikasi. Semua fungsi jaringan (`ping_host`, `dns_lookup`, `check_tcp_port`, `check_internet`) tetap seperti sebelumnya supaya saya benar-benar paham kodenya saat presentasi.
- Saya mengganti teks contoh pada README/AI_LOG yang tidak sesuai dengan projek saya.

## Catatan Tambahan

Bagian inti program (pemeriksaan jaringan, validasi input, dan alur Tkinter) tetap dijelaskan sendiri saat presentasi. Saat latihan video, saya akan menulis ulang `validate_port()` dan `check_tcp_port()` dari nol tanpa melihat kode asli untuk memastikan saya bisa menjelaskan alasannya (lihat bagian source code dan challenge nomor 5 di video).

> Catatan: tabel di atas hanya mencatat bantuan yang benar-benar dipakai. Kalau ada sesi AI lain (misalnya bertanya konsep `socket` atau error tertentu), tambahkan baris baru dengan format yang sama: tanggal, tool, tujuan, prompt, bagian yang dibantu, dan apa yang saya ubah.
