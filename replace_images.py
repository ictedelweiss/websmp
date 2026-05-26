import os
import re

files_to_update = ['index.html', 'single.html']

for filepath in files_to_update:
    with open(filepath, 'r') as f:
        content = f.read()
    
    # 1. Hero image
    content = content.replace('https://edelweiss.sch.id/wp-content/uploads/2026/05/hero_student.jpg', 'images/hero_image.png')
    
    # 2. About Us image (alt="Suasana ruang kelas SMP Edelweiss")
    # Because of newlines, we use regex.
    content = re.sub(
        r'src="https://edelweiss\.sch\.id/wp-content/uploads/2026/05/facility_classroom\.jpg"(\s+)alt="Suasana ruang kelas SMP Edelweiss"',
        r'src="images/about_image.png"\1alt="Suasana ruang kelas SMP Edelweiss"',
        content
    )
    
    # 3. Academic image (alt="Siswa belajar di laboratorium sains Edelweiss")
    content = re.sub(
        r'src="https://edelweiss\.sch\.id/wp-content/uploads/2026/05/facility_lab\.jpg"(\s+)alt="Siswa belajar di laboratorium sains Edelweiss"',
        r'src="images/academic_image.png"\1alt="Siswa belajar di laboratorium sains Edelweiss"',
        content
    )
    
    # 4. Science laboratory image (alt="Laboratorium Sains SMP Edelweiss")
    content = re.sub(
        r'src="https://edelweiss\.sch\.id/wp-content/uploads/2026/05/facility_lab\.jpg"(\s+)alt="Laboratorium Sains SMP Edelweiss"',
        r'src="images/lab_image.png"\1alt="Laboratorium Sains SMP Edelweiss"',
        content
    )
    
    with open(filepath, 'w') as f:
        f.write(content)

print("Images replaced successfully.")
