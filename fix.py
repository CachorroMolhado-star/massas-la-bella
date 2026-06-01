import re

html_file = 'produtos.html'
with open(html_file, 'r', encoding='utf-8') as f:
    content = f.read()

svg_block = """
                        <div class="card-bg-wave">
                            <svg class="desk-card-svg" viewBox="0 0 1000 400" preserveAspectRatio="none">
                                <path d="M0,20 C300,-20 700,40 1000,10 L1000,380 C700,420 300,360 0,390 Z" fill="#FFF8ED" />
                                <path d="M0,20 C300,-20 700,40 1000,10 L1000,380 C700,420 300,360 0,390 Z" fill="#F4C45A" opacity="0.15" />
                                <path class="animated-stroke-desk" d="M-50,20 C300,-20 700,40 1050,10" fill="none" stroke="#F4C45A" stroke-width="4" stroke-linecap="round" opacity="0.5" />
                            </svg>
                            <svg class="mob-card-svg" viewBox="0 0 400 600" preserveAspectRatio="none">
                                <path d="M0,20 C150,-10 250,30 400,10 L400,580 C250,610 150,570 0,590 Z" fill="#FFF8ED" />
                                <path d="M0,20 C150,-10 250,30 400,10 L400,580 C250,610 150,570 0,590 Z" fill="#F4C45A" opacity="0.15" />
                                <path class="animated-stroke-mob" d="M-50,20 C150,-10 250,30 450,10" fill="none" stroke="#F4C45A" stroke-width="4" stroke-linecap="round" opacity="0.5" />
                            </svg>
                        </div>"""

# Remove old backgrounds from inline styles if any, but we rely on CSS mostly.
# Find all occurrences of <div class="catalog-item"> and insert the svg_block right after it.
new_content = re.sub(r'(<div class="catalog-item">)', r'\1' + svg_block, content)

with open(html_file, 'w', encoding='utf-8') as f:
    f.write(new_content)
print('Done!')
