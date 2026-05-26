import re

file_path = '/var/www/html/websmp/single.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace 1: Add id="tentang" to about section
content = content.replace(
    '<section class="about">\n            <div class="section-container about-container">',
    '<section class="about" id="tentang">\n            <div class="section-container about-container">'
)

# Replace 2: Grade 8 description
old_grade8 = """                        <div class="grade-info-text">
                            <h3>Kelas 8 — Eksplorasi &amp; Pengembangan</h3>
                            <p>Di kelas 8, siswa mulai mengeksplorasi minat dan bakat mereka lebih dalam. Program proyek
                                sains, olimpiade, dan kegiatan kepemimpinan semakin diperkuat untuk mengasah kemampuan
                                analitis dan kreativitas siswa.</p>
                            <a href="#" class="btn-primary" style="display:inline-flex;margin-top:16px;">Pelajari Lebih
                                Lanjut &#8594;</a>
                        </div>"""

new_grade8 = """                        <div class="grade-info-text">
                            <h3>Year 8 — Exploration &amp; Development</h3>
                            <p>In Year 8, Students begin to explore their interests and talents in greater depth. The science project programme, competitions and leadership activities are further strengthened to develop students’ analytical skills and creativity.</p>
                        </div>"""
content = content.replace(old_grade8, new_grade8)


# Replace 3: Grade 9 description
old_grade9 = """                        <div class="grade-info-text">
                            <h3>Kelas 9 — Persiapan Menuju SMA</h3>
                            <p>Kelas 9 berfokus pada penguatan akademik menyeluruh untuk menghadapi Ujian Nasional
                                sekaligus mempersiapkan siswa dalam pemilihan jenjang pendidikan selanjutnya. Program
                                bimbingan karir dan konseling akademik tersedia.</p>
                            <a href="#" class="btn-primary" style="display:inline-flex;margin-top:16px;">Pelajari Lebih
                                Lanjut &#8594;</a>
                        </div>"""

new_grade9 = """                        <div class="grade-info-text">
                            <h3>Year 9 — Preparing for Upper Secondary/High School</h3>
                            <p>Year 9 focuses on comprehensive academic reinforcement to prepare students for both national and Pearson examinations, whilst also helping them choose their next stage of education.</p>
                        </div>"""
content = content.replace(old_grade9, new_grade9)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)
print("Updated single.html successfully.")
