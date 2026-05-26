import re

def remove_section(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    pattern = r'\s*<!-- ============================================================\n\s*TESTIMONIALS SECTION\n\s*============================================================ -->\n\s*<section class="testimonials">.*?</section>'
    
    new_content = re.sub(pattern, '', content, flags=re.DOTALL)
    
    if content != new_content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Removed testimonials section from {file_path}")
    else:
        print(f"Testimonials section not found or already removed in {file_path}")

remove_section('/var/www/html/websmp/index.html')
remove_section('/var/www/html/websmp/single.html')
