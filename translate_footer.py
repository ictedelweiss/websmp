import re

def update_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    replacements = {
        'Menjadi lembaga pendidikan terdepan yang menghasilkan generasi berkarakter unggul, berwawasan global, dan berprestasi tinggi.': 'Becoming a leading educational institution that produces a generation of excellent character, global insight, and high achievement.',
        '<strong class="ft-accent">Alamat:</strong>': '<strong class="ft-accent">Address:</strong>',
        'Kota Bks, Jawa Barat 17412': 'Bekasi City, West Java 17412',
        '<strong class="ft-accent">Telp:</strong>': '<strong class="ft-accent">Phone:</strong>',
        '<h4>Jam Operasional</h4>': '<h4>Operational Hours</h4>',
        '<li>Senin &ndash; Jumat: 07:00 &ndash; 16:00</li>': '<li>Monday &ndash; Friday: 07:00 &ndash; 16:00</li>',
        '<li>Sabtu: 07:00 &ndash; 12:00</li>': '<li>Saturday: 07:00 &ndash; 12:00</li>',
        '<li>Minggu: Tutup</li>': '<li>Sunday: Closed</li>',
        '<p class="newsletter-sub">Daftar untuk update terbaru dari Edelweiss</p>': '<p class="newsletter-sub">Sign up for the latest updates from Edelweiss</p>',
        'placeholder="Email Anda"': 'placeholder="Your Email"',
        '<button type="button">Kirim</button>': '<button type="button">Send</button>'
    }

    for old_text, new_text in replacements.items():
        content = content.replace(old_text, new_text)

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

update_file('/var/www/html/websmp/index.html')
update_file('/var/www/html/websmp/single.html')
print("Footer translated")
