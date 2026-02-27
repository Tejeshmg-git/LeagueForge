/* ============================================
   LeagueForge — Main Global JavaScript
   ============================================
   Handles: Theme toggle, RTL toggle, header
   scroll, mobile navigation.
   -------------------------------------------- */

(function () {
    'use strict';

    /* --------------------------------------------------
       1. Theme Toggle (Light / Dark)
       -------------------------------------------------- */
    const THEME_KEY = 'leagueforge-theme';

    function getStoredTheme() {
        return localStorage.getItem(THEME_KEY) || 'light';
    }

    function applyTheme(theme) {
        document.documentElement.setAttribute('data-theme', theme);
        localStorage.setItem(THEME_KEY, theme);

        // Update toggle button icon if present
        const toggleBtn = document.getElementById('theme-toggle');
        if (toggleBtn) {
            toggleBtn.setAttribute('aria-label', theme === 'dark' ? 'Switch to light mode' : 'Switch to dark mode');
            toggleBtn.textContent = theme === 'dark' ? '☀️' : '🌙';
        }
    }

    function initTheme() {
        applyTheme(getStoredTheme());

        const toggleBtn = document.getElementById('theme-toggle');
        if (toggleBtn) {
            toggleBtn.addEventListener('click', function () {
                const current = document.documentElement.getAttribute('data-theme') || 'light';
                applyTheme(current === 'dark' ? 'light' : 'dark');
            });
        }
    }

    /* --------------------------------------------------
       2. RTL Toggle
       -------------------------------------------------- */
    const RTL_KEY = 'leagueforge-dir';

    function getStoredDir() {
        return localStorage.getItem(RTL_KEY) || 'ltr';
    }

    function applyDir(dir) {
        document.documentElement.setAttribute('dir', dir);
        localStorage.setItem(RTL_KEY, dir);

        const toggleBtn = document.getElementById('rtl-toggle');
        if (toggleBtn) {
            toggleBtn.setAttribute('aria-label', dir === 'rtl' ? 'Switch to LTR' : 'Switch to RTL');
            toggleBtn.textContent = dir === 'rtl' ? 'LTR' : 'RTL';
        }
    }

    function initRTL() {
        applyDir(getStoredDir());

        const toggleBtn = document.getElementById('rtl-toggle');
        if (toggleBtn) {
            toggleBtn.addEventListener('click', function () {
                const current = document.documentElement.getAttribute('dir') || 'ltr';
                applyDir(current === 'rtl' ? 'ltr' : 'rtl');
            });
        }
    }



    /* --------------------------------------------------
       4. Mobile Navigation
       -------------------------------------------------- */
    function initMobileNav() {
        const toggle = document.querySelector('.mobile-nav-toggle');
        const nav = document.querySelector('.nav-center');
        if (!toggle || !nav) return;

        toggle.addEventListener('click', function () {
            toggle.classList.toggle('active');
            nav.classList.toggle('open');
            document.body.style.overflow = nav.classList.contains('open') ? 'hidden' : '';
        });

        // Close nav when a link is clicked (ignore dropdown toggles)
        nav.querySelectorAll('.nav-link:not(.dropdown-toggle)').forEach(function (link) {
            link.addEventListener('click', function () {
                toggle.classList.remove('active');
                nav.classList.remove('open');
                document.body.style.overflow = '';
            });
        });

        // Handle Mobile Dropdown Clicks
        const dropdowns = nav.querySelectorAll('.nav-dropdown');
        dropdowns.forEach(function (dd) {
            const ddLink = dd.querySelector('.nav-link');
            if (ddLink) {
                ddLink.addEventListener('click', function (e) {
                    if (window.innerWidth <= 768) {
                        e.preventDefault();
                        const isOpen = dd.classList.contains('active');
                        // Close all other dropdowns
                        dropdowns.forEach(d => d.classList.remove('active'));
                        if (!isOpen) {
                            dd.classList.add('active');
                        }
                    }
                });
            }
        });
    }

    /* --------------------------------------------------
       5. Smooth scroll for anchor links
       -------------------------------------------------- */
    function initSmoothScroll() {
        document.querySelectorAll('a[href^="#"]').forEach(function (anchor) {
            anchor.addEventListener('click', function (e) {
                const target = document.querySelector(this.getAttribute('href'));
                if (target) {
                    e.preventDefault();
                    target.scrollIntoView({ behavior: 'smooth', block: 'start' });
                }
            });
        });
    }

    /* --------------------------------------------------
       6. Counter Animation
       -------------------------------------------------- */
    function initCounters() {
        const counters = document.querySelectorAll('.sc-value');
        if (counters.length === 0) return;

        const observerOptions = {
            threshold: 0.5
        };

        const observer = new IntersectionObserver(function (entries, observer) {
            entries.forEach(function (entry) {
                if (entry.isIntersecting) {
                    const counter = entry.target;
                    const target = parseInt(counter.getAttribute('data-target'));
                    const duration = 2000; // 2 seconds
                    const increment = target / (duration / 16); // 60 fps
                    let current = 0;

                    const updateCounter = function () {
                        current += increment;
                        if (current < target) {
                            counter.textContent = Math.ceil(current).toLocaleString();
                            requestAnimationFrame(updateCounter);
                        } else {
                            counter.textContent = target.toLocaleString();
                        }
                    };

                    updateCounter();
                    observer.unobserve(counter);
                }
            });
        }, observerOptions);

        counters.forEach(function (counter) {
            observer.observe(counter);
        });
    }

    /* --------------------------------------------------
       7. Init everything on DOM ready
       -------------------------------------------------- */
    document.addEventListener('DOMContentLoaded', function () {
        initTheme();
        initRTL();
        initMobileNav();
        initSmoothScroll();
        initCounters();
    });
})();
