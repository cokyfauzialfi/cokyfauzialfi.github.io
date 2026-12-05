"""Builds the v8 pages from src/: index.html (English), index.id.html (Bahasa Indonesia), the terms and privacy pages
in both languages, and 404.html.  [[english||indonesia]] marks a string in both languages; {{NAME}} a generated block;
{{I:name}} a Phosphor icon (src/icons.json).  Run:  python src/gen.py"""
import json, re, pathlib

# ===== US dollar checkout =====
# False = paused: the "US dollars" button is greyed out and marked "paused", both pages show rupiah prices, a note
# under the plans tells buyers outside Indonesia to email, and the FAQ answer about paying from abroad says the same.
# Set it back to True when Visa and Mastercard payments work again, then run  python src/gen.py
USD_CHECKOUT = False

here = pathlib.Path(__file__).resolve().parent
root = here.parent
ICONS = json.loads((here / 'icons.json').read_text(encoding='utf-8'))

def b(en, id_):
    return f'[[{en}||{id_}]]'
def ic(name, cls='icon'):
    return f'<svg class="{cls}" viewBox="0 0 256 256" fill="currentColor" aria-hidden="true">{ICONS[name]}</svg>'

BENEFITS = [
 ('check-circle', ('Counts that add up', 'Hitungan yang cocok'),
  ('Alir subtracts each stage from the one before and flags any number that does not match, from records identified to studies included.',
   'Alir mengurangkan setiap tahap dari tahap sebelumnya dan menandai angka yang tidak cocok, dari rekaman teridentifikasi sampai studi yang disertakan.')),
 ('tree-structure', ('Six diagram styles, one set of counts', 'Enam gaya diagram, satu set hitungan'),
  ('PRISMA 2020, ROSES, QUOROM, REGEMA and two more, redrawn from the same numbers whenever they change.',
   'PRISMA 2020, ROSES, QUOROM, REGEMA, dan dua lainnya, digambar ulang dari angka yang sama setiap kali berubah.')),
 ('article', ('Text that matches the diagram', 'Teks yang sama dengan diagram'),
  ('The report suggests Methods and Results text and checks the numbers already in your draft against your counts.',
   'Laporan menyarankan teks Metode dan Hasil, lalu memeriksa angka di draf Anda terhadap hitungan Anda.')),
 ('users-three', ('Two reviewers, one ledger', 'Dua penelaah, satu buku catatan'),
  ("Import each reviewer’s decisions from Rayyan, Covidence or a spreadsheet. Alir shows how often you agreed, Cohen’s kappa and the records to discuss.",
   'Impor keputusan tiap penelaah dari Rayyan, Covidence, atau spreadsheet. Alir menunjukkan seberapa sering Anda sepakat, kappa Cohen, dan rekaman yang perlu dibahas.')),
 ('lock-simple', ('Your files stay on your computer', 'Berkas tetap di komputer Anda'),
  ('Projects are saved where you choose. Alir has no internet connection of its own and collects no usage data.',
   'Proyek disimpan di tempat yang Anda pilih. Alir tidak punya sambungan internet sendiri dan tidak mengumpulkan data pemakaian.')),
]
def benefits():
    return '\n'.join(f'''        <li class="card benefit">
          <span class="icon-tile">{ic(i)}</span>
          <h3 class="title-2">{b(*t)}</h3>
          <p class="body-6">{b(*d)}</p>
        </li>''' for i, t, d in BENEFITS)

