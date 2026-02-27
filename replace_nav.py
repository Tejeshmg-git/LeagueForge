import os
import re

print("Starting replacement...")

html_dir = "c:/Users/tejes/Desktop/LeagueForge/pages"
files = [f for f in os.listdir(html_dir) if f.endswith('.html') and f not in ('dashboard-user.html', 'dashboard-admin.html')]

nav_pattern1 = re.compile(r'<a\s+href="index\.html"\s+class="nav-link(\s+active)?">Home(?: V1)?</a>')
nav_replacement1 = r'''<div class="nav-dropdown">
                    <a href="index.html" class="nav-link dropdown-toggle\1">Home <i class="dropdown-icon">▼</i></a>
                    <div class="dropdown-menu">
                        <a href="index.html" class="dropdown-item">Home V1</a>
                        <a href="home-v2.html" class="dropdown-item">Home V2</a>
                    </div>
                </div>'''

# Footer logic:
# Look for: <ul class="footer-links"> followed by the first <li> which might be Features or Home V1 or Home V2.
# Actually, the easiest way is to find `<ul class="footer-links">` inside `<h4 class="footer-heading">Product</h4>`
# and replace the content.
footer_pattern = re.compile(
    r'(<h4 class="footer-heading">Product</h4>\s*<ul class="footer-links">)(.+?)(</ul>)',
    re.DOTALL
)

def build_new_footer(m):
    # Remove any existing Home V1 / Home V2 links
    inner_lines = m.group(2).split('\n')
    filtered = []
    for line in inner_lines:
        if 'home-v2.html' in line or 'Home V1' in line or 'index.html' in line:
            continue
        filtered.append(line)
        
    filtered_html = '\n'.join(filtered)
    
    new_links = '''
                        <li><span class="footer-links-category">Home</span></li>
                        <li class="footer-link-nested"><a href="index.html">Home V1</a></li>
                        <li class="footer-link-nested"><a href="home-v2.html">Home V2</a></li>'''
    return m.group(1) + new_links + filtered_html + m.group(3)

for f in files:
    path = os.path.join(html_dir, f)
    with open(path, 'r', encoding='utf-8') as file:
        content = file.read()
    
    # Replace header nav
    new_content = nav_pattern1.sub(nav_replacement1, content)
    
    # Replace footer
    # We use a custom substitution function
    new_content = footer_pattern.sub(build_new_footer, new_content)
    
    if new_content != content:
        with open(path, 'w', encoding='utf-8') as file:
            file.write(new_content)
        print(f"Updated {f}")

print("Done.")
