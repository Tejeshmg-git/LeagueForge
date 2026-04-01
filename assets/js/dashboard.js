/* ============================================
   LeagueForge — Dashboard JavaScript
   ============================================
   Handles: Sidebar navigation, section
   switching, sidebar toggle (mobile),
   dashboard-specific interactions.
   -------------------------------------------- */

(function () {
    'use strict';

    /* --------------------------------------------------
       1. Sidebar Navigation & Section Switching
       -------------------------------------------------- */
    function initSidebarNav() {
        const sidebarLinks = document.querySelectorAll('.sidebar-link[data-section]');
        const sections = document.querySelectorAll('.dashboard-section');

        if (!sidebarLinks.length || !sections.length) return;

        function showSection(sectionId) {
            // Hide all sections
            sections.forEach(function (section) {
                section.classList.add('hidden');
            });

            // De-activate all links
            sidebarLinks.forEach(function (link) {
                link.classList.remove('active');
            });

            // Show target section
            const target = document.getElementById(sectionId);
            if (target) {
                target.classList.remove('hidden');
            }

            // Activate matching link
            const activeLink = document.querySelector('.sidebar-link[data-section="' + sectionId + '"]');
            if (activeLink) {
                activeLink.classList.add('active');
            }

            // Store last active section
            sessionStorage.setItem('leagueforge-active-section', sectionId);
        }

        // Bind click events
        sidebarLinks.forEach(function (link) {
            link.addEventListener('click', function (e) {
                e.preventDefault();
                var sectionId = this.getAttribute('data-section');
                showSection(sectionId);

                // Close sidebar on mobile after selection
                var sidebar = document.querySelector('.sidebar');
                if (sidebar && sidebar.classList.contains('open')) {
                    sidebar.classList.remove('open');
                    document.body.style.overflow = '';
                }
            });
        });

        // Restore last active section or default to first
        var stored = sessionStorage.getItem('leagueforge-active-section');
        if (stored && document.getElementById(stored)) {
            showSection(stored);
        } else if (sidebarLinks.length > 0) {
            showSection(sidebarLinks[0].getAttribute('data-section'));
        }
    }

    /* --------------------------------------------------
       2. Mobile Sidebar Toggle
       -------------------------------------------------- */
    function initSidebarToggle() {
        var toggleBtn = document.getElementById('sidebar-toggle');
        var sidebar = document.querySelector('.sidebar');
        if (!toggleBtn || !sidebar) return;

        toggleBtn.addEventListener('click', function () {
            sidebar.classList.toggle('open');
            document.body.style.overflow = sidebar.classList.contains('open') ? 'hidden' : '';
        });

        // Close on overlay click
        document.addEventListener('click', function (e) {
            if (sidebar.classList.contains('open') &&
                !sidebar.contains(e.target) &&
                !toggleBtn.contains(e.target)) {
                sidebar.classList.remove('open');
                document.body.style.overflow = '';
            }
        });
    }

    /* --------------------------------------------------
       3. Sport Tabs (Overview Section)
       -------------------------------------------------- */
    function initSportTabs() {
        var sportTabs = document.querySelectorAll('.sport-tab');
        if (!sportTabs.length) return;

        sportTabs.forEach(function (tab) {
            tab.addEventListener('click', function () {
                sportTabs.forEach(function (t) { t.classList.remove('active'); });
                this.classList.add('active');

                var sport = this.getAttribute('data-sport');
                updateStatCards(sport);
            });
        });
    }

    function updateStatCards(sport) {
        // Mock data — replace with API calls as needed
        var stats = {
            football: { teams: 24, leagues: 6, players: 480, points: 1240 },
            cricket: { teams: 16, leagues: 4, players: 352, points: 890 },
            basketball: { teams: 20, leagues: 5, players: 300, points: 1100 }
        };

        var data = stats[sport];
        if (!data) return;

        var mapping = {
            'stat-teams': data.teams,
            'stat-leagues': data.leagues,
            'stat-players': data.players,
            'stat-points': data.points
        };

        Object.keys(mapping).forEach(function (id) {
            var el = document.getElementById(id);
            if (el) el.textContent = mapping[id];
        });
    }

    /* --------------------------------------------------
       4. Logout Handler
       -------------------------------------------------- */
    function initLogout() {
        var logoutBtn = document.getElementById('logout-btn');
        if (!logoutBtn) return;

        logoutBtn.addEventListener('click', function (e) {
            e.preventDefault();
            sessionStorage.clear();
            window.location.href = 'login.html';
        });
    }

    /* --------------------------------------------------
       5. Search Filter (Player Directory, etc.)
       -------------------------------------------------- */
    function initSearch() {
        var searchInput = document.getElementById('dashboard-search');
        if (!searchInput) return;

        searchInput.addEventListener('input', function () {
            var query = this.value.toLowerCase();
            var rows = document.querySelectorAll('.searchable-row');

            rows.forEach(function (row) {
                var text = row.textContent.toLowerCase();
                row.style.display = text.includes(query) ? '' : 'none';
            });
        });
    }

    /* --------------------------------------------------
       6. Init on DOM ready
       -------------------------------------------------- */
    document.addEventListener('DOMContentLoaded', function () {
        initSidebarNav();
        initSidebarToggle();
        initSportTabs();
        initLogout();
        initSearch();
    });
})();
