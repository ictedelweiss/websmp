import re

def remove_block(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    pattern = r'\s*<div class="lang-toggle">\s*<span class="lang-active">ID</span>\s*<span class="lang-sep">\|</span>\s*<span class="lang-other">EN</span>\s*</div>'
    content = re.sub(pattern, '', content)

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

remove_block('/var/www/html/websmp/index.html')
remove_block('/var/www/html/websmp/single.html')
print("Language toggle removed")
