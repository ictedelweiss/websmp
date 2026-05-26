/* =============================================================
   SMP EDELWEISS SCHOOL — Main JavaScript
============================================================= */

(function() {
    function initEdelweissWidget() {

    /* ── NAVBAR: scroll shadow effect ─────────────────────── */
    const navbar = document.getElementById('navbar');
    window.addEventListener('scroll', function () {
        if (window.scrollY > 60) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
    });

    /* ── NAVBAR: active link on scroll ────────────────────── */
    const sections = document.querySelectorAll('section[id], div[id]');
    const navLinks = document.querySelectorAll('.nav-link');

    window.addEventListener('scroll', function () {
        let current = '';
        sections.forEach(function (section) {
            const sectionTop = section.offsetTop - 100;
            if (window.scrollY >= sectionTop) {
                current = section.getAttribute('id');
            }
        });
        navLinks.forEach(function (link) {
            link.classList.remove('active');
            if (link.getAttribute('href') === '#' + current) {
                link.classList.add('active');
            }
        });
    });

    /* ── HAMBURGER MENU ────────────────────────────────────── */
    const hamburger = document.getElementById('hamburger');
    const navLinksEl = document.getElementById('navLinks');

    if (hamburger && navLinksEl) {
        hamburger.addEventListener('click', function () {
            navLinksEl.classList.toggle('open');
            hamburger.classList.toggle('active');
        });

        /* Close menu when a link is clicked */
        navLinksEl.querySelectorAll('a').forEach(function (link) {
            link.addEventListener('click', function () {
                navLinksEl.classList.remove('open');
                hamburger.classList.remove('active');
            });
        });
    }

    /* ── GRADE LEVEL TABS ──────────────────────────────────── */
    const gradeBtns = document.querySelectorAll('.grade-btn');
    const gradeContents = document.querySelectorAll('.grade-content');

    gradeBtns.forEach(function (btn) {
        btn.addEventListener('click', function () {
            const target = btn.dataset.grade;

            gradeBtns.forEach(function (b) { b.classList.remove('active'); });
            gradeContents.forEach(function (c) { c.classList.remove('active'); });

            btn.classList.add('active');
            const targetEl = document.getElementById('grade-' + target);
            if (targetEl) { targetEl.classList.add('active'); }
        });
    });

    /* ── FAQ ACCORDION ─────────────────────────────────────── */
    document.querySelectorAll('.faq-question').forEach(function (q) {
        q.addEventListener('click', function () {
            const item = q.parentElement;
            const isOpen = item.classList.contains('open');
            document.querySelectorAll('.faq-item').forEach(function (i) {
                i.classList.remove('open');
            });
            if (!isOpen) { item.classList.add('open'); }
        });
    });

    /* ── COUNTER ANIMATION ─────────────────────────────────── */
    function animateCounter(el, target, duration) {
        duration = duration || 1600;
        var start = 0;
        var increment = target / (duration / 16);
        var timer = setInterval(function () {
            start += increment;
            if (start >= target) {
                el.textContent = target;
                clearInterval(timer);
            } else {
                el.textContent = Math.floor(start);
            }
        }, 16);
    }

    /* ── INTERSECTION OBSERVER (fade-up + counters) ────────── */
    var observer = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');

                if (entry.target.classList.contains('count-num')) {
                    var target = parseInt(entry.target.dataset.count, 10);
                    animateCounter(entry.target, target);
                    observer.unobserve(entry.target);
                }
            }
        });
    }, { threshold: 0.15 });

    document.querySelectorAll('.fade-up, .count-num').forEach(function (el) {
        observer.observe(el);
    });

    /* ── SMOOTH SCROLL for anchor links ───────────────────── */
    document.querySelectorAll('a[href^="#"]').forEach(function (anchor) {
        anchor.addEventListener('click', function (e) {
            var href = this.getAttribute('href');
            if (href === '#') return;
            var target = document.querySelector(href);
            if (target) {
                e.preventDefault();
                var navH = navbar ? navbar.offsetHeight : 80;
                var top = target.getBoundingClientRect().top + window.scrollY - navH;
                window.scrollTo({ top: top, behavior: 'smooth' });
            }
        });
    });

    /* ── FACILITY CARD — subtle hover effect ──────────────── */
    document.querySelectorAll('.facility-card').forEach(function (card) {
        card.addEventListener('mouseenter', function () {
            card.querySelector('img').style.transform = 'scale(1.08)';
        });
        card.addEventListener('mouseleave', function () {
            card.querySelector('img').style.transform = 'scale(1)';
        });
    });

    /* ── NEWS ARROWS (visual only, no carousel logic needed) ─ */
    /* Extend here if news cards become a carousel */

    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', initEdelweissWidget);
    } else {
        initEdelweissWidget();
    }
})();
