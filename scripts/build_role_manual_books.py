from pathlib import Path
import re

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Cm, Pt, RGBColor


ROOT = Path(__file__).resolve().parents[1]

TEAM = [
    "1. Mohammad Ariq Baihaqi / 2441070201061",
    "2. Maulidya Afriani / 244107020059",
    "3. Bima Adiwijaya / 244107020022",
    "4. Muhammad Rayhan Zamzami / 244107020027",
    "5. Hanggoro Nursetio Margono / 254107023006",
]

ITALIC_TERMS = [
    "Artificial Intelligence", "AI Auto-Clipper", "marketplace", "login", "Login",
    "logout", "Logout", "register", "Register", "dashboard", "Dashboard",
    "campaign", "Campaign", "submission", "Submission", "withdrawal", "Withdrawal",
    "escrow", "Escrow", "brief", "Brief", "views", "Views", "wallet", "Wallet",
    "top up", "Top Up", "payment gateway", "browser", "Browser", "landing page",
    "role", "Role", "email", "password", "Remember Me", "Create Account",
    "Create Campaign", "Create Submission", "Join", "Proof", "Approve", "Reject",
    "pending_brand", "approved_by_brand", "approved_by_admin", "rejected_by_brand",
    "rejected_by_admin", "queued", "processing", "done", "failed", "Midtrans",
    "Google OAuth", "GROQ_API_KEY", "yt-dlp", "ffmpeg", "URL", "JPG", "JPEG", "PNG",
    "Mark as Read", "Read All", "All", "In", "Out", "Settings", "Broadcasts",
]


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def set_cell_border(cell, color="B7B7B7", size="8"):
    tc_pr = cell._tc.get_or_add_tcPr()
    borders = tc_pr.first_child_found_in("w:tcBorders")
    if borders is None:
        borders = OxmlElement("w:tcBorders")
        tc_pr.append(borders)
    for edge in ("top", "left", "bottom", "right"):
        node = borders.find(qn(f"w:{edge}"))
        if node is None:
            node = OxmlElement(f"w:{edge}")
            borders.append(node)
        node.set(qn("w:val"), "single")
        node.set(qn("w:sz"), size)
        node.set(qn("w:space"), "0")
        node.set(qn("w:color"), color)


def set_cell_margins(cell, top=100, start=140, bottom=100, end=140):
    tc_pr = cell._tc.get_or_add_tcPr()
    margins = tc_pr.first_child_found_in("w:tcMar")
    if margins is None:
        margins = OxmlElement("w:tcMar")
        tc_pr.append(margins)
    for side, value in {"top": top, "start": start, "bottom": bottom, "end": end}.items():
        node = margins.find(qn(f"w:{side}"))
        if node is None:
            node = OxmlElement(f"w:{side}")
            margins.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def repeat_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    hdr = OxmlElement("w:tblHeader")
    hdr.set(qn("w:val"), "true")
    tr_pr.append(hdr)


def add_runs(paragraph, text, bold=False):
    if not text:
        return
    pattern = re.compile("(" + "|".join(sorted((re.escape(t) for t in ITALIC_TERMS), key=len, reverse=True)) + ")")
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


def p(doc, text="", style=None, align=None, bold=False):
    para = doc.add_paragraph(style=style)
    if align is not None:
        para.alignment = align
    add_runs(para, text, bold=bold)
    return para


def configure(doc):
    sec = doc.sections[0]
    sec.top_margin = sec.bottom_margin = sec.left_margin = sec.right_margin = Inches(1)
    sec.header_distance = sec.footer_distance = Inches(0.492)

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
    caption.paragraph_format.space_after = Pt(8)

    if "List Manual" not in styles:
        styles.add_style("List Manual", 1)
    list_style = styles["List Manual"]
    list_style.font.name = "Calibri"
    list_style.font.size = Pt(11)
    list_style.paragraph_format.space_after = Pt(4)
    list_style.paragraph_format.line_spacing = 1.167


