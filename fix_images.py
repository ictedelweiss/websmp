import os

files_to_update = ['index.html', 'single.html']

for filepath in files_to_update:
    with open(filepath, 'r') as f:
        content = f.read()
    
    # 1. Hero image
    content = content.replace('https://edelweiss.sch.id/wp-content/uploads/2026/05/hero_student.jpg', 'images/hero_image.png')
    
    # 2. About Us image
    # In index.html: alt="Suasana ruang kelas SMP Edelweiss"
    # In single.html: alt="Suasana ruang kelas SMP Edelweiss"
    content = content.replace('src="https://edelweiss.sch.id/wp-content/uploads/2026/05/facility_classroom.jpg" alt="Suasana ruang kelas SMP Edelweiss"', 'src="images/about_image.png" alt="Suasana ruang kelas SMP Edelweiss"')
    # Wait, in single.html it's on a different line! Let's be careful.
    
    with open(filepath, 'w') as f:
        f.write(content)