STEPS = [
 ('file-arrow-up', 'records', ('Import your search results', 'Impor hasil pencarian'),
  ('Alir reads RIS, BibTeX, PubMed and CSV files, removes clear duplicates by rule and asks you about the unclear ones.',
   'Alir membaca berkas RIS, BibTeX, PubMed, dan CSV, menghapus duplikat yang jelas menurut aturan, dan menanyakan pasangan yang meragukan kepada Anda.'),
  ('The Records screen, with duplicates removed and a live preview of the diagram', 'Layar Rekaman, dengan duplikat dihapus dan pratinjau langsung diagram')),
 ('list-checks', 'sankey', ('Record decisions and reasons', 'Catat keputusan dan alasannya'),
  ("Screen in Alir or bring in each reviewer’s decisions. Every exclusion keeps its reason, and the Sankey view shows where each record went.",
   'Saring di Alir atau bawa keputusan tiap penelaah. Setiap eksklusi menyimpan alasannya, dan tampilan Sankey menunjukkan ke mana setiap rekaman pergi.'),
  ('The Sankey view showing where every record went', 'Tampilan Sankey yang menunjukkan ke mana setiap rekaman pergi')),
 ('export', 'report', ('Export the diagram and the report', 'Ekspor diagram dan laporan'),
  ('Choose a diagram style and export it with a report: your counts, suggested Methods and Results text and the checks, ready for Word or PDF.',
   'Pilih gaya diagram lalu ekspor bersama laporan: hitungan, saran teks Metode dan Hasil, serta pemeriksaan, siap untuk Word atau PDF.'),
  ('The Report screen with its export options', 'Layar Laporan dengan pilihan ekspornya')),
]
def steps():
    out = []
    for n, (i, shot, t, d, alt) in enumerate(STEPS, 1):
        out.append(f'''        <li class="step">
          <figure class="shot-card"><div class="shot is-loading"><img src="{b(f"shots/{shot}-en.webp", f"shots/{shot}-id.webp")}" alt="{b(*alt)}" width="1200" height="794" loading="lazy"></div></figure>
          <div class="step__text">
            <p class="step__n caption-3"><span class="icon-tile icon-tile--sm">{ic(i)}</span>{b("Step", "Langkah")} {n}</p>
            <h3 class="title-1">{b(*t)}</h3>
            <p class="body-6">{b(*d)}</p>
          </div>
        </li>''')
    return '\n'.join(out)

MARK = {'Y': 'check', 'P': 'circle-half', 'N': 'minus', 'U': 'question'}
SR = {'Y': ('Yes', 'Ya'), 'P': ('Partly', 'Sebagian'), 'N': ('No', 'Tidak'), 'U': ('Not stated', 'Tidak disebutkan')}
TOOLS = ['Alir', 'Covidence', 'Rayyan', 'DistillerSR', b('PRISMA2020 app', 'Aplikasi PRISMA2020')]
CMP = [
 (('Price', 'Harga'), [('Y', '$35 once', 'Rp499.000 sekali'), ('N', '$339 a year, one review', '$339 per tahun, satu telaah'), ('P', 'Free tier; paid per seat', 'Paket gratis; berbayar per kursi'), ('U', 'Quote on request', 'Harga atas permintaan'), ('Y', 'Free', 'Gratis')]),
 (('Student price', 'Harga mahasiswa'), [('Y', '$15 once', 'Rp199.000 sekali'), ('N', 'No student discount', 'Tanpa diskon mahasiswa'), ('P', 'Academic discount; ask sales', 'Diskon akademik; tanya penjual'), ('P', '$19.95 a month', '$19,95 per bulan'), ('Y', 'Free', 'Gratis')]),
 (('Files on your computer', 'Berkas di komputer Anda'), [('Y', 'Windows desktop app', 'Aplikasi desktop Windows'), ('N', 'Web, in your browser', 'Web, di peramban'), ('N', 'Web and mobile app', 'Web dan aplikasi seluler'), ('N', 'Cloud platform', 'Platform cloud'), ('P', 'Web app, or R package', 'Aplikasi web, atau paket R')]),
 (('Team screening', 'Penyaringan tim'), [('P', 'Imports decisions; agreement and kappa', 'Impor keputusan; kesepakatan dan kappa'), ('Y', 'Unlimited collaborators', 'Kolaborator tanpa batas'), ('Y', 'Yes, with plan limits', 'Ya, dengan batas paket'), ('Y', 'Yes', 'Ya'), ('N', 'No', 'Tidak')]),
 (('Flow diagram', 'Diagram alir'), [('Y', 'Six styles', 'Enam gaya'), ('Y', 'PRISMA', 'PRISMA'), ('P', 'PRISMA, Essential plan up', 'PRISMA, mulai paket Essential'), ('Y', 'PRISMA 2020', 'PRISMA 2020'), ('Y', 'PRISMA 2020', 'PRISMA 2020')]),
 (('Free trial', 'Uji coba gratis'), [('Y', '14 days, every feature', '14 hari, semua fitur'), ('P', 'Try with 500 records', 'Coba dengan 500 rekaman'), ('Y', 'Free plan, no time limit', 'Paket gratis, tanpa batas waktu'), ('P', 'Demo on request', 'Demo atas permintaan'), ('Y', 'Not needed, it is free', 'Tidak perlu, gratis')]),
]
def cmp_rows():
    out = []
    for f, cells in CMP:
        cs = ''.join(f'<span class="cmp__cell body-6 cmp--{m}{" is-me" if i == 0 else ""}" role="cell"><span class="cmp__tool caption-4" aria-hidden="true">{TOOLS[i]}</span>{ic(MARK[m], "icon icon--sm")}<span class="sr-only">{b(*SR[m])}: </span>{b(en, id_)}</span>'
                     for i, (m, en, id_) in enumerate(cells))
        out.append(f'        <div class="cmp__row" role="row"><span class="cmp__feat title-4" role="rowheader">{b(*f)}</span>{cs}</div>')
    return '\n'.join(out)

