from pathlib import Path
import re

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "Manual_Book_ClipHub.docx"


ITALIC_TERMS = [
    "Artificial Intelligence",
    "AI Auto-Clipper",
    "Auto-Clipper",
    "marketplace",
    "login",
    "Login",
    "logout",
    "Logout",
    "register",
    "Register",
    "dashboard",
    "Dashboard",
    "campaign",
    "Campaign",
    "submission",
    "Submission",
    "withdrawal",
    "Withdrawal",
    "escrow",
    "Escrow",
    "brief",
    "Brief",
    "views",
    "Views",
    "wallet",
    "Wallet",
    "top up",
    "Top Up",
    "payment gateway",
    "browser",
    "Browser",
    "landing page",
    "role",
    "Role",
    "email",
    "password",
    "Remember Me",
    "Create Account",
    "Create Campaign",
    "Create Submission",
    "Join",
    "Proof",
    "Approve",
    "Reject",
    "pending_brand",
    "approved_by_brand",
    "approved_by_admin",
    "rejected_by_brand",
    "rejected_by_admin",
    "queued",
    "processing",
    "done",
    "failed",
    "Midtrans",
    "Google OAuth",
    "GROQ_API_KEY",
    "yt-dlp",
    "ffmpeg",
    "URL",
    "JPG",
    "JPEG",
    "PNG",
]


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def set_cell_border(cell, color="B7B7B7", size="8"):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_borders = tc_pr.first_child_found_in("w:tcBorders")
    if tc_borders is None:
        tc_borders = OxmlElement("w:tcBorders")
        tc_pr.append(tc_borders)
    for edge in ("top", "left", "bottom", "right"):
        tag = "w:{}".format(edge)
        element = tc_borders.find(qn(tag))
        if element is None:
            element = OxmlElement(tag)
            tc_borders.append(element)
        element.set(qn("w:val"), "single")
        element.set(qn("w:sz"), size)
        element.set(qn("w:space"), "0")
        element.set(qn("w:color"), color)


