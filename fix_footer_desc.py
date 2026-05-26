import re

def fix_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # The text is split across lines with whitespace in between
    pattern = r'Menjadi lembaga pendidikan terdepan yang menghasilkan generasi berkarakter unggul, berwawasan\s*global, dan berprestasi tinggi\.'
    replacement = 'Becoming a leading educational institution that produces a generation of excellent character, global insight, and high achievement.'

    content = re.sub(pattern, replacement, content)

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

fix_file('/var/www/html/websmp/single.html')
print("Description translated in single.html")