PLANS = [
 ('student', ('Student', 'Pelajar'), ('For people enrolled in a degree program, such as a master’s or PhD', 'Untuk yang sedang terdaftar di program gelar, misalnya S2 atau S3'), '$15', 'Rp199.000',
  [('Every feature, same as Standard', 'Semua fitur, sama dengan Standar'), ('Order with your university email; we check the domain', 'Pesan dengan email kampus; kami memeriksa domainnya'), ('1 license, up to 2 computers', '1 lisensi, maksimal 2 komputer')]),
 ('standard', ('Standard', 'Standar'), ('For researchers, lecturers and independent reviewers', 'Untuk peneliti, dosen, dan penelaah independen'), '$35', 'Rp499.000',
  [('Every feature', 'Semua fitur'), ('1 license, up to 2 computers', '1 lisensi, maksimal 2 komputer'), ('Key within 3 business days', 'Kunci dalam 3 hari kerja')]),
 ('institution', ('Institution, 5 seats', 'Institusi, 5 pengguna'), ('Five licenses for one lab, department or library', 'Lima lisensi untuk satu lab, departemen, atau perpustakaan'), '$119', 'Rp1.799.000',
  [('Each person gets their own key', 'Setiap orang mendapat kunci sendiri'), ('Order by email with the names of the five users', 'Pesan lewat email dengan nama kelima pengguna'), ('Every feature', 'Semua fitur')]),
]
def plans():
    out = []
    for k, name, who, usd, idr, lines in PLANS:
        best = k == 'standard'
        badge = f'<span class="badge caption-3">{b("For most researchers", "Untuk kebanyakan peneliti")}</span>' if best else ''
        lis = ''.join(f'<li>{ic("check", "icon icon--sm")}<span>{b(*l)}</span></li>' for l in lines)
        out.append(f'''        <article class="card plan{" plan--best" if best else ""}">
          <div class="plan__top"><h3 class="title-1">{b(*name)}</h3>{badge}</div>
          <p class="body-6 muted">{b(*who)}</p>
          <p class="plan__price"><span class="heading-4 num"><span class="p-usd">{usd}</span><span class="p-idr">{idr}</span></span><span class="caption-2 muted">{b("one time", "sekali bayar")}</span></p>
          <div class="plan__buy">
            <a class="btn {"btn--primary" if best else "btn--ghost"} button-md buy" data-plan="{k}" data-kind="full" href="#prices">{b("Order the full version", "Pesan versi lengkap")}</a>
            <a class="btn btn--ghost button-md buy" data-plan="{k}" data-kind="key" href="#prices">{b("Order a key only", "Pesan kunci saja")}</a>
          </div>
          <ul class="ticks body-6">{lis}</ul>
        </article>''')
    return '\n'.join(out)