def toc_table(doc, rows):
    table = doc.add_table(rows=1, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    widths = [Inches(5.6), Inches(0.7)]
    for i, head in enumerate(("Uraian", "Halaman")):
        cell = table.rows[0].cells[i]
        cell.width = widths[i]
        set_cell_shading(cell, "EDEDED")
        set_cell_border(cell)
        set_cell_margins(cell)
        par = cell.paragraphs[0]
        par.alignment = WD_ALIGN_PARAGRAPH.CENTER
        par.add_run(head).bold = True
    repeat_header(table.rows[0])
    for left, right in rows:
        cells = table.add_row().cells
        for i, value in enumerate((left, right)):
            cells[i].width = widths[i]
            set_cell_border(cells[i], "D9D9D9", "4")
            set_cell_margins(cells[i], 80, 120, 80, 120)
            par = cells[i].paragraphs[0]
            par.alignment = WD_ALIGN_PARAGRAPH.RIGHT if i == 1 else WD_ALIGN_PARAGRAPH.LEFT
            add_runs(par, value)
    doc.add_paragraph()


def steps(doc, items):
    for idx, item in enumerate(items):
        para = doc.add_paragraph(style="List Manual")
        para.paragraph_format.left_indent = Cm(0.9)
        para.paragraph_format.first_line_indent = Cm(-0.5)
        para.add_run(f"{chr(ord('a') + idx)}. ")
        add_runs(para, item)


def placeholder(doc, label):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    table.columns[0].width = Inches(5.9)
    cell = table.cell(0, 0)
    cell.width = Inches(5.9)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    set_cell_shading(cell, "F2F2F2")
    set_cell_border(cell)
    set_cell_margins(cell, 180, 160, 180, 160)
    par = cell.paragraphs[0]
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = par.add_run(f"[Tempat gambar: {label}]")
    run.italic = True
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor(89, 89, 89)
    doc.add_paragraph()


def caption(doc, label):
    par = p(doc, label, "Caption", WD_ALIGN_PARAGRAPH.CENTER)
    return par


def status_table(doc, rows):
    table = doc.add_table(rows=1, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    widths = [Inches(1.8), Inches(4.4)]
    for i, head in enumerate(("Status", "Keterangan")):
        cell = table.rows[0].cells[i]
        cell.width = widths[i]
        set_cell_shading(cell, "EDEDED")
        set_cell_border(cell)
        set_cell_margins(cell)
        par = cell.paragraphs[0]
        par.alignment = WD_ALIGN_PARAGRAPH.CENTER
        par.add_run(head).bold = True
    repeat_header(table.rows[0])
    for left, right in rows:
        cells = table.add_row().cells
        for i, value in enumerate((left, right)):
            cells[i].width = widths[i]
            set_cell_border(cells[i], "D9D9D9", "4")
            set_cell_margins(cells[i])
            add_runs(cells[i].paragraphs[0], value)
    doc.add_paragraph()


def cover(doc, role_title):
    for text, size in [("BUKU PETUNJUK PENGGUNAAN SISTEM", 16), (f"CLIPHUB - {role_title.upper()}", 18)]:
        para = p(doc, text, align=WD_ALIGN_PARAGRAPH.CENTER, bold=True)
        para.runs[0].font.size = Pt(size)
    for _ in range(4):
        doc.add_paragraph()
    p(doc, "Disusun oleh:", align=WD_ALIGN_PARAGRAPH.CENTER)
    p(doc, "TIM PENGEMBANG:", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True)
    for member in TEAM:
        p(doc, member, align=WD_ALIGN_PARAGRAPH.CENTER)
    for _ in range(7):
        doc.add_paragraph()
    p(doc, "PROGRAM STUDI D-4 TEKNIK INFORMATIKA", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True)
    p(doc, "POLITEKNIK NEGERI MALANG", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True)
    p(doc, "2025", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True)
    doc.add_page_break()


def write_manual(role_title, filename, intro_paragraphs, sections):
    doc = Document()
    configure(doc)
    cover(doc, role_title)

    toc_rows = [("DAFTAR ISI", "i"), ("DAFTAR GAMBAR", "ii"), ("1. PENDAHULUAN", "1"), ("2. PROSEDUR", "2")]
    for i, sec in enumerate(sections):
        toc_rows.append((sec["heading"].title(), str(2 + i)))
    p(doc, "DAFTAR ISI", "Heading 1", WD_ALIGN_PARAGRAPH.CENTER)
    toc_table(doc, toc_rows)

    doc.add_page_break()
    figure_rows = []
    for sec in sections:
        for fig in sec.get("figures", []):
            figure_rows.append((fig["label"], str(len(figure_rows) + 2)))
    p(doc, "DAFTAR GAMBAR", "Heading 1", WD_ALIGN_PARAGRAPH.CENTER)
    toc_table(doc, figure_rows)

    doc.add_page_break()
    p(doc, "1. PENDAHULUAN", "Heading 1")
    for text in intro_paragraphs:
        p(doc, text)
    p(doc, "2. PROSEDUR", "Heading 1")
    for sec in sections:
        p(doc, sec["heading"], "Heading 2")
        for text in sec.get("intro", []):
            p(doc, text)
        for fig in sec.get("figures", []):
            if fig.get("subheading"):
                p(doc, fig["subheading"], "Heading 3")
            steps(doc, fig["steps"])
            placeholder(doc, fig["label"])
            caption(doc, fig["label"])
        if sec.get("status_rows"):
            p(doc, "Keterangan Status:", "Heading 3")
            status_table(doc, sec["status_rows"])
        if sec.get("note"):
            p(doc, "Catatan:", "Heading 3")
            p(doc, sec["note"])

    out = ROOT / filename
    doc.save(out)
    return out


COMMON_NOTIFICATION = {
    "heading": "f. MENGELOLA NOTIFIKASI",
    "intro": ["Fitur notifikasi digunakan untuk memberikan informasi kepada pengguna mengenai aktivitas penting pada sistem. Notifikasi membantu pengguna mengetahui perubahan status tanpa harus memeriksa setiap halaman secara manual."],
    "figures": [{
        "label": "Gambar 2.10 Dropdown Notifikasi",
        "steps": [
            "Login ke sistem sesuai akun yang digunakan.",
            "Klik ikon notifikasi pada bagian navbar.",
            "Sistem menampilkan daftar notifikasi terbaru.",
            "Klik salah satu notifikasi untuk membaca informasi lebih lengkap jika tersedia.",
            "Gunakan tombol Mark as Read untuk menandai satu notifikasi sebagai sudah dibaca.",
            "Gunakan tombol Read All atau Tandai Semua Dibaca untuk menandai seluruh notifikasi sebagai sudah dibaca.",
        ],
    }],
}

KREATOR_NOTIFICATION = {
    "heading": "g. MENGELOLA NOTIFIKASI",
    "intro": ["Fitur notifikasi digunakan untuk memberikan informasi kepada Kreator mengenai aktivitas penting pada sistem, seperti campaign baru, perubahan status submission, hasil withdrawal, dan broadcast pengumuman."],
    "figures": [{
        "label": "Gambar 2.11 Dropdown Notifikasi Kreator",
        "steps": [
            "Login menggunakan akun Kreator.",
            "Klik ikon notifikasi pada bagian navbar.",
            "Sistem menampilkan daftar notifikasi terbaru.",
            "Klik salah satu notifikasi untuk membaca informasi lebih lengkap jika tersedia.",
            "Gunakan tombol Mark as Read untuk menandai satu notifikasi sebagai sudah dibaca.",
            "Gunakan tombol Read All atau Tandai Semua Dibaca untuk menandai seluruh notifikasi sebagai sudah dibaca.",
        ],
    }],
}


def main():
    admin_sections = [
        {
            "heading": "a. MASUK SISTEM (LOGIN ADMIN)",
            "intro": ["Sebelum menggunakan fitur Admin, pengguna harus melakukan login terlebih dahulu. Akun Admin tidak dibuat melalui registrasi umum, tetapi disediakan oleh pengelola sistem atau dibuat melalui data awal aplikasi."],
            "figures": [
                {"label": "Gambar 1.1 Halaman Login Admin", "steps": [
                    "Buka browser pada perangkat yang digunakan.",
                    "Ketikkan URL website ClipHub pada address bar browser.",
                    "Klik tombol Login atau Masuk.",
                    "Masukkan email dan password akun Admin.",
                    "Klik tombol Login.",
                    "Jika data benar, sistem akan mengarahkan pengguna ke Admin Dashboard.",
                    "Jika data salah, sistem akan menampilkan pesan bahwa email atau kata sandi tidak cocok.",
                ]},
                {"label": "Gambar 1.2 Admin Dashboard", "steps": [
                    "Periksa halaman Admin Dashboard setelah berhasil login.",
                    "Gunakan menu pada sidebar untuk mengakses fitur manajemen pengguna, submission, withdrawal, pengaturan, broadcast, transaksi, dan data campaign.",
                ]},
            ],
        },
        {
            "heading": "b. MENGELOLA DATA PENGGUNA",
            "intro": ["Admin dapat mengelola data pengguna melalui menu Users. Fitur ini mencakup pencarian pengguna, filter berdasarkan peran, penambahan pengguna baru, perubahan data, melihat detail, dan penghapusan data pengguna."],
            "figures": [
                {"label": "Gambar 2.1 Halaman Manajemen User Admin", "steps": [
                    "Klik menu Users atau Manajemen Pengguna.",
                    "Sistem menampilkan daftar seluruh pengguna yang terdaftar.",
                    "Gunakan kolom pencarian untuk mencari pengguna berdasarkan nama atau email.",
                    "Gunakan filter peran untuk menampilkan pengguna dengan peran Admin, Brand, atau Kreator.",
                    "Perhatikan statistik jumlah total user, Kreator, Brand, dan Admin pada halaman tersebut.",
                ]},
                {"label": "Gambar 2.2 Form Tambah atau Edit User", "steps": [
                    "Klik tombol Create User atau Tambah Pengguna untuk menambahkan akun baru.",
                    "Isi nama lengkap, email, password, konfirmasi password, peran, saldo awal jika diperlukan, nama bank, dan nomor rekening jika ada.",
                    "Klik tombol Simpan.",
                    "Untuk mengedit pengguna, klik tombol Edit pada data pengguna, ubah data yang diperlukan, lalu klik Simpan Perubahan.",
                    "Jika tidak ingin mengganti password, kosongkan kolom password.",
                    "Untuk menghapus pengguna, klik tombol Delete atau Hapus, lalu lakukan konfirmasi jika sistem menampilkan dialog konfirmasi.",
                    "Admin tidak dapat menghapus akun miliknya sendiri.",
                ]},
            ],
        },
        {
            "heading": "c. REVIEW FINAL SUBMISSION",
            "intro": ["Admin melakukan review tahap akhir terhadap submission yang telah disetujui oleh Brand. Persetujuan akhir oleh Admin akan memproses pembayaran imbalan kepada Kreator."],
            "figures": [{
                "label": "Gambar 2.3 Halaman Review Submission Admin",
                "steps": [
                    "Klik menu Submissions.",
                    "Sistem menampilkan seluruh submission beserta statusnya.",
                    "Gunakan filter status untuk menampilkan submission tertentu, seperti approved_by_brand, approved_by_admin, rejected_by_brand, atau rejected_by_admin.",
                    "Klik submission yang ingin diperiksa.",
                    "Periksa data Kreator, Brand, campaign, link video, jumlah views, estimasi imbalan, dan bukti analytics.",
                    "Jika submission layak disetujui, klik Approve.",
                    "Sistem memeriksa dana escrow campaign atau saldo Brand.",
                    "Jika dana mencukupi, status submission berubah menjadi approved_by_admin dan imbalan ditambahkan ke saldo Kreator.",
                    "Jika submission tidak layak disetujui, klik Reject dan isi alasan penolakan.",
                ],
            }],
            "status_rows": [
                ("approved_by_brand", "Submission sudah disetujui Brand dan menunggu review Admin."),
                ("approved_by_admin", "Submission disetujui final oleh Admin dan imbalan masuk ke saldo Kreator."),
                ("rejected_by_admin", "Submission ditolak oleh Admin dengan alasan tertentu."),
            ],
        },
        {
            "heading": "d. MENGELOLA WITHDRAWAL KREATOR",
            "intro": ["Admin bertugas memproses permintaan withdrawal dari Kreator. Withdrawal dapat disetujui jika data rekening valid dan dana siap dicairkan, atau ditolak jika terdapat kendala."],
            "figures": [{
                "label": "Gambar 2.4 Halaman Withdrawal Admin",
                "steps": [
                    "Klik menu Withdrawals.",
                    "Sistem menampilkan daftar permintaan withdrawal dari Kreator.",
                    "Gunakan filter status untuk menampilkan withdrawal all, pending, completed, atau rejected.",
                    "Gunakan pencarian untuk mencari withdrawal berdasarkan nama Kreator.",
                    "Periksa nama Kreator, nominal, nama bank, nomor rekening, nama pemilik rekening, dan status.",
                    "Jika withdrawal valid dan sudah dicairkan, klik Approve.",
                    "Status withdrawal berubah menjadi completed dan sistem mencatat transaksi pengeluaran.",
                    "Jika withdrawal tidak valid, klik Reject.",
                    "Status withdrawal berubah menjadi rejected dan saldo dikembalikan kepada Kreator.",
                ],
            }],
        },
        {
            "heading": "e. MENGELOLA PENGATURAN DAN BROADCAST",
            "intro": ["Admin dapat mengelola pengaturan platform dan mengirim broadcast pengumuman kepada pengguna."],
            "figures": [
                {"label": "Gambar 2.5 Halaman Pengaturan Admin", "steps": [
                    "Klik menu Settings.",
                    "Pada tab profil, Admin dapat memperbarui nama, email, dan password.",
                    "Pada tab commission, Admin dapat mengatur komisi Brand, komisi Kreator, minimal payout, dan batas maksimal anggaran campaign.",
                    "Pada tab maintenance, Admin dapat mengaktifkan atau menonaktifkan maintenance mode serta mengisi pesan maintenance.",
                    "Klik Simpan pada bagian pengaturan yang diubah.",
                ]},
                {"label": "Gambar 2.6 Halaman Broadcast Admin", "steps": [
                    "Klik menu Broadcasts.",
                    "Isi judul broadcast dan pesan pengumuman.",
                    "Pilih tipe broadcast, yaitu info, warning, important, atau promo.",
                    "Pilih target penerima, yaitu semua pengguna, Kreator, atau Brand.",
                    "Jika ingin menjadwalkan broadcast, isi tanggal dan waktu scheduled_at.",
                    "Jika broadcast ingin dikirim langsung, kosongkan jadwal.",
                    "Klik tombol Kirim Broadcast.",
                    "Sistem menyimpan data broadcast dan mengirim notifikasi kepada target penerima jika tidak dijadwalkan.",
                ]},
            ],
        },
        KREATOR_NOTIFICATION,
        {
            "heading": "g. KELUAR SISTEM (LOGOUT)",
            "intro": ["Untuk mengakhiri penggunaan aplikasi ClipHub, Admin dapat menggunakan fitur logout. Logout akan menghapus sesi aktif dan mengarahkan pengguna kembali ke halaman utama."],
            "figures": [{"label": "Gambar 2.11 Tombol Logout Admin", "steps": [
                "Klik menu atau ikon akun pada bagian navbar.",
                "Pilih menu Logout.",
                "Sistem mengakhiri sesi Admin.",
                "Setelah logout berhasil, sistem mengarahkan pengguna kembali ke halaman utama ClipHub.",
            ]}],
        },
    ]

    brand_sections = [
        {
            "heading": "a. DAFTAR AKUN BRAND (REGISTER)",
            "intro": ["Brand yang belum memiliki akun dapat melakukan pendaftaran melalui halaman Register. Akun Brand digunakan untuk membuat campaign, mengelola saldo, dan melakukan review terhadap submission Kreator."],
            "figures": [
                {"label": "Gambar 1.1 Form Register Brand", "steps": [
                    "Buka halaman utama ClipHub melalui browser.",
                    "Klik tombol Register atau Daftar.",
                    "Sistem menampilkan formulir pendaftaran akun.",
                    "Isi nama lengkap, email, password, dan konfirmasi password.",
                    "Pilih peran Brand pada pilihan role akun.",
                    "Pastikan password minimal terdiri dari 8 karakter.",
                    "Klik tombol Create Account atau Register.",
                    "Jika data valid, sistem membuat akun Brand dan mengarahkan pengguna ke Brand Dashboard.",
                ]},
                {"label": "Gambar 1.2 Pemilihan Role Brand Melalui Google", "steps": [
                    "Pada halaman login atau register, klik tombol masuk menggunakan Google apabila tersedia.",
                    "Pilih akun Google yang ingin digunakan.",
                    "Jika akun belum memiliki peran di ClipHub, sistem menampilkan halaman pemilihan role.",
                    "Pilih role Brand.",
                    "Klik tombol simpan atau lanjutkan.",
                    "Sistem membuat sesi login dan mengarahkan pengguna ke Brand Dashboard.",
                ]},
            ],
        },
        {
            "heading": "b. MASUK SISTEM (LOGIN BRAND)",
            "intro": ["Setelah memiliki akun, Brand harus melakukan login untuk mengakses dashboard dan fitur pengelolaan campaign."],
            "figures": [
                {"label": "Gambar 2.1 Halaman Login Brand", "steps": [
                    "Buka website ClipHub melalui browser.",
                    "Klik tombol Login atau Masuk.",
                    "Masukkan email dan password akun Brand.",
                    "Centang Remember Me jika ingin sesi login tetap tersimpan.",
                    "Klik tombol Login.",
                    "Jika data benar, sistem akan mengarahkan pengguna ke Brand Dashboard.",
                ]},
                {"label": "Gambar 2.2 Brand Dashboard", "steps": [
                    "Periksa tampilan Brand Dashboard setelah berhasil login.",
                    "Gunakan menu pada sidebar untuk mengakses Campaign, Submissions, Finance, Profile, dan Notifikasi.",
                ]},
            ],
        },
        {
            "heading": "c. MENGELOLA CAMPAIGN",
            "intro": ["Brand dapat membuat, melihat, mengedit, menghapus, atau membatalkan campaign melalui halaman Campaign."],
            "figures": [
                {"label": "Gambar 2.3 Halaman Daftar Campaign Brand", "steps": [
                    "Klik menu Campaign.",
                    "Sistem menampilkan daftar campaign milik Brand.",
                    "Gunakan kolom pencarian untuk mencari campaign berdasarkan judul.",
                    "Gunakan filter status untuk menampilkan semua campaign, campaign aktif, campaign selesai, atau draft.",
                ]},
                {"label": "Gambar 2.4 Form Tambah Campaign", "steps": [
                    "Klik tombol Create Campaign atau Tambah Campaign.",
                    "Isi judul campaign, tipe campaign, jumlah slot, thumbnail, deskripsi singkat, brief lengkap, hal yang tidak boleh dilakukan, link asset jika ada, deadline, panjang video, link referensi, platform, anggaran, dan harga per 1.000 views.",
                    "Pastikan saldo Brand mencukupi apabila campaign akan langsung diaktifkan.",
                    "Pilih simpan sebagai draft jika campaign belum ingin dipublikasikan.",
                    "Pilih luncurkan atau aktifkan campaign jika campaign sudah siap dikerjakan oleh Kreator.",
                    "Klik tombol Simpan.",
                    "Jika campaign aktif, anggaran akan ditahan sebagai escrow.",
                ]},
                {"label": "Gambar 2.5 Halaman Detail Campaign Brand", "steps": [
                    "Klik salah satu campaign pada daftar campaign.",
                    "Sistem menampilkan detail campaign, termasuk brief, deadline, anggaran, status, dan submission yang berkaitan.",
                    "Untuk mengedit campaign, klik tombol Edit, ubah data yang diperlukan, lalu klik Simpan Perubahan.",
                    "Campaign yang sudah selesai tidak dapat diedit.",
                    "Campaign draft yang belum memiliki submission dapat dihapus.",
                    "Campaign aktif dapat dibatalkan melalui fitur Batalkan Campaign.",
                ]},
            ],
        },
        {
            "heading": "d. TOP UP SALDO DAN MONITORING ESCROW",
            "intro": ["Brand memerlukan saldo untuk menjalankan campaign aktif. Saldo dapat ditambahkan melalui fitur top up menggunakan payment gateway Midtrans."],
            "figures": [
                {"label": "Gambar 2.6 Halaman Finance Brand", "steps": [
                    "Klik menu Finance.",
                    "Sistem menampilkan saldo Brand, nilai escrow, dan riwayat deposit.",
                    "Masukkan nominal top up pada form yang tersedia. Minimal top up adalah Rp 10.000.",
                    "Klik tombol Top Up.",
                ]},
                {"label": "Gambar 2.7 Pop Up Pembayaran Midtrans", "steps": [
                    "Sistem membuat data deposit dengan status pending dan menampilkan pop up pembayaran Midtrans.",
                    "Pilih metode pembayaran yang tersedia.",
                    "Selesaikan pembayaran sesuai instruksi.",
                    "Jika pembayaran berhasil, status deposit berubah menjadi success dan saldo Brand bertambah.",
                    "Jika pembayaran gagal, dibatalkan, atau kedaluwarsa, status deposit diperbarui sesuai respons payment gateway.",
                ]},
            ],
        },
        {
            "heading": "e. REVIEW SUBMISSION KREATOR",
            "intro": ["Brand bertugas melakukan review tahap pertama terhadap submission yang dikirim oleh Kreator."],
            "figures": [{
                "label": "Gambar 2.8 Halaman Review Submission Brand",
                "steps": [
                    "Klik menu Submissions.",
                    "Sistem menampilkan daftar submission dari Kreator untuk campaign milik Brand.",
                    "Klik submission yang ingin diperiksa.",
                    "Buka bukti analytics melalui tombol Bukti atau Proof.",
                    "Periksa apakah link video valid, konten sesuai brief, dan bukti analytics dapat dibaca dengan jelas.",
                    "Jika submission sesuai, klik Approve. Status submission berubah dari pending_brand menjadi approved_by_brand.",
                    "Jika submission tidak sesuai, klik Reject dan isi alasan penolakan.",
                    "Brand tidak dapat approve submission apabila estimasi imbalan melebihi sisa anggaran campaign.",
                ],
            }],
            "status_rows": [
                ("pending_brand", "Submission menunggu review dari Brand."),
                ("approved_by_brand", "Submission sudah disetujui Brand dan menunggu review Admin."),
                ("rejected_by_brand", "Submission ditolak oleh Brand."),
            ],
        },
        COMMON_NOTIFICATION,
        {
            "heading": "g. KELUAR SISTEM (LOGOUT)",
            "intro": ["Untuk mengakhiri penggunaan aplikasi ClipHub, Brand dapat menggunakan fitur logout."],
            "figures": [{"label": "Gambar 2.11 Tombol Logout Brand", "steps": [
                "Klik menu atau ikon akun pada navbar.",
                "Pilih menu Logout.",
                "Sistem mengakhiri sesi Brand.",
                "Setelah logout berhasil, sistem mengarahkan pengguna kembali ke halaman utama ClipHub.",
            ]}],
        },
    ]

    kreator_sections = [
        {
            "heading": "a. DAFTAR AKUN KREATOR (REGISTER)",
            "intro": ["Kreator yang belum memiliki akun dapat melakukan pendaftaran melalui halaman Register. Akun Kreator digunakan untuk mencari campaign, bergabung ke campaign, mengajukan klaim views, menggunakan AI Auto-Clipper, dan melakukan withdrawal."],
            "figures": [
                {"label": "Gambar 1.1 Form Register Kreator", "steps": [
                    "Buka halaman utama ClipHub melalui browser.",
                    "Klik tombol Register atau Daftar.",
                    "Sistem menampilkan formulir pendaftaran akun.",
                    "Isi nama lengkap, email, password, dan konfirmasi password.",
                    "Pilih peran Kreator pada pilihan role akun.",
                    "Pastikan password minimal terdiri dari 8 karakter.",
                    "Klik tombol Create Account atau Register.",
                    "Jika data valid, sistem membuat akun Kreator dan mengarahkan pengguna ke Kreator Dashboard.",
                ]},
                {"label": "Gambar 1.2 Pemilihan Role Kreator Melalui Google", "steps": [
                    "Pada halaman login atau register, klik tombol masuk menggunakan Google apabila tersedia.",
                    "Pilih akun Google yang ingin digunakan.",
                    "Jika akun belum memiliki peran di ClipHub, sistem menampilkan halaman pemilihan role.",
                    "Pilih role Kreator.",
                    "Klik tombol simpan atau lanjutkan.",
                    "Sistem membuat sesi login dan mengarahkan pengguna ke Kreator Dashboard.",
                ]},
            ],
        },
        {
            "heading": "b. MASUK SISTEM (LOGIN KREATOR)",
            "intro": ["Setelah memiliki akun, Kreator harus melakukan login untuk mengakses marketplace campaign, submission, finance, dan AI Auto-Clipper."],
            "figures": [
                {"label": "Gambar 2.1 Halaman Login Kreator", "steps": [
                    "Buka website ClipHub melalui browser.",
                    "Klik tombol Login atau Masuk.",
                    "Masukkan email dan password akun Kreator.",
                    "Centang Remember Me jika ingin sesi login tetap tersimpan.",
                    "Klik tombol Login.",
                    "Jika data benar, sistem akan mengarahkan pengguna ke Kreator Dashboard.",
                ]},
                {"label": "Gambar 2.2 Kreator Dashboard", "steps": [
                    "Periksa tampilan Kreator Dashboard setelah berhasil login.",
                    "Gunakan menu pada sidebar untuk mengakses Campaigns, Submissions, Finance, AI Tools, dan Notifikasi.",
                ]},
            ],
        },
        {
            "heading": "c. MENCARI, MELIHAT, DAN BERGABUNG CAMPAIGN",
            "intro": ["Kreator dapat melihat marketplace campaign yang tersedia, membaca detail brief, lalu bergabung ke campaign yang ingin dikerjakan."],
            "figures": [
                {"label": "Gambar 2.3 Halaman Marketplace Campaign Kreator", "steps": [
                    "Klik menu Campaigns atau Marketplace Campaign.",
                    "Sistem menampilkan daftar campaign aktif yang masih dapat diklaim.",
                    "Perhatikan informasi campaign seperti nama Brand, judul campaign, tipe campaign, rate per 1.000 views, deadline, thumbnail, dan status slot.",
                    "Campaign dengan slot tersedia dapat dibuka dan diikuti.",
                    "Campaign yang sudah penuh, dana habis, atau melewati deadline tidak dapat diklaim.",
                ]},
                {"label": "Gambar 2.4 Halaman Detail Campaign Kreator", "steps": [
                    "Klik salah satu campaign pada marketplace.",
                    "Sistem menampilkan halaman detail campaign.",
                    "Baca brief lengkap, ketentuan yang boleh dan tidak boleh dilakukan, platform, panjang video, imbalan, dan deadline.",
                    "Jika tersedia link asset atau referensi, buka link tersebut untuk memahami kebutuhan Brand.",
                    "Jika tertarik mengikuti campaign, klik tombol Join atau Bergabung.",
                    "Jika berhasil, sistem menyimpan data partisipasi Kreator pada campaign tersebut.",
                    "Jika Kreator sudah pernah bergabung, sistem menampilkan pesan bahwa pengguna sudah bergabung pada campaign tersebut.",
                ]},
            ],
        },
        {
            "heading": "d. MENGAJUKAN SUBMISSION ATAU KLAIM VIEWS",
            "intro": ["Setelah mengerjakan campaign dan mengunggah konten ke platform yang sesuai, Kreator dapat mengajukan klaim views melalui menu Submission."],
            "figures": [
                {"label": "Gambar 2.5 Halaman Submission Kreator", "steps": [
                    "Klik menu Submissions.",
                    "Sistem menampilkan daftar submission yang pernah diajukan beserta statusnya.",
                    "Perhatikan statistik seperti jumlah pending, approved, rejected, dan total imbalan dari submission yang sudah disetujui Admin.",
                ]},
                {"label": "Gambar 2.6 Form Klaim Views", "steps": [
                    "Pada halaman Submission, klik tombol Create Submission atau Ajukan Klaim.",
                    "Pilih campaign yang sudah pernah diikuti.",
                    "Pilih platform konten, yaitu TikTok, Instagram, atau YouTube.",
                    "Masukkan link video yang telah dipublikasikan.",
                    "Masukkan jumlah views yang diklaim.",
                    "Upload bukti analytics dalam format JPG, JPEG, atau PNG dengan ukuran maksimal 2 MB.",
                    "Klik tombol Submit.",
                    "Jika data valid dan estimasi imbalan tidak melebihi sisa anggaran campaign, submission tersimpan dengan status pending_brand.",
                ]},
            ],
            "status_rows": [
                ("pending_brand", "Submission menunggu review dari Brand."),
                ("approved_by_brand", "Submission sudah disetujui Brand dan menunggu review Admin."),
                ("approved_by_admin", "Submission disetujui final oleh Admin dan imbalan masuk ke saldo Kreator."),
                ("rejected_by_brand", "Submission ditolak oleh Brand."),
                ("rejected_by_admin", "Submission ditolak oleh Admin."),
            ],
        },
        {
            "heading": "e. MENGGUNAKAN AI AUTO-CLIPPER",
            "intro": ["AI Auto-Clipper merupakan fitur untuk membantu Kreator membuat potongan video dari URL YouTube. Sistem akan membaca transcript atau melakukan transkripsi, memilih momen yang berpotensi menarik, lalu memproses klip sesuai pengaturan yang dipilih."],
            "figures": [
                {"label": "Gambar 2.7 Halaman AI Auto-Clipper", "steps": [
                    "Klik menu AI Tools atau AI Auto-Clipper.",
                    "Masukkan URL video YouTube yang valid.",
                    "Pilih rasio video, yaitu 9:16 atau 16:9.",
                    "Pilih resolusi, yaitu 480, 720, atau 1080.",
                    "Pilih durasi klip, yaitu auto, 15 detik, 30 detik, atau 60 detik.",
                    "Pilih jumlah klip yang ingin dibuat, yaitu 1 sampai 5 klip.",
                    "Aktifkan pilihan captions jika ingin klip memiliki caption.",
                    "Klik tombol Generate atau Process.",
                ]},
                {"label": "Gambar 2.8 Riwayat Hasil Clip", "steps": [
                    "Sistem memvalidasi URL YouTube dan mengambil transcript dari video.",
                    "Jika transcript tersedia atau audio berhasil ditranskripsi, sistem membuat konsep klip dan memprosesnya melalui queue.",
                    "Klip yang sedang diproses memiliki status queued atau processing.",
                    "Jika proses selesai, status berubah menjadi done dan file klip dapat diakses.",
                    "Jika proses gagal, status berubah menjadi failed dan pengguna dapat mencoba kembali dengan video lain.",
                    "Kreator dapat menghapus klip yang sudah selesai atau membatalkan proses klip yang masih queued atau processing.",
                ]},
            ],
            "note": "Fitur AI Auto-Clipper membutuhkan konfigurasi GROQ_API_KEY, yt-dlp, dan ffmpeg agar proses transcript serta pemotongan video dapat berjalan dengan baik.",
        },
        {
            "heading": "f. MENGELOLA WALLET DAN WITHDRAWAL",
            "intro": ["Kreator dapat memantau saldo, riwayat pemasukan dari campaign, riwayat penarikan dana, serta mengajukan withdrawal melalui halaman Finance."],
            "figures": [
                {"label": "Gambar 2.9 Halaman Finance Kreator", "steps": [
                    "Klik menu Finance.",
                    "Sistem menampilkan saldo, pendapatan, dana pending withdrawal, total withdrawal, dan riwayat transaksi.",
                    "Gunakan filter All, In, atau Out untuk melihat seluruh transaksi, pemasukan, atau pengeluaran.",
                    "Sebelum melakukan withdrawal, pastikan data rekening sudah diisi.",
                    "Isi nama bank dan nomor rekening pada form rekening.",
                    "Klik Simpan Rekening.",
                ]},
                {"label": "Gambar 2.10 Form Withdrawal Kreator", "steps": [
                    "Masukkan nominal penarikan.",
                    "Minimal penarikan adalah Rp 50.000 dan maksimal sesuai saldo yang tersedia.",
                    "Klik tombol Withdraw atau Ajukan Penarikan.",
                    "Sistem membuat data withdrawal dengan status pending.",
                    "Saldo Kreator dikurangi sementara selama withdrawal menunggu proses Admin.",
                    "Jika withdrawal disetujui Admin, status berubah menjadi completed.",
                    "Jika withdrawal ditolak Admin, status berubah menjadi rejected dan saldo dikembalikan kepada Kreator.",
                ]},
            ],
        },
        COMMON_NOTIFICATION,
        {
            "heading": "h. KELUAR SISTEM (LOGOUT)",
            "intro": ["Untuk mengakhiri penggunaan aplikasi ClipHub, Kreator dapat menggunakan fitur logout."],
            "figures": [{"label": "Gambar 2.12 Tombol Logout Kreator", "steps": [
                "Klik menu atau ikon akun pada navbar.",
                "Pilih menu Logout.",
                "Sistem mengakhiri sesi Kreator.",
                "Setelah logout berhasil, sistem mengarahkan pengguna kembali ke halaman utama ClipHub.",
            ]}],
        },
    ]

    outputs = [
        write_manual(
            "Admin",
            "Manual_Book_ClipHub_Admin.docx",
            [
                "Manual Book ClipHub untuk Admin disusun sebagai panduan penggunaan fitur administrasi pada sistem ClipHub. Admin memiliki hak akses untuk mengelola data pengguna, memantau submission, memproses withdrawal, mengelola pengaturan, serta mengirim broadcast kepada pengguna.",
                "Akun Admin tidak didaftarkan melalui halaman Register umum. Akun Admin disediakan oleh pengelola sistem atau dibuat melalui fitur manajemen pengguna oleh Admin yang telah memiliki hak akses.",
                "Dokumen ini menjelaskan langkah-langkah penggunaan fitur Admin secara sistematis agar proses operasional ClipHub dapat berjalan tertib, aman, dan sesuai dengan alur sistem.",
            ],
            admin_sections,
        ),
        write_manual(
            "Brand",
            "Manual_Book_ClipHub_Brand.docx",
            [
                "Manual Book ClipHub untuk Brand disusun sebagai panduan bagi pemilik campaign dalam menggunakan sistem ClipHub. Brand dapat membuat campaign, mengatur anggaran, melakukan top up saldo, memantau escrow, serta melakukan review tahap pertama terhadap submission Kreator.",
                "Sebelum menggunakan fitur Brand, pengguna perlu memiliki akun Brand. Akun dapat dibuat melalui halaman Register atau melalui login Google yang dilanjutkan dengan pemilihan role Brand.",
                "Dokumen ini menjelaskan langkah-langkah penggunaan fitur Brand secara berurutan agar Brand dapat mengelola campaign dan proses kerja sama dengan Kreator secara efektif.",
            ],
            brand_sections,
        ),
        write_manual(
            "Kreator",
            "Manual_Book_ClipHub_Kreator.docx",
            [
                "Manual Book ClipHub untuk Kreator disusun sebagai panduan bagi pengguna yang berperan sebagai pembuat konten. Kreator dapat mencari campaign, bergabung ke campaign, mengajukan klaim views, menggunakan AI Auto-Clipper, memantau saldo, serta mengajukan withdrawal.",
                "Sebelum menggunakan fitur Kreator, pengguna perlu memiliki akun Kreator. Akun dapat dibuat melalui halaman Register atau melalui login Google yang dilanjutkan dengan pemilihan role Kreator.",
                "Dokumen ini menjelaskan langkah-langkah penggunaan fitur Kreator secara berurutan agar Kreator dapat mengikuti campaign dan mengelola hasil pendapatan dengan baik.",
            ],
            kreator_sections,
        ),
    ]

    for out in outputs:
        print(out)


if __name__ == "__main__":
    main()
