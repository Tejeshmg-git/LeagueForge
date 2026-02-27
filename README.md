# ⚡ LeagueForge

**The ultimate sports league management HTML template.**

Built with pure HTML, CSS, and vanilla JavaScript — no frameworks, no build tools, no dependencies.

---

## 📁 Structure

```
leagueforge/
│
├── assets/
│   ├── css/
│   │   ├── style.css          — Main styles & design system
│   │   ├── dark-mode.css      — Dark theme overrides
│   │   ├── rtl.css            — RTL layout adjustments
│   │   └── responsive.css     — All media queries
│   │
│   ├── js/
│   │   ├── main.js            — Global: theme, RTL, nav, scroll
│   │   └── dashboard.js       — Dashboard: sidebar, sections, tabs
│   │
│   ├── images/                — Image assets
│   └── fonts/                 — Custom fonts
│
├── pages/
│   ├── index.html             — Home V1
│   ├── home-v2.html           — Home V2 (alternative)
│   ├── features.html          — Features
│   ├── pricing.html           — Pricing
│   ├── about.html             — About
│   ├── contact.html           — Contact
│   ├── login.html             — Login / Auth
│   ├── dashboard-user.html    — User Dashboard
│   ├── dashboard-admin.html   — Admin Dashboard
│   ├── 404.html               — Error Page
│   └── coming-soon.html       — Coming Soon
│
├── documentation/
│   ├── installation.html      — Setup guide
│   ├── customization.html     — Theming guide
│   ├── structure-explained.html — Architecture docs
│   └── changelog.html         — Version history
│
├── sitemap.xml
└── README.md
```

---

## 🚀 Quick Start

1. **Download** or clone the repository
2. **Open** `pages/index.html` in your browser
3. For best results, use a local server (e.g., VS Code Live Server)

No build steps. No `npm install`. Just open and go.

---

## ✨ Features

- **11 HTML Pages** — Marketing, Auth, Dashboards, Error, Coming Soon
- **Dark Mode** — Toggle with localStorage persistence
- **RTL Support** — Full RTL layout with one-click toggle
- **Responsive** — 4 breakpoints (1024px, 768px, 576px, 480px)
- **CSS Variables** — 100+ design tokens for easy customization
- **Zero Dependencies** — Pure HTML, CSS, vanilla JS
- **No Inline Styles/Scripts** — Clean separation of concerns
- **SEO Ready** — Meta tags, semantic HTML, sitemap.xml
- **Dashboard** — User & Admin dashboards with sidebar navigation
- **Documentation** — 4 built-in docs pages

---

## 🎨 Customization

Edit CSS custom properties in `assets/css/style.css`:

```css
:root {
  --color-primary: #4F46E5;    /* Your brand color */
  --font-family: 'Inter', sans-serif;
  --border-radius: 10px;
  --container-max: 1200px;
}
```

See `documentation/customization.html` for the full guide.

---

## 📄 License

This template is provided as-is for personal and commercial use.

---

## 🏗️ Version

**v1.0.0** — February 25, 2026