FAQ = [
 (('Does Alir send my data anywhere?', 'Apakah Alir mengirim data saya ke suatu tempat?'),
  ('No. The app has no internet connection of its own. Your counts, records and reports stay on your computer, and links to articles open in your browser.', 'Tidak. Aplikasi ini tidak punya sambungan internet sendiri. Hitungan, rekaman, dan laporan Anda tetap di komputer Anda, dan tautan ke artikel dibuka di peramban.')),
 (('Why do you need my Machine ID?', 'Mengapa Anda memerlukan ID Mesin saya?'),
  ('Your key is made for your computer. The Machine ID is a code made from your Windows installation. It is not your name and cannot be turned back into one.', 'Kunci Anda dibuat untuk komputer Anda. ID Mesin adalah kode dari instalasi Windows Anda. Itu bukan nama Anda dan tidak dapat dikembalikan menjadi nama.')),
 (('I changed my computer. What now?', 'Saya mengganti komputer. Bagaimana?'),
  ('Email us the new Machine ID with your purchase reference. A license covers up to 2 computers, and we can help you move.', 'Kirim email berisi ID Mesin baru beserta referensi pembelian. Satu lisensi berlaku untuk maksimal 2 komputer, dan kami bisa membantu Anda pindah.')),
 (('What happens after the 14 days if I do not buy?', 'Apa yang terjadi setelah 14 hari bila saya tidak membeli?'),
  ('Alir switches to an export only mode. Your projects are not lost: you can open, view, save and export them. Editing needs a license.', 'Alir beralih ke mode ekspor saja. Proyek Anda tidak hilang: Anda tetap bisa membuka, melihat, menyimpan, dan mengekspornya. Menyunting memerlukan lisensi.')),
 (('Which button should I press?', 'Tombol mana yang harus saya tekan?'),
  ('Order the full version if you have not installed Alir. Order a key only if the trial is already on your computer. Both cost the same and end with the same license key.', 'Pesan versi lengkap bila Anda belum memasang Alir. Pesan kunci saja bila uji coba sudah ada di komputer Anda. Keduanya berharga sama dan berakhir dengan kunci lisensi yang sama.')),
 (('I pressed the wrong button. What now?', 'Saya salah menekan tombol. Bagaimana?'),
  ('No problem. Email us your order number and say which download you need, and we will send you the other link. You do not pay again.', 'Tidak masalah. Kirim email berisi nomor pesanan dan sebutkan unduhan yang Anda perlukan, lalu kami kirimkan tautan lainnya. Anda tidak membayar lagi.')),
 (('Is the installer genuine?', 'Apakah pemasangnya asli?'),
  ('Each release lists the SHA256 checksum of its files. Ask Windows PowerShell for the checksum of your download and compare: the two values must match.', 'Setiap rilis mencantumkan checksum SHA256 berkasnya. Minta Windows PowerShell menghitung checksum unduhan Anda lalu bandingkan: kedua nilai harus sama.')),
 (('Why are there two places to download the trial?', 'Mengapa ada dua tempat untuk mengunduh uji coba?'),
  ('Both give you the same files. The main download is kept on Zenodo, a permanent research archive run by CERN, where every version has a DOI. The backup is on GitHub.', 'Keduanya berisi berkas yang sama. Unduhan utama disimpan di Zenodo, arsip riset permanen yang dikelola CERN, dengan DOI untuk setiap versi. Cadangannya ada di GitHub.')),
 (('Does Alir run on a Mac or on Linux?', 'Apakah Alir berjalan di Mac atau Linux?'),
  ('Not yet. Alir runs on Windows 10 and 11, 64 bit, for now.', 'Belum. Untuk saat ini Alir berjalan di Windows 10 dan 11, 64 bit.')),
 (('Can I get a refund?', 'Bisakah dana saya dikembalikan?'),
  ('Yes, in full within 14 days if you were charged twice, got no key within 3 business days, the key cannot work on 64 bit Windows 10 or 11 within 7 days, or we cannot confirm a Student order. Not for a change of mind.', 'Ya, penuh dalam 14 hari bila Anda ditagih dua kali, tidak menerima kunci dalam 3 hari kerja, kunci tidak dapat berfungsi di Windows 10 atau 11 64 bit dalam 7 hari, atau pesanan Pelajar tidak dapat kami pastikan. Tidak untuk berubah pikiran.')),
 (('Can I pay from outside Indonesia?', 'Bisakah saya membayar dari luar Indonesia?'),
  ('Yes, with a Visa or Mastercard credit card. Checkout runs on Mayar and charges in rupiah, so your bank may show a slightly different amount. Card declined? Email us and we will help.', 'Ya, dengan kartu kredit Visa atau Mastercard. Pembayaran memakai Mayar dan ditagih dalam rupiah, jadi jumlah di bank Anda bisa sedikit berbeda. Kartu ditolak? Kirim email, kami bantu.')
  if USD_CHECKOUT else
  ('Not online for now. Paying in US dollars by Visa or Mastercard is paused. Email us and we will help you order.', 'Untuk sementara belum bisa secara daring. Pembayaran dalam dolar AS dengan Visa atau Mastercard dinonaktifkan sementara. Kirim email, kami bantu pemesanan Anda.')),
]

