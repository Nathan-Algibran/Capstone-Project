/**
 * SIMAKSI — Global JavaScript
 * ============================
 * Scroll-reveal, count-up animation, navbar scroll effect,
 * toast notification system, confidence bar animation.
 */

document.addEventListener('DOMContentLoaded', function () {

    // =============================================
    // 1. Scroll Reveal (IntersectionObserver)
    // =============================================
    const revealElements = document.querySelectorAll('.reveal');
    if (revealElements.length > 0) {
        const revealObserver = new IntersectionObserver(
            (entries) => {
                entries.forEach((entry) => {
                    if (entry.isIntersecting) {
                        entry.target.classList.add('revealed');
                        revealObserver.unobserve(entry.target);
                    }
                });
            },
            { threshold: 0.1, rootMargin: '0px 0px -40px 0px' }
        );
        revealElements.forEach((el) => revealObserver.observe(el));
    }

    // =============================================
    // 2. Count-Up Animation (design.md: 1500ms)
    // =============================================
    const statNumbers = document.querySelectorAll('.stat-number');
    if (statNumbers.length > 0) {
        const countObserver = new IntersectionObserver(
            (entries) => {
                entries.forEach((entry) => {
                    if (entry.isIntersecting) {
                        animateCountUp(entry.target);
                        countObserver.unobserve(entry.target);
                    }
                });
            },
            { threshold: 0.3 }
        );
        statNumbers.forEach((el) => countObserver.observe(el));
    }

    function animateCountUp(el) {
        const target = parseInt(el.dataset.target, 10);
        if (isNaN(target)) return;

        const duration = 1500;
        const startTime = performance.now();

        function update(currentTime) {
            const elapsed = currentTime - startTime;
            // cubic-bezier(0, 0, 0.2, 1) approximation — fast start, slow end
            const progress = Math.min(elapsed / duration, 1);
            const eased = 1 - Math.pow(1 - progress, 3);
            const current = Math.round(eased * target);

            el.textContent = current.toLocaleString('id-ID');

            if (progress < 1) {
                requestAnimationFrame(update);
            }
        }

        requestAnimationFrame(update);
    }

    // =============================================
    // 3. Navbar Scroll Effect
    // =============================================
    const navbar = document.getElementById('main-navbar');
    if (navbar) {
        let lastScrollY = 0;
        const scrollThreshold = 50;

        function handleNavScroll() {
            const currentScrollY = window.scrollY;
            if (currentScrollY > scrollThreshold) {
                navbar.classList.add('scrolled');
            } else {
                navbar.classList.remove('scrolled');
            }
            lastScrollY = currentScrollY;
        }

        window.addEventListener('scroll', handleNavScroll, { passive: true });
        handleNavScroll(); // initial check
    }

    // =============================================
    // 4. Confidence Bar Animation
    // =============================================
    const confidenceBars = document.querySelectorAll('.confidence-bar-fill');
    if (confidenceBars.length > 0) {
        const barObserver = new IntersectionObserver(
            (entries) => {
                entries.forEach((entry) => {
                    if (entry.isIntersecting) {
                        const targetWidth = entry.target.dataset.width || '0%';
                        entry.target.style.width = targetWidth;
                        barObserver.unobserve(entry.target);
                    }
                });
            },
            { threshold: 0.2 }
        );
        confidenceBars.forEach((el) => barObserver.observe(el));
    }

});

// =============================================
// 5. Toast Notification System
// =============================================
window.SIMAKSI = window.SIMAKSI || {};

window.SIMAKSI.toast = function (message, type = 'info', duration = 4000) {
    let container = document.querySelector('.toast-container');
    if (!container) {
        container = document.createElement('div');
        container.className = 'toast-container';
        document.body.appendChild(container);
    }

    const toast = document.createElement('div');
    toast.className = `toast toast-${type}`;
    toast.textContent = message;
    container.appendChild(toast);

    setTimeout(() => {
        toast.classList.add('toast-exit');
        toast.addEventListener('animationend', () => toast.remove());
    }, duration);
};
