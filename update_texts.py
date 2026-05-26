import re

def update_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Replacements dictionary
    replacements = {
        '<li><a href="#tentang" class="nav-link">Tentang Kami</a></li>': '<li><a href="#tentang" class="nav-link">About Us</a></li>',
        '<li><a href="#akademik" class="nav-link">Akademik</a></li>': '<li><a href="#akademik" class="nav-link">Academics</a></li>',
        '<li><a href="#fasilitas" class="nav-link">Fasilitas</a></li>': '<li><a href="#fasilitas" class="nav-link">Facilities</a></li>',
        '<li><a href="#kontak" class="nav-link">Hubungi Kami</a></li>': '<li><a href="#kontak" class="nav-link">Contact Us</a></li>',
        '>Daftar Sekarang<': '>Enroll Now<',
        '<h2>Fasilitas</h2>': '<h2>Facilities</h2>',
        '<p>Kami menyediakan fasilitas lengkap dan modern untuk mendukung proses belajar mengajar serta pengembangan minat dan bakat siswa SMP Edelweiss School.</p>': '<p>We provide comprehensive and modern facilities to support the teaching and learning process as well as the development of interests and talents of Edelweiss Middle School students.</p>',
        '>Lihat Semua &#8594;<': '>View All &#8594;<',
        '<h4>Ruang Kelas Interaktif</h4>': '<h4>Interactive Classrooms</h4>',
        '<p>Dilengkapi proyektor dan papan digital</p>': '<p>Equipped with projectors and digital boards</p>',
        '<h4>Laboratorium Sains</h4>': '<h4>Science Laboratory</h4>',
        '<p>Peralatan sains lengkap &amp; modern</p>': '<p>Complete &amp; modern science equipment</p>',
        '<h4>Lapangan Olahraga</h4>': '<h4>Sports Field</h4>',
        '<p>Area olahraga multifungsi outdoor</p>': '<p>Outdoor multifunctional sports area</p>',
        '<h3>Konsultasi Pendaftaran</h3>': '<h3>Enrollment Consultation</h3>',
        '<p>Diskusikan masa depan pendidikan putra-putri Anda bersama kami di SMP Edelweiss School.</p>': '<p>Discuss the educational future of your children with us at SMP Edelweiss School.</p>',
        '<h2>Tanya Jawab</h2>': '<h2>Frequently Asked Questions</h2>',
        '<p>Temukan jawaban atas pertanyaan umum seputar SMP Edelweiss School.</p>': '<p>Find answers to common questions about SMP Edelweiss School.</p>',
        '<span>Kapan masa pendaftaran siswa baru dimulai?</span>': '<span>When does the new student admission period start?</span>',
        '<div class="faq-answer-inner">Pendaftaran gelombang pertama dimulai pada bulan Oktober hingga Desember. Gelombang kedua akan dibuka pada bulan Januari bergantung pada ketersediaan kursi. Silakan hubungi kami untuk informasi lebih lanjut.</div>': '<div class="faq-answer-inner">The first wave of enrollment starts from October to December. The second wave will open in January depending on seat availability. Please contact us for more information.</div>',
        '<span>Apakah ada fasilitas antar jemput (School Bus)?</span>': '<span>Is there a School Bus facility?</span>',
        '<div class="faq-answer-inner">Ya, kami menyediakan layanan School Bus untuk area tertentu. Silakan hubungi bagian administrasi untuk informasi rute dan biaya layanan antar jemput.</div>': '<div class="faq-answer-inner">Yes, we provide School Bus services for certain areas. Please contact the administration for route information and bus service fees.</div>',
        '<span>Bagaimana dengan program ekstrakurikuler di SMP Edelweiss?</span>': '<span>What about the extracurricular programs at SMP Edelweiss?</span>',
        '<div class="faq-answer-inner">Kami memiliki lebih dari 15 klub ekstrakurikuler mulai dari Olahraga (Basket, Futsal, Renang), Seni (Musik, Tari, Drama), hingga Akademik (Robotics, English Club, Coding, Olimpiade Sains).</div>': '<div class="faq-answer-inner">We have more than 15 extracurricular clubs ranging from Sports (Basketball, Futsal, Swimming), Arts (Music, Dance, Drama), to Academics (Robotics, English Club, Coding, Science Olympiad).</div>',
        '<span>Apakah tersedia beasiswa untuk siswa berprestasi?</span>': '<span>Are scholarships available for outstanding students?</span>',
        '<div class="faq-answer-inner">Ya, Edelweiss School menyediakan program beasiswa jalur prestasi akademik dan non-akademik. Silakan cek menu penerimaan siswa baru untuk informasi syarat dan prosedur pendaftaran beasiswa.</div>': '<div class="faq-answer-inner">Yes, Edelweiss School provides scholarship programs for academic and non-academic achievements. Please check the new student admissions menu for information on scholarship requirements and application procedures.</div>'
    }

    for old_text, new_text in replacements.items():
        content = content.replace(old_text, new_text)

    # Regex to remove "Berita & Artikel" menu item
    content = re.sub(r'\s*<li><a href="#berita" class="nav-link">Berita &amp; Artikel</a></li>', '', content)
    
    # Regex to remove News & Events section
    pattern_news = r'\s*<!-- ============================================================\n\s*NEWS & EVENTS SECTION\n\s*============================================================ -->\n\s*<section class="news" id="berita">.*?</section>'
    content = re.sub(pattern_news, '', content, flags=re.DOTALL)

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

update_file('/var/www/html/websmp/index.html')
update_file('/var/www/html/websmp/single.html')
print("Updated successfully")