# the currency switch and the note under the plans, by USD_CHECKOUT
def seg():
    if USD_CHECKOUT:
        return ('<button class="seg__btn button-sm" type="button" data-set-c="idr" aria-pressed="[[false||true]]">[[Rupiah||Rupiah]]</button>\n'
                '          <button class="seg__btn button-sm" type="button" data-set-c="usd" aria-pressed="[[true||false]]">[[US dollars||Dolar AS]]</button>')
    return ('<button class="seg__btn button-sm" type="button" data-set-c="idr" aria-pressed="true">[[Rupiah||Rupiah]]</button>\n'
            '          <button class="seg__btn button-sm" type="button" data-set-c="usd" aria-pressed="false" disabled aria-describedby="usdPaused">'
            '[[US dollars||Dolar AS]] <span class="seg__off caption-4">[[paused||dijeda]]</span></button>')
USD_NOTE = '' if USD_CHECKOUT else ('<span id="usdPaused">[[Paying in US dollars by Visa or Mastercard is paused for now. Outside Indonesia? <a class="js-mail" href="#faq">Email us</a> and we will help you order.'
                                    '||Pembayaran dalam dolar AS dengan Visa atau Mastercard dinonaktifkan sementara. Di luar Indonesia? <a class="js-mail" href="#faq">Kirim email</a>, kami bantu pemesanan Anda.]]</span> ')
def faq():
    return '\n'.join(f'        <article class="faq__item"><h3 class="title-2">{b(*q)}</h3><p class="body-6">{b(*a)}</p></article>' for q, a in FAQ)
def faq_schema(lang):
    k = 0 if lang == 'en' else 1
    return json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q[k], 'acceptedAnswer': {'@type': 'Answer', 'text': a[k]}} for q, a in FAQ]}, ensure_ascii=False, indent=1)

pat = re.compile(r'\[\[(.*?)\|\|(.*?)\]\]', re.S)
def pick(s, lang):
    s = re.sub(r'\{\{I:([a-z-]+)\}\}', lambda m: ic(m.group(1)), s)
    return pat.sub(lambda m: m.group(1) if lang == 'en' else m.group(2), s)

css = (here / 'page.css').read_text(encoding='utf-8')
js = (here / 'page.js').read_text(encoding='utf-8')
src = (here / 'page.html').read_text(encoding='utf-8')
for k, v in {'BENEFITS': benefits(), 'STEPS': steps(), 'CMP_ROWS': cmp_rows(), 'PLANS': plans(), 'FAQ': faq(), 'PAGE_CSS': css, 'PAGE_JS': js,
             'CUR': '[[usd||idr]]' if USD_CHECKOUT else 'idr', 'SEG': seg(), 'USD_NOTE': USD_NOTE}.items():
    src = src.replace('{{' + k + '}}', v)
for lang, name in (('en', 'index.html'), ('id', 'index.id.html')):
    out = pick(src.replace('{{FAQ_SCHEMA}}', faq_schema(lang)), lang)
    left = re.findall(r'\{\{[A-Z_]+\}\}|\[\[', out); assert not left, left
    (root / name).write_text(out, encoding='utf-8'); print('wrote', name)

# the terms and privacy pages, and the 404
legal = (here / 'legal.html').read_text(encoding='utf-8')
for doc in ('terms', 'privacy'):
    body = (here / f'{doc}.html').read_text(encoding='utf-8')
    for lang in ('en', 'id'):
        name = f'{doc}.html' if lang == 'en' else f'{doc}.id.html'
        other = f'{doc}.id.html' if lang == 'en' else f'{doc}.html'
        title = {'terms': b('Alir: terms of use', 'Alir: ketentuan penggunaan'), 'privacy': b('Alir: privacy', 'Alir: privasi')}[doc]
        out = legal.replace('{{TITLE}}', title).replace('{{BODY}}', body).replace('{{PAGE_CSS}}', css).replace('{{OTHER}}', other).replace('{{DOC}}', doc)
        out = pick(out.replace('{{PAGE_JS}}', js), lang)
        (root / name).write_text(out, encoding='utf-8'); print('wrote', name)
nf = (here / '404.html').read_text(encoding='utf-8').replace('{{PAGE_CSS}}', css)
(root / '404.html').write_text(pick(nf, 'en'), encoding='utf-8'); print('wrote 404.html')
