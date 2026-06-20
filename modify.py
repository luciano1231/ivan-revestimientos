import re

def process_index():
    with open('index.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Update navigation links:
    # Change href="#catalogo" to href="catalogo.html" in navbar and mobile menu
    # EXCEPT for the hero button which we will change to catalogo.html
    content = content.replace('href="#catalogo"', 'href="catalogo.html"')
    
    # 2. Extract sections
    hero_match = re.search(r'(<!-- ══════════════════════════════════════════\s*HERO.*?</section>)', content, re.DOTALL)
    stats_match = re.search(r'(<!-- ══════════════════════════════════════════\s*STATS STRIP.*?</section>)', content, re.DOTALL)
    servicios_match = re.search(r'(<!-- ══════════════════════════════════════════\s*SERVICIOS.*?</section>)', content, re.DOTALL)
    catalogo_match = re.search(r'(<!-- ══════════════════════════════════════════\s*CATÁLOGO.*?</section>)', content, re.DOTALL)
    
    if not (hero_match and stats_match and servicios_match and catalogo_match):
        print("Could not find all sections in index.html")
        return

    catalogo_section = catalogo_match.group(1)
    
    # Modify catalogo_section for index.html:
    # Remove filters
    catalogo_section = re.sub(r'<!-- Filters -->.*?</div>', '', catalogo_section, flags=re.DOTALL)
    
    # Replace images with the AI ones and reduce products shown to 1 per category
    # PISOS SPC: keep the first product, update image
    spc_category = re.search(r'(<!-- ── PISOS SPC CLICK ── -->.*?<div class="products-grid">).*?(<div class="product-card".*?</div>\s*</div>\s*</div>).*?</div>\s*</div>', catalogo_section, re.DOTALL)
    if spc_category:
        spc_replacement = spc_category.group(1) + "\n" + spc_category.group(2) + "\n" + '</div></div>'
        spc_replacement = spc_replacement.replace('images/catalog/pisos_spc_1.jpeg', 'images/catalog/spc_flooring_ai.png')
        catalogo_section = catalogo_section[:spc_category.start()] + spc_replacement + catalogo_section[spc_category.end():]

    # PLACAS PVC: keep the first product, update image
    pvc_category = re.search(r'(<!-- ── PLACAS PVC ── -->.*?<div class="products-grid">).*?(<div class="product-card".*?</div>\s*</div>\s*</div>).*?</div>\s*</div>', catalogo_section, re.DOTALL)
    if pvc_category:
        pvc_replacement = pvc_category.group(1) + "\n" + pvc_category.group(2) + "\n" + '</div></div>'
        pvc_replacement = pvc_replacement.replace('images/catalog/pvc_espejo.jpeg', 'images/catalog/pvc_marble_ai.png')
        catalogo_section = catalogo_section[:pvc_category.start()] + pvc_replacement + catalogo_section[pvc_category.end():]

    # WALL PANEL: keep the first product, use photorealistic-stone-wall...
    wpc_category = re.search(r'(<!-- ── WALL PANEL WPC ── -->.*?<div class="products-grid">).*?(<div class="product-card".*?</div>\s*</div>\s*</div>).*?</div>\s*</div>', catalogo_section, re.DOTALL)
    if wpc_category:
        wpc_replacement = wpc_category.group(1) + "\n" + wpc_category.group(2) + "\n" + '</div></div>'
        wpc_replacement = wpc_replacement.replace('images/catalog/wallpanel_guiza_1.jpeg', 'images/esteticas/photorealistic-stone-wall-surface-used-interior-design.jpg')
        catalogo_section = catalogo_section[:wpc_category.start()] + wpc_replacement + catalogo_section[wpc_category.end():]

    # MUEBLES: keep the first product, use scenery-designers-work...
    muebles_category = re.search(r'(<!-- ── MUEBLES ── -->.*?<div class="products-grid">).*?(<div class="product-card".*?</div>\s*</div>\s*</div>).*?</div>\s*</div>', catalogo_section, re.DOTALL)
    if muebles_category:
        muebles_replacement = muebles_category.group(1) + "\n" + muebles_category.group(2) + "\n" + '</div></div>'
        muebles_replacement = muebles_replacement.replace('images/catalog/mesa_aura.jpeg', 'images/esteticas/scenery-designers-work.jpg')
        catalogo_section = catalogo_section[:muebles_category.start()] + muebles_replacement + catalogo_section[muebles_category.end():]

    # Add "Ver catálogo completo" button at the end of catalogo_section
    catalogo_section = catalogo_section.replace('</section>', '  <div class="container" style="text-align: center; margin-top: 40px;"><a href="catalogo.html" class="btn-primary">Ver Catálogo Completo</a></div>\n  </section>')

    # Reconstruct the body
    body_pattern = r'(<body.*?>)(.*?)(<!-- ══════════════════════════════════════════\s*PROYECTOS)'
    
    def replace_body(match):
        pre_sections = content[:hero_match.start()]
        
        new_body = pre_sections + \
                   hero_match.group(1) + "\n\n" + \
                   stats_match.group(1) + "\n\n" + \
                   catalogo_section + "\n\n" + \
                   servicios_match.group(1) + "\n\n"
        return new_body

    # Replace the portion of the content
    new_content = content[:hero_match.start()] + \
                  hero_match.group(1) + "\n\n" + \
                  stats_match.group(1) + "\n\n" + \
                  catalogo_section + "\n\n" + \
                  servicios_match.group(1) + "\n\n" + \
                  content[catalogo_match.end():]
    
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(new_content)
    print("Updated index.html")

def process_catalogo():
    with open('catalogo.html', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 1. Update navigation links to point back to index.html sections
    content = content.replace('href="#servicios"', 'href="index.html#servicios"')
    content = content.replace('href="#proyectos"', 'href="index.html#proyectos"')
    content = content.replace('href="#nosotros"', 'href="index.html#nosotros"')
    content = content.replace('href="#contacto"', 'href="index.html#contacto"')
    content = content.replace('href="#catalogo"', 'href="#catalogo"') # Keep it local
    
    # Update logo link
    content = content.replace('href="#hero"', 'href="index.html#hero"')

    # Replace images with the AI ones in the catalogo as well
    content = content.replace('images/catalog/pisos_spc_1.jpeg', 'images/catalog/spc_flooring_ai.png')
    content = content.replace('images/catalog/pvc_espejo.jpeg', 'images/catalog/pvc_marble_ai.png')
    content = content.replace('images/catalog/wallpanel_guiza_1.jpeg', 'images/esteticas/photorealistic-stone-wall-surface-used-interior-design.jpg')
    content = content.replace('images/catalog/mesa_aura.jpeg', 'images/esteticas/scenery-designers-work.jpg')

    # 2. Remove non-catalog sections
    content = re.sub(r'<!-- ══════════════════════════════════════════\s*HERO.*?</section>', '', content, flags=re.DOTALL)
    content = re.sub(r'<!-- ══════════════════════════════════════════\s*STATS STRIP.*?</section>', '', content, flags=re.DOTALL)
    content = re.sub(r'<!-- ══════════════════════════════════════════\s*SERVICIOS.*?</section>', '', content, flags=re.DOTALL)
    content = re.sub(r'<!-- ══════════════════════════════════════════\s*PROYECTOS.*?</section>', '', content, flags=re.DOTALL)
    content = re.sub(r'<!-- ══════════════════════════════════════════\s*NOSOTROS.*?</section>', '', content, flags=re.DOTALL)
    
    # To fix layout since there's no hero, we need to add a top margin to the catalogo section
    content = content.replace('<section id="catalogo"', '<section id="catalogo" style="padding-top: 140px;"')

    with open('catalogo.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("Updated catalogo.html")

process_index()
process_catalogo()
