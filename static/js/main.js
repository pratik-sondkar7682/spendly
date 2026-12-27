/* ================================================================== */
/* Spendly — main.js                                                   */
/* Dark mode toggle + utilities                                        */
/* ================================================================== */

(function () {
    'use strict';

    /* ---- Dark mode toggle ---- */
    var toggle = document.getElementById('theme-toggle');
    if (toggle) {
        toggle.addEventListener('click', function () {
            var html = document.documentElement;
            var current = html.getAttribute('data-theme');
            var next = current === 'dark' ? 'light' : 'dark';
            html.setAttribute('data-theme', next);
            localStorage.setItem('theme', next);
        });
    }
})();
