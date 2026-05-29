import re

html_path = r'c:\Users\HP\Documents\Keer J\Keerthana J\index.html'

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add id="vanta-bg" to body
content = re.sub(r'<body>', '<body id="vanta-bg">', content)

# 2. Add data-tilt to project-card
content = re.sub(r'<div class="project-card">', '<div class="project-card" data-tilt data-tilt-max="10" data-tilt-speed="400" data-tilt-glare="true" data-tilt-max-glare="0.2">', content)

# 3. Add data-tilt to profile-card
content = re.sub(r'<div class="profile-card">', '<div class="profile-card" data-tilt data-tilt-max="15" data-tilt-speed="400" data-tilt-glare="true" data-tilt-max-glare="0.5">', content)

# 4. Add data-tilt to skill-category
content = re.sub(r'<div class="skill-category">', '<div class="skill-category" data-tilt data-tilt-max="5" data-tilt-speed="400">', content)

# 5. Add external scripts before </body>
scripts_to_add = """
    <!-- 3D Design Libraries -->
    <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r134/three.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/vanta@latest/dist/vanta.net.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/vanilla-tilt/1.8.0/vanilla-tilt.min.js"></script>
    <script src="script.js"></script>
</body>
"""

content = re.sub(r'<script src="script\.js"></script>\s*</body>', scripts_to_add, content)

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("HTML modified successfully.")
