import os
import re

# Final 'Hex-Core' icon SVG
LOGO_SVG = '<svg class="logo-icon-svg" viewBox="0 0 24 24"><path d="M12 2l9 4.9v10.2L12 22l-9-4.9V6.9L12 2zm0 6l4 4-4 4-4-4 4-4z"/></svg>'

HEADER_TEMPLATE = """    <!-- ==================== HEADER ==================== -->
    <header class="header" id="header">
        <div class="container header-grid">
            <div class="header-logo">
                <a href="{path_prefix}index.html" class="logo">""" + LOGO_SVG + """<span>LeagueForge</span></a>
            </div>
            <nav class="nav-center" id="main-nav">
                <div class="nav-dropdown">
                    <a class="nav-link {active_home}" id="home-dropdown">Home <span class="chevron">▼</span></a>
                    <div class="dropdown-menu">
                        <a href="{path_prefix}index.html" class="dropdown-item">Home V1</a>
                        <a href="{path_prefix}home-v2.html" class="dropdown-item">Home V2</a>
                    </div>
                </div>
                <a href="{path_prefix}engine.html" class="nav-link {active_engine}">Engine</a>
                <a href="{path_prefix}features.html" class="nav-link {active_features}">Features</a>
                <a href="{path_prefix}pricing.html" class="nav-link {active_pricing}">Pricing</a>
                <a href="{path_prefix}blog.html" class="nav-link {active_blog}">Blog</a>
                <a href="{path_prefix}about.html" class="nav-link {active_about}">About Us</a>
                <a href="{path_prefix}contact.html" class="nav-link {active_contact}">Contact Us</a>
                <a href="{path_prefix}login.html" class="btn btn-sm btn-primary mobile-cta" style="display: none;">Get Started</a>
            </nav>
            <div class="nav-actions-right">
                <button class="btn btn-icon" id="theme-toggle" aria-label="Toggle theme">🌙</button>
                <button class="btn btn-sm btn-ghost" id="rtl-toggle" aria-label="Toggle RTL">RTL</button>
                <a href="{path_prefix}login.html" class="btn btn-sm btn-primary header-cta">Get Started</a>
                <div class="mobile-nav-toggle" id="mobile-nav-toggle" aria-label="Toggle navigation">
                    <span></span><span></span><span></span>
                </div>
            </div>
        </div>
    </header>"""

FOOTER_TEMPLATE = """    <!-- ==================== FOOTER ==================== -->
    <footer class="footer" id="footer">
        <div class="container">
            <div class="footer-main-grid">
                <!-- Brand Segment -->
                <div class="footer-brand">
                    <a href="{path_prefix}index.html" class="logo">""" + LOGO_SVG + """<span>LeagueForge</span></a>
                    <p>High-performance sports management infrastructure for professional leagues and competitive academies.</p>
                    <div class="footer-social">
                        <a href="#" aria-label="Twitter">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/></svg>
                        </a>
                        <a href="#" aria-label="GitHub">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.43.372.823 1.102.823 2.222 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></svg>
                        </a>
                        <a href="#" aria-label="LinkedIn">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.225 0z"/></svg>
                        </a>
                        <a href="#" aria-label="Instagram">
                             <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.163c3.204 0 3.584.012 4.85.07 1.17.054 1.805.249 2.227.412.56.216.96.474 1.38.894.42.42.678.82.894 1.38.163.422.358 1.057.412 2.227.058 1.266.07 1.646.07 4.85s-.012 3.584-.07 4.85c-.054 1.17-.249 1.805-.412 2.227-.216.56-.474.96-.894 1.38-.42.42-.82.678-1.38.894-.422.163-1.057.358-2.227.412-1.266.058-1.646.07-4.85.07M12 0C8.741 0 8.333.014 7.053.072 5.775.132 4.905.333 4.14.63c-.789.306-1.459.717-2.126 1.384S.935 3.35.63 4.14C.333 4.905.131 5.775.072 7.053.012 8.333 0 8.741 0 12s.014 3.667.072 4.947c.06 1.277.261 2.148.558 2.913.306.788.717 1.459 1.384 2.126s1.384 1.078 2.126 1.384c.766.296 1.636.499 2.913.558C8.333 23.986 8.741 24 12 24s3.667-.014 4.947-.072c1.277-.06 2.148-.262 2.913-.558.788-.306 1.459-.718 2.126-1.384s1.078-1.384 1.384-2.126c.296-.765.499-1.636.558-2.913.06-1.28.072-1.687.072-4.947s-.014-3.667-.072-4.947c-.06-1.277-.262-2.149-.558-2.913-.306-.789-.718-1.459-1.384-2.126s-1.384-1.078-2.126-1.384c-.765-.296-1.636-.499-2.913-.558C15.667.014 15.259 0 12 0m0 5.838a6.162 6.162 0 100 12.324 6.162 6.162 0 000-12.324M12 16a4 4 0 110-8 4 4 0 010 8m6.406-11.845a1.44 1.44 0 100 2.881 1.44 1.44 0 000-2.881"/></svg>
                        </a>
                    </div>
                </div>

                <!-- Navigation Columns -->
                <div class="footer-nav-column">
                    <h4 class="footer-heading">Platform</h4>
                    <ul class="footer-links">
                        <li><a href="{path_prefix}index.html" class="{active_home_v1}">Home V1</a></li>
                        <li><a href="{path_prefix}home-v2.html" class="{active_home_v2}">Home V2</a></li>
                        <li><a href="{path_prefix}engine.html" class="{active_engine}">Engine</a></li>
                        <li><a href="{path_prefix}features.html" class="{active_features}">Features</a></li>
                        <li><a href="{path_prefix}pricing.html" class="{active_pricing}">Pricing</a></li>
                        <li><a href="{path_prefix}blog.html" class="{active_blog}">Blog</a></li>
                    </ul>
                </div>

                <div class="footer-nav-column">
                    <h4 class="footer-heading">Company</h4>
                    <ul class="footer-links">
                        <li><a href="{path_prefix}about.html" class="{active_about}">About Us</a></li>
                        <li><a href="{path_prefix}contact.html" class="{active_contact}">Contact Us</a></li>
                        <li><a href="{path_prefix}404.html" class="{active_404}">404 Page</a></li>
                        <li><a href="{path_prefix}coming-soon.html" class="{active_coming_soon}">Coming Soon</a></li>
                    </ul>
                </div>

                <div class="footer-nav-column">
                    <h4 class="footer-heading">Account</h4>
                    <ul class="footer-links">
                        <li><a href="{path_prefix}login.html" class="{active_login}">Login</a></li>
                        <li><a href="{path_prefix}dashboard-user.html" class="{active_dashboard_user}">User Dashboard</a></li>
                        <li><a href="{path_prefix}dashboard-admin.html" class="{active_dashboard_admin}">Admin Dashboard</a></li>
                    </ul>
                </div>

                <!-- Newsletter Segment -->
                <div class="footer-newsletter">
                    <h4 class="footer-heading">Stay Informed</h4>
                    <p>Subscribe to our newsletter for platform updates and sports tech insights.</p>
                    <form class="footer-newsletter-form" id="footer-newsletter-form">
                        <input type="email" placeholder="Email address" required>
                        <button type="submit">Subscribe</button>
                    </form>
                </div>
            </div>

            <div class="footer-bottom">
                <p>&copy; 2026 LeagueForge. Engineered for Excellence.</p>
                <div class="footer-bottom-links">
                    <a href="#">Privacy Policy</a>
                    <a href="#">Terms of Service</a>
                    <a href="#">Cookies</a>
                </div>
            </div>
        </div>
    </footer>"""

