import re
import os

filepath = r'c:\Users\HP\Documents\Keer J\Keerthana J\index.html'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# The pattern matches the entire skill-level div.
# <div class="skill-level"> ... </div> (which contains another div)
pattern = re.compile(r'\s*<div class="skill-level">.*?<div class="level-dots">.*?</div>\s*</div>', re.DOTALL)

new_content = pattern.sub('', content)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Done replacing.")