def set_cell_margins(cell, top=120, start=160, bottom=120, end=160):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for m, v in {"top": top, "start": start, "bottom": bottom, "end": end}.items():
        node = tc_mar.find(qn(f"w:{m}"))
        if node is None:
            node = OxmlElement(f"w:{m}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(v))
        node.set(qn("w:type"), "dxa")


def set_repeat_table_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    tr_pr.append(tbl_header)


def add_runs_with_italics(paragraph, text, bold=False):
    if not text:
        return
    escaped = sorted((re.escape(t) for t in ITALIC_TERMS), key=len, reverse=True)
    pattern = re.compile("(" + "|".join(escaped) + ")")
    pos = 0
    for match in pattern.finditer(text):
        if match.start() > pos:
            run = paragraph.add_run(text[pos:match.start()])
            run.bold = bold
        run = paragraph.add_run(match.group(0))
        run.italic = True
        run.bold = bold
        pos = match.end()
    if pos < len(text):
        run = paragraph.add_run(text[pos:])
        run.bold = bold


def add_paragraph(doc, text="", style=None, align=None, bold=False):
    p = doc.add_paragraph(style=style)
    if align is not None:
        p.alignment = align
    add_runs_with_italics(p, text, bold=bold)
    return p


def add_caption(doc, text):
    p = add_paragraph(doc, text, style="Caption")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    return p


def add_image_placeholder(doc, label):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    table.columns[0].width = Inches(5.9)
    cell = table.cell(0, 0)
    cell.width = Inches(5.9)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    set_cell_shading(cell, "F2F2F2")
    set_cell_border(cell)
    set_cell_margins(cell)
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(f"[Tempat gambar: {label}]")
    run.italic = True
    run.font.color.rgb = RGBColor(89, 89, 89)
    run.font.size = Pt(10)
    doc.add_paragraph()


def add_toc_table(doc, rows):
    table = doc.add_table(rows=1, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    widths = [Inches(5.6), Inches(0.7)]
    for i, heading in enumerate(("Uraian", "Halaman")):
        cell = table.rows[0].cells[i]
        cell.width = widths[i]
        set_cell_shading(cell, "EDEDED")
        set_cell_border(cell)
        set_cell_margins(cell)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run(heading).bold = True
    set_repeat_table_header(table.rows[0])
    for left, right in rows:
        cells = table.add_row().cells
        for i, value in enumerate((left, right)):
            cells[i].width = widths[i]
            set_cell_border(cells[i], color="D9D9D9", size="4")
            set_cell_margins(cells[i], top=80, bottom=80)
            p = cells[i].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT if i == 1 else WD_ALIGN_PARAGRAPH.LEFT
            add_runs_with_italics(p, value)
    doc.add_paragraph()


def add_lettered_steps(doc, steps):
    for idx, step in enumerate(steps):
        letter = chr(ord("a") + idx)
        p = doc.add_paragraph(style="List Manual")
        p.paragraph_format.left_indent = Cm(0.9)
        p.paragraph_format.first_line_indent = Cm(-0.5)
        run = p.add_run(f"{letter}. ")
        run.bold = False
        add_runs_with_italics(p, step)


def add_status_lines(doc, rows):
    table = doc.add_table(rows=1, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    widths = [Inches(1.8), Inches(4.4)]
    for i, heading in enumerate(("Status", "Keterangan")):
        cell = table.rows[0].cells[i]
        cell.width = widths[i]
        set_cell_shading(cell, "EDEDED")
        set_cell_border(cell)
        set_cell_margins(cell)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run(heading).bold = True
    set_repeat_table_header(table.rows[0])
    for status, desc in rows:
        cells = table.add_row().cells
        for i, value in enumerate((status, desc)):
            cells[i].width = widths[i]
            set_cell_border(cells[i], color="D9D9D9", size="4")
            set_cell_margins(cells[i], top=90, bottom=90)
            p = cells[i].paragraphs[0]
            add_runs_with_italics(p, value)
    doc.add_paragraph()


def configure_document(doc):
    section = doc.sections[0]
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)
    section.header_distance = Inches(0.492)
    section.footer_distance = Inches(0.492)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.10

    for name, size, color, before, after in [
        ("Heading 1", 16, "2E74B5", 16, 8),
        ("Heading 2", 13, "2E74B5", 12, 6),
        ("Heading 3", 12, "1F4D78", 8, 4),
    ]:
        style = styles[name]
        style.font.name = "Calibri"
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = RGBColor.from_string(color)
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.keep_with_next = True

    caption = styles["Caption"]
    caption.font.name = "Calibri"
    caption.font.size = Pt(10)
    caption.font.italic = False
    caption.font.color.rgb = RGBColor(0, 0, 0)
    caption.paragraph_format.space_before = Pt(0)
    caption.paragraph_format.space_after = Pt(8)

    if "List Manual" not in styles:
        styles.add_style("List Manual", 1)
    list_style = styles["List Manual"]
    list_style.font.name = "Calibri"
    list_style.font.size = Pt(11)
    list_style.paragraph_format.space_after = Pt(4)
    list_style.paragraph_format.line_spacing = 1.167


def build():
    doc = Document()
    configure_document(doc)

    # Cover
    for text, size, bold in [
        ("BUKU PETUNJUK PENGGUNAAN SISTEM", 16, True),
        ("CLIPHUB", 18, True),
    ]:
        p = add_paragraph(doc, text, align=WD_ALIGN_PARAGRAPH.CENTER, bold=bold)
        p.runs[0].font.size = Pt(size)
    for _ in range(4):
        doc.add_paragraph()

    add_paragraph(doc, "Disusun oleh:", align=WD_ALIGN_PARAGRAPH.CENTER)
    add_paragraph(doc, "TIM PENGEMBANG:", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True)
    for member in [
        "1. Mohammad Ariq Baihaqi / 2441070201061",
        "2. Maulidya Afriani / 244107020059",
        "3. Bima Adiwijaya / 244107020022",
        "4. Muhammad Rayhan Zamzami / 244107020027",
        "5. Hanggoro Nursetio Margono / 254107023006",
    ]:
        add_paragraph(doc, member, align=WD_ALIGN_PARAGRAPH.CENTER)
    for _ in range(7):
        doc.add_paragraph()
    add_paragraph(doc, "PROGRAM STUDI D-4 TEKNIK INFORMATIKA", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True)
    add_paragraph(doc, "POLITEKNIK NEGERI MALANG", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True)
    add_paragraph(doc, "2025", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True)
    doc.add_page_break()

    add_paragraph(doc, "DAFTAR ISI", style="Heading 1", align=WD_ALIGN_PARAGRAPH.CENTER)
    add_toc_table(doc, [
        ("DAFTAR ISI", "i"),
        ("DAFTAR GAMBAR", "ii"),
        ("1. PENDAHULUAN", "1"),
        ("2. PROSEDUR", "2"),
        ("a. Masuk Sistem (Login)", "2"),
        ("b. Daftar Akun (Register)", "3"),
        ("c. Mengakses Halaman Utama", "4"),
        ("d. Mengelola Campaign (Brand)", "5"),
        ("e. Top Up Saldo dan Monitoring Escrow (Brand)", "7"),
        ("f. Review Submission Kreator (Brand)", "8"),
        ("g. Mencari, Melihat, dan Bergabung Campaign (Kreator)", "9"),
        ("h. Mengajukan Submission atau Klaim Views (Kreator)", "11"),
        ("i. Menggunakan AI Auto-Clipper (Kreator)", "12"),
        ("j. Mengelola Wallet dan Withdrawal (Kreator)", "14"),
        ("k. Mengelola Data Pengguna (Admin)", "15"),
        ("l. Review Final Submission (Admin)", "17"),
        ("m. Mengelola Withdrawal Kreator (Admin)", "18"),
        ("n. Mengelola Pengaturan dan Broadcast (Admin)", "19"),
        ("o. Mengelola Notifikasi", "20"),
        ("p. Keluar Sistem (Logout)", "21"),
    ])

    doc.add_page_break()
    add_paragraph(doc, "DAFTAR GAMBAR", style="Heading 1", align=WD_ALIGN_PARAGRAPH.CENTER)
    add_toc_table(doc, [
        ("Gambar 1.1 Halaman Login", "2"),
        ("Gambar 1.2 Dashboard Setelah Login", "2"),
        ("Gambar 2.1 Form Register", "3"),
        ("Gambar 2.2 Halaman Pilihan Role Google", "4"),
        ("Gambar 2.3 Halaman Utama ClipHub", "4"),
        ("Gambar 2.4 Dashboard Brand", "5"),
        ("Gambar 2.5 Halaman Daftar Campaign Brand", "5"),
        ("Gambar 2.6 Form Tambah Campaign", "6"),
        ("Gambar 2.7 Halaman Detail Campaign Brand", "6"),
        ("Gambar 2.8 Halaman Finance Brand", "7"),
        ("Gambar 2.9 Pop Up Pembayaran Midtrans", "7"),
        ("Gambar 2.10 Halaman Review Submission Brand", "8"),
        ("Gambar 2.11 Detail Bukti Submission Brand", "8"),
        ("Gambar 2.12 Halaman Marketplace Campaign Kreator", "9"),
        ("Gambar 2.13 Halaman Detail Campaign Kreator", "10"),
        ("Gambar 2.14 Halaman Submission Kreator", "11"),
        ("Gambar 2.15 Form Klaim Views", "11"),
        ("Gambar 2.16 Halaman AI Auto-Clipper", "12"),
        ("Gambar 2.17 Riwayat Hasil Clip", "13"),
        ("Gambar 2.18 Halaman Finance Kreator", "14"),
        ("Gambar 2.19 Form Withdrawal Kreator", "14"),
        ("Gambar 2.20 Halaman Manajemen User Admin", "15"),
        ("Gambar 2.21 Form Tambah/Edit User Admin", "16"),
        ("Gambar 2.22 Halaman Review Submission Admin", "17"),
        ("Gambar 2.23 Halaman Withdrawal Admin", "18"),
        ("Gambar 2.24 Halaman Pengaturan Admin", "19"),
        ("Gambar 2.25 Halaman Broadcast Admin", "20"),
        ("Gambar 2.26 Dropdown Notifikasi", "20"),
        ("Gambar 2.27 Tombol Logout", "21"),
        ("Gambar 2.28 Halaman Utama Setelah Logout", "21"),
    ])

    doc.add_page_break()
    add_paragraph(doc, "1. PENDAHULUAN", style="Heading 1")
    for text in [
        "ClipHub merupakan platform marketplace untuk manajemen dan monetisasi video clipper berbasis Artificial Intelligence (AI). Sistem ini dirancang untuk menghubungkan Brand dan Kreator dalam satu layanan terintegrasi. Melalui ClipHub, Brand dapat membuat campaign promosi, menyediakan brief, menentukan anggaran, serta melakukan review terhadap konten yang dikirimkan oleh Kreator.",
        "Dalam proses promosi digital, koordinasi antara Brand dan Kreator sering dilakukan secara manual melalui aplikasi komunikasi terpisah. Cara tersebut dapat menimbulkan kendala, seperti sulitnya memantau status campaign, menghitung imbalan berdasarkan views, menyimpan bukti analytics, serta mengelola pembayaran secara transparan. ClipHub dikembangkan untuk menyatukan proses tersebut dalam satu aplikasi berbasis web.",
        "ClipHub menyediakan tiga jenis peran pengguna, yaitu Admin, Brand, dan Kreator. Brand dapat mengelola campaign dan saldo deposit. Kreator dapat mencari campaign, bergabung, mengirim klaim views, melakukan withdrawal, serta menggunakan fitur AI Auto-Clipper untuk membantu pembuatan klip video. Admin berperan mengelola pengguna, memantau transaksi, melakukan persetujuan akhir terhadap submission, mengelola withdrawal, dan mengirim pengumuman kepada pengguna.",
        "Manual Book ini disusun sebagai panduan penggunaan sistem ClipHub bagi seluruh pengguna. Dokumen ini berisi penjelasan fitur serta langkah-langkah penggunaan sistem agar pengguna dapat mengoperasikan website ClipHub dengan baik sesuai peran masing-masing.",
    ]:
        add_paragraph(doc, text)

    add_paragraph(doc, "2. PROSEDUR", style="Heading 1")

    sections = [
        ("a. MASUK SISTEM (LOGIN)",
         ["Sebelum menggunakan fitur yang tersedia pada aplikasi ClipHub, pengguna harus melakukan login terlebih dahulu. Login digunakan untuk mengidentifikasi pengguna dan memberikan hak akses sesuai peran akun, yaitu Admin, Brand, atau Kreator."],
         [("Gambar 1.1 Halaman Login", [
             "Buka aplikasi browser pada perangkat yang digunakan, seperti Google Chrome, Mozilla Firefox, Microsoft Edge, Safari, atau browser lainnya.",
             "Ketikkan alamat URL website ClipHub pada kolom address bar browser.",
             "Tekan tombol Enter, kemudian sistem akan menampilkan halaman utama ClipHub.",
             "Klik tombol Login atau Masuk yang tersedia pada halaman utama.",
         ]),
          ("Gambar 1.2 Dashboard Setelah Login", [
             "Masukkan email dan password yang telah terdaftar.",
             "Apabila ingin sesi login tetap tersimpan, centang pilihan Remember Me jika tersedia.",
             "Klik tombol Login.",
             "Jika email dan password benar, sistem akan mengarahkan pengguna ke dashboard sesuai peran akun. Admin diarahkan ke Admin Dashboard, Brand diarahkan ke Brand Dashboard, dan Kreator diarahkan ke Kreator Dashboard.",
             "Jika data login salah, sistem akan menampilkan pesan bahwa email atau kata sandi tidak cocok.",
          ])]),
        ("b. DAFTAR AKUN (REGISTER)",
         ["Pengguna yang belum memiliki akun dapat melakukan pendaftaran melalui fitur Register. Pada sistem ClipHub, pendaftaran mandiri tersedia untuk dua peran, yaitu Brand dan Kreator. Akun Admin dibuat atau dikelola melalui halaman manajemen pengguna oleh Admin.",
          "Daftar akun melalui Form Register:"],
         [("Gambar 2.1 Form Register", [
             "Buka halaman utama ClipHub melalui browser.",
             "Klik tombol Register atau Daftar.",
             "Sistem akan menampilkan formulir pendaftaran akun.",
             "Isi data yang diperlukan, yaitu nama lengkap, email, peran akun, password, dan konfirmasi password.",
             "Pilih peran Kreator jika ingin bergabung sebagai pembuat konten.",
             "Pilih peran Brand jika ingin membuat campaign dan bekerja sama dengan Kreator.",
             "Pastikan password minimal terdiri dari 8 karakter.",
             "Klik tombol Create Account atau Register.",
             "Jika data valid, akun akan dibuat dan pengguna diarahkan ke dashboard sesuai peran yang dipilih.",
             "Jika email sudah digunakan atau data tidak valid, sistem akan menampilkan pesan kesalahan pada form.",
         ]),
          ("Gambar 2.2 Halaman Pilihan Role Google", [
             "Pada halaman login atau register, klik tombol masuk menggunakan Google apabila tersedia.",
             "Pilih akun Google yang ingin digunakan.",
             "Jika akun Google belum memiliki peran di ClipHub, sistem akan menampilkan halaman pemilihan peran.",
             "Pilih peran Brand atau Kreator sesuai kebutuhan.",
             "Klik tombol untuk menyimpan pilihan peran.",
             "Sistem akan membuat sesi login dan mengarahkan pengguna ke dashboard sesuai peran.",
          ])]),
        ("c. MENGAKSES HALAMAN UTAMA",
         ["Halaman utama ClipHub dapat diakses tanpa login. Halaman ini berisi informasi umum mengenai platform, manfaat untuk Brand dan Kreator, serta navigasi menuju halaman login, register, halaman untuk Kreator, dan halaman untuk Brand."],
         [("Gambar 2.3 Halaman Utama ClipHub", [
             "Buka URL website ClipHub melalui browser.",
             "Sistem akan menampilkan landing page ClipHub.",
             "Gunakan menu navigasi untuk membuka halaman Untuk Kreator atau Untuk Brand.",
             "Klik Login untuk masuk ke akun yang sudah terdaftar.",
             "Klik Register untuk membuat akun baru.",
         ])]),
        ("d. MENGELOLA CAMPAIGN (BRAND)",
         ["Brand dapat membuat, melihat, mengedit, menghapus, atau membatalkan campaign melalui halaman Campaign. Campaign digunakan untuk memberikan brief pekerjaan kepada Kreator, menentukan platform, anggaran, deadline, jumlah slot, serta imbalan per 1.000 views.",
          "Melihat Dashboard Brand:"],
         [("Gambar 2.4 Dashboard Brand", [
             "Login menggunakan akun Brand.",
             "Sistem akan mengarahkan pengguna ke Brand Dashboard.",
             "Dashboard menampilkan ringkasan aktivitas Brand, seperti campaign, saldo, dan informasi submission.",
         ]),
          ("Gambar 2.5 Halaman Daftar Campaign Brand", [
             "Pada sidebar atau menu Brand, klik menu Campaign.",
             "Sistem akan menampilkan daftar campaign milik Brand.",
             "Gunakan kolom pencarian untuk mencari campaign berdasarkan judul.",
             "Gunakan filter status untuk menampilkan semua campaign, campaign aktif, campaign selesai, atau draft.",
         ]),
          ("Gambar 2.6 Form Tambah Campaign", [
             "Pada halaman Campaign, klik tombol Create Campaign atau Tambah Campaign.",
             "Sistem akan menampilkan form pembuatan campaign.",
             "Isi data campaign, yaitu judul campaign, tipe campaign, jumlah slot, thumbnail, deskripsi singkat, brief lengkap, hal yang tidak boleh dilakukan, link asset jika ada, deadline, panjang video, link referensi, platform, anggaran, dan harga per 1.000 views.",
             "Pastikan saldo Brand mencukupi apabila campaign akan langsung diaktifkan.",
             "Pilih simpan sebagai draft jika campaign belum ingin dipublikasikan.",
             "Pilih luncurkan atau aktifkan campaign jika campaign sudah siap dikerjakan oleh Kreator.",
             "Klik tombol Simpan.",
             "Jika data valid, campaign akan tersimpan. Jika campaign aktif, anggaran akan ditahan sebagai escrow.",
             "Jika saldo tidak mencukupi, sistem akan menampilkan pesan agar Brand melakukan top up terlebih dahulu.",
         ]),
          ("Gambar 2.7 Halaman Detail Campaign Brand", [
             "Pada halaman daftar campaign, klik salah satu campaign.",
             "Sistem menampilkan detail campaign, termasuk brief, deadline, anggaran, status, dan submission yang berkaitan.",
             "Untuk mengedit campaign, klik tombol Edit pada campaign yang ingin diperbarui, ubah data yang diperlukan, lalu klik Simpan Perubahan.",
             "Campaign yang sudah selesai tidak dapat diedit.",
             "Campaign draft yang belum memiliki submission dapat dihapus.",
             "Campaign aktif tidak dapat langsung dihapus dan harus dibatalkan melalui fitur Batalkan Campaign.",
             "Jika campaign dibatalkan, submission yang belum final akan ditolak dan sisa escrow dikembalikan ke saldo Brand.",
         ])]),
        ("e. TOP UP SALDO DAN MONITORING ESCROW (BRAND)",
         ["Brand memerlukan saldo untuk menjalankan campaign aktif. Saldo dapat ditambahkan melalui fitur top up menggunakan payment gateway Midtrans. Saat campaign aktif dibuat, anggaran campaign akan ditahan sebagai escrow agar dana pembayaran kepada Kreator lebih terkontrol."],
         [("Gambar 2.8 Halaman Finance Brand", [
             "Login sebagai Brand.",
             "Klik menu Finance.",
             "Sistem menampilkan saldo Brand, nilai escrow, dan riwayat deposit.",
             "Masukkan nominal top up pada form yang tersedia. Minimal top up adalah Rp 10.000.",
             "Klik tombol Top Up.",
         ]),
          ("Gambar 2.9 Pop Up Pembayaran Midtrans", [
             "Sistem akan membuat data deposit dengan status pending dan menampilkan pop up pembayaran Midtrans.",
             "Pilih metode pembayaran yang tersedia pada Midtrans.",
             "Selesaikan pembayaran sesuai instruksi.",
             "Jika pembayaran berhasil, status deposit berubah menjadi success dan saldo Brand bertambah.",
             "Jika pembayaran gagal, dibatalkan, atau kedaluwarsa, status deposit akan diperbarui sesuai respons payment gateway.",
         ])]),
        ("f. REVIEW SUBMISSION KREATOR (BRAND)",
         ["Brand bertugas melakukan review tahap pertama terhadap submission yang dikirim oleh Kreator. Pada tahap ini, Brand memeriksa kesesuaian video, link konten, jumlah views yang diklaim, serta bukti analytics."],
         [("Gambar 2.10 Halaman Review Submission Brand", [
             "Login sebagai Brand.",
             "Klik menu Submissions.",
             "Sistem menampilkan daftar submission dari Kreator untuk campaign milik Brand.",
             "Klik submission yang ingin diperiksa.",
         ]),
          ("Gambar 2.11 Detail Bukti Submission Brand", [
             "Buka bukti analytics melalui tombol Bukti atau Proof.",
             "Periksa apakah link video valid, konten sesuai brief, dan bukti analytics dapat dibaca dengan jelas.",
             "Jika submission sesuai, klik Approve. Status submission berubah dari pending_brand menjadi approved_by_brand dan diteruskan kepada Admin untuk review final.",
             "Jika submission tidak sesuai, klik Reject dan isi alasan penolakan.",
             "Submission yang ditolak oleh Brand akan berubah status menjadi rejected_by_brand.",
             "Brand tidak dapat approve submission apabila estimasi imbalan melebihi sisa anggaran campaign.",
         ])]),
        ("g. MENCARI, MELIHAT, DAN BERGABUNG CAMPAIGN (KREATOR)",
         ["Kreator dapat melihat marketplace campaign yang tersedia, membaca detail brief, lalu bergabung ke campaign yang ingin dikerjakan."],
         [("Gambar 2.12 Halaman Marketplace Campaign Kreator", [
             "Login menggunakan akun Kreator.",
             "Sistem akan mengarahkan pengguna ke Kreator Dashboard.",
             "Klik menu Campaigns atau Marketplace Campaign.",
             "Sistem menampilkan daftar campaign aktif yang masih dapat diklaim.",
             "Perhatikan informasi campaign seperti nama Brand, judul campaign, tipe campaign, rate per 1.000 views, deadline, thumbnail, dan status slot.",
             "Campaign dengan slot tersedia dapat dibuka dan diikuti.",
             "Campaign yang sudah penuh, dana habis, atau melewati deadline tidak dapat diklaim.",
         ]),
          ("Gambar 2.13 Halaman Detail Campaign Kreator", [
             "Klik salah satu campaign pada marketplace.",
             "Sistem menampilkan halaman detail campaign.",
             "Baca brief lengkap, ketentuan yang boleh dan tidak boleh dilakukan, platform, panjang video, imbalan, dan deadline.",
             "Jika tersedia link asset atau referensi, buka link tersebut untuk memahami kebutuhan Brand.",
             "Jika tertarik mengikuti campaign, klik tombol Join atau Bergabung.",
             "Jika berhasil, sistem menyimpan data partisipasi Kreator pada campaign tersebut.",
             "Jika Kreator sudah pernah bergabung, sistem akan menampilkan pesan bahwa pengguna sudah bergabung pada campaign tersebut.",
         ])]),
        ("h. MENGAJUKAN SUBMISSION ATAU KLAIM VIEWS (KREATOR)",
         ["Setelah mengerjakan campaign dan mengunggah konten ke platform yang sesuai, Kreator dapat mengajukan klaim views melalui menu Submission. Klaim ini akan diperiksa oleh Brand terlebih dahulu, kemudian dilanjutkan ke Admin untuk persetujuan akhir."],
         [("Gambar 2.14 Halaman Submission Kreator", [
             "Login sebagai Kreator.",
             "Klik menu Submissions.",
             "Sistem menampilkan daftar submission yang pernah diajukan beserta statusnya.",
             "Perhatikan statistik seperti jumlah pending, approved, rejected, dan total imbalan dari submission yang sudah disetujui Admin.",
         ]),
          ("Gambar 2.15 Form Klaim Views", [
             "Pada halaman Submission, klik tombol Create Submission atau Ajukan Klaim.",
             "Sistem menampilkan form klaim views.",
             "Pilih campaign yang sudah pernah diikuti.",
             "Pilih platform konten, yaitu TikTok, Instagram, atau YouTube.",
             "Masukkan link video yang telah dipublikasikan.",
             "Masukkan jumlah views yang diklaim. Field ini digunakan untuk menghitung estimasi imbalan berdasarkan harga per 1.000 views.",
             "Upload bukti analytics dalam format JPG, JPEG, atau PNG dengan ukuran maksimal 2 MB.",
             "Klik tombol Submit.",
             "Jika data valid dan estimasi imbalan tidak melebihi sisa anggaran campaign, submission akan tersimpan dengan status pending_brand.",
             "Jika estimasi imbalan melebihi sisa anggaran campaign, sistem akan menolak input dan menampilkan informasi batas maksimal views yang dapat diklaim.",
         ])]),
        ("i. MENGGUNAKAN AI AUTO-CLIPPER (KREATOR)",
         ["AI Auto-Clipper merupakan fitur untuk membantu Kreator membuat potongan video dari URL YouTube. Sistem akan membaca transcript atau melakukan transkripsi, memilih momen yang berpotensi menarik, lalu memproses klip sesuai rasio, resolusi, durasi, dan jumlah klip yang dipilih."],
         [("Gambar 2.16 Halaman AI Auto-Clipper", [
             "Login sebagai Kreator.",
             "Klik menu AI Tools atau AI Auto-Clipper.",
             "Sistem menampilkan form pembuatan klip dan riwayat klip.",
             "Masukkan URL video YouTube yang valid.",
             "Pilih rasio video, yaitu 9:16 atau 16:9.",
             "Pilih resolusi, yaitu 480, 720, atau 1080.",
             "Pilih durasi klip, yaitu auto, 15 detik, 30 detik, atau 60 detik.",
             "Pilih jumlah klip yang ingin dibuat, yaitu 1 sampai 5 klip.",
             "Aktifkan pilihan captions jika ingin klip memiliki caption.",
             "Klik tombol Generate atau Process.",
             "Sistem akan memvalidasi URL YouTube dan mengambil transcript dari video.",
         ]),
          ("Gambar 2.17 Riwayat Hasil Clip", [
             "Jika transcript tersedia atau audio berhasil ditranskripsi, sistem akan membuat konsep klip dan memprosesnya melalui queue.",
             "Klip yang sedang diproses akan memiliki status queued atau processing.",
             "Jika proses selesai, status berubah menjadi done dan file klip dapat diakses.",
             "Jika proses gagal, status berubah menjadi failed dan pengguna dapat mencoba kembali dengan video lain.",
             "Pada riwayat klip, Kreator dapat melihat judul klip, hook, rentang timestamp, durasi, rasio, resolusi, skor, status, dan ukuran file.",
             "Kreator dapat menghapus klip yang sudah selesai apabila tidak lagi dibutuhkan.",
             "Kreator dapat membatalkan proses klip yang masih queued atau processing.",
         ])]),
        ("j. MENGELOLA WALLET DAN WITHDRAWAL (KREATOR)",
         ["Kreator dapat memantau saldo, riwayat pemasukan dari campaign, riwayat penarikan dana, serta mengajukan withdrawal melalui halaman Finance."],
         [("Gambar 2.18 Halaman Finance Kreator", [
             "Login sebagai Kreator.",
             "Klik menu Finance.",
             "Sistem menampilkan saldo, pendapatan, dana pending withdrawal, total withdrawal, dan riwayat transaksi.",
             "Gunakan filter All, In, atau Out untuk melihat seluruh transaksi, pemasukan, atau pengeluaran.",
             "Sebelum melakukan withdrawal, pastikan data rekening sudah diisi.",
             "Isi nama bank dan nomor rekening pada form rekening.",
             "Klik Simpan Rekening.",
         ]),
          ("Gambar 2.19 Form Withdrawal Kreator", [
             "Untuk mengajukan withdrawal, masukkan nominal penarikan.",
             "Minimal penarikan adalah Rp 50.000 dan maksimal sesuai saldo yang tersedia.",
             "Klik tombol Withdraw atau Ajukan Penarikan.",
             "Sistem akan membuat data withdrawal dengan status pending.",
             "Saldo Kreator akan dikurangi sementara selama withdrawal menunggu proses Admin.",
             "Admin akan menerima notifikasi permintaan withdrawal.",
             "Jika withdrawal disetujui Admin, status berubah menjadi completed.",
             "Jika withdrawal ditolak Admin, status berubah menjadi rejected dan saldo dikembalikan kepada Kreator.",
         ])]),
        ("k. MENGELOLA DATA PENGGUNA (ADMIN)",
         ["Admin dapat melakukan pengelolaan data pengguna melalui menu Users. Fitur ini mencakup melihat daftar pengguna, mencari pengguna, memfilter berdasarkan peran, menambahkan pengguna baru, melihat detail, mengedit data, dan menghapus pengguna."],
         [("Gambar 2.20 Halaman Manajemen User Admin", [
             "Login menggunakan akun Admin.",
             "Sistem akan mengarahkan pengguna ke Admin Dashboard.",
             "Klik menu Users atau Manajemen Pengguna.",
             "Sistem menampilkan daftar seluruh pengguna yang terdaftar.",
             "Gunakan kolom pencarian untuk mencari pengguna berdasarkan nama atau email.",
             "Gunakan filter peran untuk menampilkan pengguna dengan peran Admin, Brand, atau Kreator.",
             "Halaman juga menampilkan statistik jumlah total user, Kreator, Brand, dan Admin.",
         ]),
          ("Gambar 2.21 Form Tambah/Edit User Admin", [
             "Pada halaman Users, klik tombol Create User atau Tambah Pengguna.",
             "Sistem menampilkan form tambah user.",
             "Isi nama lengkap, email, password, konfirmasi password, peran, saldo awal jika diperlukan, nama bank, dan nomor rekening jika ada.",
             "Klik tombol Simpan.",
             "Jika data valid, pengguna baru akan tersimpan.",
             "Untuk mengedit pengguna, klik tombol Edit pada pengguna yang ingin diperbarui, ubah data yang diperlukan, lalu klik Simpan Perubahan.",
             "Jika tidak ingin mengganti password, kosongkan field password.",
             "Untuk menghapus pengguna, klik tombol Delete atau Hapus, kemudian konfirmasi penghapusan jika sistem menampilkan dialog konfirmasi.",
             "Admin tidak dapat menghapus akun miliknya sendiri.",
         ])]),
        ("l. REVIEW FINAL SUBMISSION (ADMIN)",
         ["Admin melakukan review tahap akhir terhadap submission yang telah disetujui oleh Brand. Persetujuan akhir oleh Admin akan memproses pembayaran imbalan kepada Kreator."],
         [("Gambar 2.22 Halaman Review Submission Admin", [
             "Login sebagai Admin.",
             "Klik menu Submissions.",
             "Sistem menampilkan seluruh submission beserta statusnya.",
             "Gunakan filter status untuk menampilkan submission tertentu, seperti approved_by_brand, approved_by_admin, rejected_by_brand, atau rejected_by_admin.",
             "Klik submission yang ingin diperiksa.",
             "Periksa data Kreator, Brand, campaign, link video, jumlah views, estimasi imbalan, dan bukti analytics.",
             "Jika submission layak disetujui, klik Approve.",
             "Sistem akan memeriksa dana escrow campaign atau saldo Brand.",
             "Jika dana mencukupi, status submission berubah menjadi approved_by_admin dan imbalan ditambahkan ke saldo Kreator.",
             "Jika dana tidak mencukupi, sistem menampilkan pesan kesalahan.",
             "Jika submission tidak layak disetujui, klik Reject dan isi alasan penolakan.",
             "Jika submission sebelumnya sudah disetujui Brand, penolakan oleh Admin akan mengurangi kembali budget_spent pada campaign.",
         ])]),
        ("m. MENGELOLA WITHDRAWAL KREATOR (ADMIN)",
         ["Admin bertugas memproses permintaan withdrawal dari Kreator. Withdrawal dapat disetujui jika data rekening valid dan dana siap dicairkan, atau ditolak jika terdapat kendala."],
         [("Gambar 2.23 Halaman Withdrawal Admin", [
             "Login sebagai Admin.",
             "Klik menu Withdrawals.",
             "Sistem menampilkan daftar permintaan withdrawal dari Kreator.",
             "Gunakan filter status untuk menampilkan withdrawal all, pending, completed, atau rejected.",
             "Gunakan pencarian untuk mencari withdrawal berdasarkan nama Kreator.",
             "Periksa nama Kreator, nominal, nama bank, nomor rekening, nama pemilik rekening, dan status.",
             "Jika withdrawal valid dan sudah dicairkan, klik Approve.",
             "Status withdrawal berubah menjadi completed dan sistem mencatat transaksi pengeluaran.",
             "Jika withdrawal tidak valid, klik Reject.",
             "Status withdrawal berubah menjadi rejected dan saldo dikembalikan kepada Kreator.",
             "Sistem mengirim notifikasi kepada Kreator mengenai hasil proses withdrawal.",
         ])]),
        ("n. MENGELOLA PENGATURAN DAN BROADCAST (ADMIN)",
         ["Admin dapat mengelola pengaturan platform dan mengirim broadcast pengumuman kepada pengguna."],
         [("Gambar 2.24 Halaman Pengaturan Admin", [
             "Login sebagai Admin.",
             "Klik menu Settings.",
             "Sistem menampilkan halaman pengaturan.",
             "Pada tab profil, Admin dapat memperbarui nama, email, dan password.",
             "Pada tab commission, Admin dapat mengatur komisi Brand, komisi Kreator, minimal payout, dan batas maksimal anggaran campaign.",
             "Pada tab maintenance, Admin dapat mengaktifkan atau menonaktifkan maintenance mode serta mengisi pesan maintenance.",
             "Klik Simpan pada bagian pengaturan yang diubah.",
             "Sistem akan menyimpan data pengaturan dan menampilkan pesan berhasil.",
         ]),
          ("Gambar 2.25 Halaman Broadcast Admin", [
             "Klik menu Broadcasts.",
             "Sistem menampilkan form broadcast dan riwayat broadcast.",
             "Isi judul broadcast.",
             "Isi pesan pengumuman.",
             "Pilih tipe broadcast, yaitu info, warning, important, atau promo.",
             "Pilih target penerima, yaitu semua pengguna, Kreator, atau Brand.",
             "Jika ingin menjadwalkan broadcast, isi tanggal dan waktu scheduled_at.",
             "Jika broadcast ingin dikirim langsung, kosongkan jadwal.",
             "Klik tombol Kirim Broadcast.",
             "Sistem akan menyimpan data broadcast dan mengirim notifikasi kepada target penerima jika tidak dijadwalkan.",
             "Admin juga dapat menghapus broadcast dari riwayat.",
         ])]),
        ("o. MENGELOLA NOTIFIKASI",
         ["Fitur notifikasi digunakan untuk memberi informasi kepada pengguna mengenai aktivitas penting pada sistem, seperti campaign baru, pembatalan campaign, submission baru, perubahan status submission, permintaan withdrawal, hasil withdrawal, top up, dan broadcast pengumuman."],
         [("Gambar 2.26 Dropdown Notifikasi", [
             "Login ke sistem sesuai peran masing-masing.",
             "Klik ikon notifikasi pada bagian navbar.",
             "Sistem menampilkan daftar notifikasi terbaru.",
             "Klik salah satu notifikasi untuk membaca informasi lebih lengkap jika tersedia.",
             "Gunakan tombol Mark as Read untuk menandai satu notifikasi sebagai sudah dibaca.",
             "Gunakan tombol Read All atau Tandai Semua Dibaca untuk mengubah seluruh notifikasi menjadi sudah dibaca.",
             "Jumlah notifikasi yang belum dibaca akan diperbarui otomatis.",
         ])]),
        ("p. KELUAR SISTEM (LOGOUT)",
         ["Untuk mengakhiri kegiatan pada aplikasi ClipHub, pengguna dapat menggunakan fitur logout. Logout akan menghapus sesi aktif dan mengarahkan pengguna kembali ke halaman utama."],
         [("Gambar 2.27 Tombol Logout", [
             "Klik menu atau ikon akun yang terdapat pada bagian navbar.",
             "Pilih menu Logout.",
         ]),
          ("Gambar 2.28 Halaman Utama Setelah Logout", [
             "Sistem akan mengakhiri sesi pengguna.",
             "Setelah logout berhasil, sistem mengarahkan pengguna kembali ke halaman utama ClipHub.",
         ])]),
    ]

    for heading, intros, image_groups in sections:
        add_paragraph(doc, heading, style="Heading 2")
        for intro in intros:
            add_paragraph(doc, intro)
        for label, steps in image_groups:
            add_lettered_steps(doc, steps)
            add_image_placeholder(doc, label)
            add_caption(doc, label)
        if heading.startswith("h. "):
            add_paragraph(doc, "Keterangan Status Submission:", style="Heading 3")
            add_status_lines(doc, [
                ("pending_brand", "Submission menunggu review dari Brand."),
                ("approved_by_brand", "Submission sudah disetujui Brand dan menunggu review Admin."),
                ("approved_by_admin", "Submission disetujui final oleh Admin dan imbalan masuk ke saldo Kreator."),
                ("rejected_by_brand", "Submission ditolak oleh Brand."),
                ("rejected_by_admin", "Submission ditolak oleh Admin."),
            ])
        if heading.startswith("i. "):
            add_paragraph(doc, "Catatan:", style="Heading 3")
            add_paragraph(doc, "Fitur AI Auto-Clipper membutuhkan konfigurasi GROQ_API_KEY, yt-dlp, dan ffmpeg agar proses transcript serta pemotongan video dapat berjalan dengan baik.")

    doc.save(OUT)
    print(OUT)


if __name__ == "__main__":
    build()
