import re

def fix_file(file_path, is_single=False):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Translate Daftar Sekarang
    content = re.sub(r'Daftar Sekarang\s*<svg', 'Enroll Now\n                    <svg', content)

    # 2. Remove 500+ Siswa Aktif
    pattern_badge = r'\s*<div class="about-badge-float">\s*<span class="big">500\+</span>\s*<span class="small">Siswa Aktif</span>\s*</div>'
    content = re.sub(pattern_badge, '', content)

    # 3. For single.html, remove the duplicated script tag at the bottom
    if is_single:
        # Find the last <script> tag which contains the duplicate JS
        # We know it starts with <script>\n\n    /* =============================================================\n       SMP EDELWEISS SCHOOL — Main JavaScript
        
        dup_script_pattern = r'\n\s*<script>\s*/\* =============================================================\s*SMP EDELWEISS SCHOOL — Main JavaScript.*?</script>\s*$'
        
        content = re.sub(dup_script_pattern, '', content, flags=re.DOTALL)

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

fix_file('/var/www/html/websmp/index.html', False)
fix_file('/var/www/html/websmp/single.html', True)
print("Fixes applied successfully")
