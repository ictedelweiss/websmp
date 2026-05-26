import re

def fix_script(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Replace the starting wrapper
    content = content.replace(
        "document.addEventListener('DOMContentLoaded', function () {",
        "(function() {\n    function initEdelweissWidget() {"
    )

    # Replace the ending wrapper
    # In js/script.js, the file ends with:
    #     /* Extend here if news cards become a carousel */
    # 
    # });
    
    old_end = """    /* Extend here if news cards become a carousel */

});"""
    
    new_end = """    /* Extend here if news cards become a carousel */

    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', initEdelweissWidget);
    } else {
        initEdelweissWidget();
    }
})();"""

    content = content.replace(old_end, new_end)

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

fix_script('/var/www/html/websmp/js/script.js')

def fix_single_html():
    with open('/var/www/html/websmp/js/script.js', 'r', encoding='utf-8') as f:
        js_content = f.read()
    
    with open('/var/www/html/websmp/single.html', 'r', encoding='utf-8') as f:
        html_content = f.read()

    # Find the script block in single.html and replace it entirely
    # The script block starts with <script> and ends with </script> at the bottom.
    pattern = r'<script>\s*/\* =============================================================\s*SMP EDELWEISS SCHOOL — Main JavaScript.*?</script>'
    
    replacement = '<script>\n' + js_content + '\n</script>'
    html_content = re.sub(pattern, replacement, html_content, flags=re.DOTALL)

    with open('/var/www/html/websmp/single.html', 'w', encoding='utf-8') as f:
        f.write(html_content)

fix_single_html()
print("JS fixed")
