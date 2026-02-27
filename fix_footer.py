import os

html_dir = "c:/Users/tejes/Desktop/LeagueForge/pages"
files = [f for f in os.listdir(html_dir) if f.endswith('.html')]

for f in files:
    path = os.path.join(html_dir, f)
    with open(path, 'r', encoding='utf-8') as file:
        content = file.read()
    
    # Replace the \1 and \3 literals with correct HTML
    new_content = content.replace(r'\1', '<h4 class="footer-heading">Product</h4>\n                    <ul class="footer-links">')
    new_content = new_content.replace(r'\3', '</ul>')
    
    if new_content != content:
        with open(path, 'w', encoding='utf-8') as file:
            file.write(new_content)
        print(f"Fixed {f}")

print("Done.")
