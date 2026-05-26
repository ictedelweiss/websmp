import re

def fix_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Fix in single.html specifically, but also index.html if needed
    # We will replace `.facilities-header-col h2 {` with `.facilities-header-col h2 {\n        color: var(--white) !important;`
    # Also add !important to the p just in case, though p usually inherits better.
    
    content = re.sub(
        r'(\.facilities-header-col h2\s*\{)(.*?)(margin-bottom: 14px;)',
        r'\1\2color: var(--white) !important;\n        \3',
        content, flags=re.DOTALL
    )

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

fix_file('/var/www/html/websmp/index.html')
fix_file('/var/www/html/websmp/single.html')
print("Color fixed")