FAVICON_TAG = '<link rel="icon" type="image/svg+xml" href="{}assets/images/favicon.svg">'

def process_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    filename = os.path.basename(filepath)
    is_docs = 'documentation' in filepath
    path_prefix = '' if not is_docs else '../pages/'
    head_prefix = '../' # assets is sibling to pages and documentation

    active_states = {
        'active_home': 'active' if filename in ['index.html', 'home-v2.html'] else '',
        'active_home_v1': 'active' if filename == 'index.html' else '',
        'active_home_v2': 'active' if filename == 'home-v2.html' else '',
        'active_engine': 'active' if filename == 'engine.html' else '',
        'active_features': 'active' if filename == 'features.html' else '',
        'active_pricing': 'active' if filename == 'pricing.html' else '',
        'active_blog': 'active' if filename == 'blog.html' or filename.startswith('article-') else '',
        'active_about': 'active' if filename == 'about.html' else '',
        'active_contact': 'active' if filename == 'contact.html' else '',
        'active_404': 'active' if filename == '404.html' else '',
        'active_coming_soon': 'active' if filename == 'coming-soon.html' else '',
        'active_login': 'active' if filename == 'login.html' else '',
        'active_dashboard_user': 'active' if filename == 'dashboard-user.html' else '',
        'active_dashboard_admin': 'active' if filename == 'dashboard-admin.html' else ''
    }

    header = HEADER_TEMPLATE.format(path_prefix=path_prefix, **active_states)
    footer = FOOTER_TEMPLATE.format(path_prefix=path_prefix, **active_states)

    # Theme-specific adjustments
    if filename == 'home-v2.html' and not is_docs:
         header = header.replace('<span>LeagueForge</span>', '<span class="text-accent-v2">LeagueForge</span>')
         footer = footer.replace('<span>LeagueForge</span>', '<span class="text-accent-v2">LeagueForge</span>')

    # Brand name standardization
    content = content.replace('League Forge', 'LeagueForge')
    
    # Replace header and footer
    content = re.sub(r'<!-- =* HEADER =* -->.*?<header.*?</header>', header, content, flags=re.DOTALL | re.IGNORECASE)
    content = re.sub(r'<!-- =* FOOTER =* -->.*?<footer.*?</footer>', footer, content, flags=re.DOTALL | re.IGNORECASE)
    
    # Fallback if no comments found
    if '<header' in content and 'HEADER' not in header: 
         content = re.sub(r'<header.*?</header>', header, content, flags=re.DOTALL | re.IGNORECASE, count=1)
    if '<footer' in content and 'FOOTER' not in footer:
         content = re.sub(r'<footer.*?</footer>', footer, content, flags=re.DOTALL | re.IGNORECASE, count=1)

    # Update Favicon
    favicon_tag = FAVICON_TAG.format(head_prefix)
    if 'favicon.svg' in content:
         content = re.sub(r'<link rel="icon".*?>', favicon_tag, content, flags=re.IGNORECASE)
    else:
        content = re.sub(r'(<head>.*?)(<link rel="stylesheet")', r'\1' + favicon_tag + r'\n    \2', content, flags=re.DOTALL | re.IGNORECASE)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

def main():
    base_dir = r'c:\Users\tejes\Desktop\LeagueForge'
    targets = [
        os.path.join(base_dir, 'pages'),
        os.path.join(base_dir, 'documentation')
    ]

    for target_dir in targets:
        if not os.path.exists(target_dir): continue
        for root, dirs, files in os.walk(target_dir):
            for file in files:
                if file.endswith('.html'):
                    process_file(os.path.join(root, file))
                    print(f"Refactored: {os.path.join(root, file)}")

if __name__ == '__main__':
    main()
