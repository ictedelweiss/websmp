import re

def fix_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Replacements for multiline answers
    replacements = [
        (
            r'<div class="faq-answer-inner">\s*Pendaftaran gelombang pertama.*?informasi lebih lanjut\.\s*</div>',
            '<div class="faq-answer-inner">The first wave of enrollment starts from October to December. The second wave will open in January depending on seat availability. Please contact us for more information.</div>'
        ),
        (
            r'<div class="faq-answer-inner">\s*Ya, kami menyediakan layanan School Bus.*?biaya layanan antar jemput\.\s*</div>',
            '<div class="faq-answer-inner">Yes, we provide School Bus services for certain areas. Please contact the administration for route information and bus service fees.</div>'
        ),
        (
            r'<div class="faq-answer-inner">\s*Kami memiliki lebih dari 15 klub ekstrakurikuler.*?Olimpiade Sains\)\.\s*</div>',
            '<div class="faq-answer-inner">We have more than 15 extracurricular clubs ranging from Sports (Basketball, Futsal, Swimming), Arts (Music, Dance, Drama), to Academics (Robotics, English Club, Coding, Science Olympiad).</div>'
        ),
        (
            r'<div class="faq-answer-inner">\s*Ya, Edelweiss School menyediakan program beasiswa.*?prosedur pendaftaran beasiswa\.\s*</div>',
            '<div class="faq-answer-inner">Yes, Edelweiss School provides scholarship programs for academic and non-academic achievements. Please check the new student admissions menu for information on scholarship requirements and application procedures.</div>'
        )
    ]

    for old_pattern, new_text in replacements:
        content = re.sub(old_pattern, new_text, content, flags=re.DOTALL)

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

fix_file('/var/www/html/websmp/single.html')
print("Fixed FAQ answers in single.html")
