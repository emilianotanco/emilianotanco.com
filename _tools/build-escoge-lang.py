#!/usr/bin/env python3
"""Genera escoge/es/index.html y escoge/en/index.html desde escoge/index.html.
Correr desde la raíz del repo después de cada cambio en escoge/index.html."""
import re
src = open('escoge/index.html').read()
ES_D = 'Visión estratégica universal a la existencia humana y guía práctica al seleccionalismo'
EN_D = 'Strategic framework of human experience: and a field guide to seleccionalismo'
for l in ('es', 'en'):
    h = src.replace('<html lang="es">', f'<html lang="{l}" data-page="{l}">', 1)
    og = re.search(r'<!--OG-->.*?<!--/OG-->', h, re.S).group(0)
    n = og.replace('<link rel="canonical" href="https://emilianotanco.com/escoge/">', f'<link rel="canonical" href="https://emilianotanco.com/escoge/{l}/">')
    n = n.replace('<meta property="og:url" content="https://emilianotanco.com/escoge/">', f'<meta property="og:url" content="https://emilianotanco.com/escoge/{l}/">')
    if l == 'es':
        n = n.replace(EN_D, ES_D).replace('og-escoge-en-v1', 'og-escoge-es-v1')
        n = n.replace('content="en_US"', 'content="X"').replace('content="es_ES"', 'content="en_US"').replace('content="X"', 'content="es_ES"')
    h = h.replace(og, n)
    open(f'escoge/{l}/index.html', 'w').write(h)
    print('ok', l)
