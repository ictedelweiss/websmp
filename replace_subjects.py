import re

def update_subjects(file_path, is_single=False):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    indent = "                                " if is_single else "                            "
    new_subjects = f"""
{indent}<span class="subject-tag">Mathematics</span>
{indent}<span class="subject-tag">Integrated Science</span>
{indent}<span class="subject-tag">English</span>
{indent}<span class="subject-tag">Computing</span>
{indent}<span class="subject-tag">Bahasa Indonesia</span>
{indent}<span class="subject-tag">Global Citizenship</span>
{indent}<span class="subject-tag">Music</span>
{indent}<span class="subject-tag">Physical Education</span>
{indent}<span class="subject-tag">Religion</span>
{indent[:-4]}</div>"""

    # We need to replace everything inside <div class="subject-tags">...</div>
    # There are three blocks per file
    
    # We will use regex to find <div class="subject-tags"> and the closing </div>
    pattern = r'<div class="subject-tags">.*?</div>'
    
    # The replacement string will have the opening div as well
    replacement = f'<div class="subject-tags">{new_subjects}'
    
    new_content = re.sub(pattern, replacement, content, flags=re.DOTALL)
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print(f"Updated {file_path}")

update_subjects('/var/www/html/websmp/index.html', is_single=False)
update_subjects('/var/www/html/websmp/single.html', is_single=True)

