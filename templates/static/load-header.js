// Universal Header System
document.addEventListener('DOMContentLoaded', function() {
    const headerPlaceholder = document.getElementById('header-placeholder');
    
    if (headerPlaceholder) {
        const header = `
            <nav class="navbar">
                <div class="nav-container">
                    <div class="nav-logo">
                        <img src="/static/Pictures/john-ngor-deng-garang-logo.webp" alt="John Ngor Deng Garang logo" width="45" height="45">
                        <span class="logo-name">John Ngor Deng Garang</span>
                    </div>
                    <ul class="nav-menu">
                        <li><a href="/" class="nav-link">Home</a></li>
                        <li><a href="/about" class="nav-link">About</a></li>
                        <li class="dropdown">
                            <a href="/work-portfolio" class="nav-link">Work Portfolio <i class="fas fa-chevron-down"></i></a>
                            <div class="dropdown-content">
                                <a href="/my-shelf" aria-label="My Shelf — writings, poems and academic works by John Ngor Deng Garang">My Shelf</a>
                                <a href="/cv" aria-label="CV of John Ngor Deng Garang — Communications Professional">CV</a>
                                <a href="/graphic-design" aria-label="Graphic Design portfolio by John Ngor Deng Garang">Graphic Design</a>
                                <a href="/web-design" aria-label="Web Design & Development portfolio by John Ngor Deng Garang">Web Design</a>
                                <a href="/photography" aria-label="Photography by John Ngor Deng Garang">Photography</a>
                            </div>
                        </li>
                        <li><a href="/experience-overview" class="nav-link">Experience</a></li>
                        <li><a href="/programs-overview" class="nav-link">Programs</a></li>
                        <li><a href="/services" class="nav-link">Services</a></li>
                        <li><a href="/poems" class="nav-link">Poems</a></li>
                        <li><a href="/contact" class="nav-link nav-cta">Let's talk</a></li>
                    </ul>
                    <div class="nav-right">
                        <div class="hamburger" id="hamburger">
                            <span></span>
                            <span></span>
                            <span></span>
                        </div>
                    </div>
                </div>
                <div class="mobile-overlay" id="mobileOverlay"></div>
            </nav>
`;
        
        headerPlaceholder.innerHTML = header;
        
        // Get navbar and set background based on page
        const navbar = document.querySelector('.navbar');
        
        if (navbar) {
            navbar.classList.remove('scrolled');
        }
        
        // Set active page
        const currentPage = window.location.pathname === '/' ? 'index.html' : window.location.pathname.split('/').pop() + '.html';
        document.querySelectorAll('.nav-link').forEach(link => {
            const href = link.getAttribute('href');
            if ((href === '/' && currentPage === 'index.html') || 
                (href !== '/' && href.replace('/', '') + '.html' === currentPage)) {
                link.classList.add('active');
            }
        });
        
        // Scroll effects — driven by CSS class only, no inline styles
        // Pages that open on a light hero show the header's scrolled (white) state from the top
        const lightTop = !!document.querySelector('.hx-liked, .hx-vs, .hx-serif, .hx-grey, .pm-grey, .og-hero, .search-results-section');
        function updateNavbarState() {
            if (!navbar) return;
            if (lightTop || window.scrollY > 50) {
                navbar.classList.add('scrolled');
            } else {
                navbar.classList.remove('scrolled');
            }
        }
        
        updateNavbarState();
        window.addEventListener('scroll', updateNavbarState);
        
        // Mobile menu
        const hamburger = document.getElementById('hamburger');
        const navMenu = document.querySelector('.nav-menu');
        const mobileOverlay = document.getElementById('mobileOverlay');
        
        if (hamburger && navMenu) {
            hamburger.addEventListener('click', function() {
                hamburger.classList.toggle('active');
                navMenu.classList.toggle('active');
                mobileOverlay.classList.toggle('active');
                document.body.classList.toggle('menu-open');
            });
            
            mobileOverlay.addEventListener('click', function() {
                hamburger.classList.remove('active');
                navMenu.classList.remove('active');
                mobileOverlay.classList.remove('active');
                document.body.classList.remove('menu-open');
            });

            // Dropdown: first tap opens on mobile only, navigates directly on desktop
            navMenu.querySelectorAll('.dropdown > .nav-link').forEach(function(link) {
                link.addEventListener('click', function(e) {
                    if (window.innerWidth > 768) return; // desktop: let it navigate
                    const dropdown = link.closest('.dropdown');
                    if (!dropdown.classList.contains('active')) {
                        e.preventDefault();
                        navMenu.querySelectorAll('.dropdown').forEach(function(d) {
                            if (d !== dropdown) d.classList.remove('active');
                        });
                        dropdown.classList.add('active');
                    }
                });
            });
        }
    }
});
