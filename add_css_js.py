import os

css_append = """
/* 3D Overhaul Overrides */
:root {
    --primary-color: #00f2fe;
    --secondary-color: #4facfe;
    --accent-color: #ff0844;
    --text-dark: #ffffff;
    --text-light: #b0bec5;
    --bg-light: transparent !important;
    --bg-white: rgba(255, 255, 255, 0.05) !important;
    --shadow: 0 10px 30px rgba(0, 0, 0, 0.5) !important;
}

body {
    background-color: #050510;
    color: #fff;
}

.hero, .about, .skills, .projects, .contact, .footer {
    background: transparent !important;
}

.hero::before, .skills::before, .skills::after {
    display: none !important; /* Disable old backgrounds */
}

/* Glassmorphism for cards */
.project-card, .education-item, .stat, .skill-content, .profile-card, .skill-category, .navbar {
    background: rgba(255, 255, 255, 0.05) !important;
    backdrop-filter: blur(15px) !important;
    -webkit-backdrop-filter: blur(15px) !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    color: #fff !important;
}

.project-card h3, .education-item h4, .stat h3, .project-card p, .education-item p, .stat p, .contact-info p, .about-text p, .nav-logo h2, .nav-link, .section-title {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important; /* Fix old gradients */
}

.nav-link::after {
    background: linear-gradient(135deg, var(--primary-color), var(--secondary-color)) !important;
}

.tech-tag {
    background: rgba(255, 255, 255, 0.1) !important;
    color: #00f2fe !important;
}

.btn-primary {
    background: linear-gradient(135deg, var(--primary-color), var(--secondary-color)) !important;
    color: #fff !important;
    border: none !important;
}
.btn-secondary {
    background: rgba(255,255,255,0.1) !important;
    color: #fff !important;
    border: 1px solid rgba(255,255,255,0.2) !important;
}

/* Fix navbar transparency */
.navbar {
    background: rgba(0, 0, 0, 0.3) !important;
    border-bottom: 1px solid rgba(255,255,255,0.1) !important;
}

/* Ensure tilt cards have preserve-3d */
.project-card, .profile-card, .skill-category {
    transform-style: preserve-3d;
}
.project-card:hover, .profile-card:hover, .skill-category:hover {
    box-shadow: 0 20px 40px rgba(0, 0, 0, 0.5) !important;
}
"""

js_append = """
// 3D Background Initialization
document.addEventListener("DOMContentLoaded", function() {
    if (typeof window.VANTA !== 'undefined') {
        window.VANTA.NET({
          el: "#vanta-bg",
          mouseControls: true,
          touchControls: true,
          gyroControls: false,
          minHeight: 200.00,
          minWidth: 200.00,
          scale: 1.00,
          scaleMobile: 1.00,
          color: 0x4facfe,
          backgroundColor: 0x050510,
          points: 12.00,
          maxDistance: 22.00,
          spacing: 18.00
        });
    }
});
"""

with open(r'c:\Users\HP\Documents\Keer J\Keerthana J\styles.css', 'a', encoding='utf-8') as f:
    f.write(css_append)

with open(r'c:\Users\HP\Documents\Keer J\Keerthana J\script.js', 'a', encoding='utf-8') as f:
    f.write(js_append)

print("CSS and JS appended successfully.")
