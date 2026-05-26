import re

def fix_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    replacements = {
        'images/facility_classroom.png': 'https://edelweiss.sch.id/wp-content/uploads/2026/05/facility_classroom.jpg',
        'images/facility_lab.png': 'https://edelweiss.sch.id/wp-content/uploads/2026/05/facility_lab.jpg',
        'images/facility_sports.png': 'https://edelweiss.sch.id/wp-content/uploads/2026/05/facility_sports.jpg',
        'images/hero_student.png': 'https://edelweiss.sch.id/wp-content/uploads/2026/05/hero_student.jpg',
        'images/logo.png': 'https://edelweiss.sch.id/wp-content/uploads/2026/05/logo-scaled.png',
        'images/news_event1.png': 'https://edelweiss.sch.id/wp-content/uploads/2026/05/news_event1.jpg'
    }

    for old_path, new_path in replacements.items():
        content = content.replace(old_path, new_path)

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

fix_file('/var/www/html/websmp/index.html')
fix_file('/var/www/html/websmp/single.html')
print("URLs updated")
