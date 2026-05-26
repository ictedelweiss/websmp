def restore():
    # Read the script.js file
    with open('/var/www/html/websmp/js/script.js', 'r', encoding='utf-8') as f:
        js_content = f.read()
    
    # Read single.html
    with open('/var/www/html/websmp/single.html', 'r', encoding='utf-8') as f:
        html_content = f.read()

    # Append the closing div, the script tag, the JS content, and the closing script tag
    html_content = html_content.rstrip() + '\n</div>\n\n<script>\n' + js_content + '\n</script>\n'

    with open('/var/www/html/websmp/single.html', 'w', encoding='utf-8') as f:
        f.write(html_content)

restore()
print("Restored successfully")
