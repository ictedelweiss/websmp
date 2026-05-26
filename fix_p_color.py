import re

def fix_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # The CSS for .facilities-header-col p looks like:
    # .edelweiss-wp-widget .facilities-header-col p {
    #     font-size: 0.9rem;
    #     color: rgba(255, 255, 255, 0.75);
    #     line-height: 1.8;
    # }
    
    # Let's add !important to the color
    content = re.sub(
        r'(color:\s*rgba\(255,\s*255,\s*255,\s*0\.75\))(;)',
        r'\1 !important\2',
        content
    )

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

fix_file('/var/www/html/websmp/index.html')
fix_file('/var/www/html/websmp/single.html')
print("P Color fixed")
