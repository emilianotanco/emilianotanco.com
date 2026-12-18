#!/usr/bin/env python3
"""Genera netineti/es/index.html y netineti/en/index.html desde netineti/index.html.
Correr desde la raíz del repo después de cada cambio en netineti/index.html."""
import re
src = open('netineti/index.html').read()
EN_D = 'Read it aloud and make sense of today’s world. Guided by a very old idea: to understand something, start with what it is not.'
ES_D = 'Para leer en voz alta y entender el mundo de hoy. De la mano de una idea muy antigua: para entender algo, empieza por lo que no es.'
EN_T = 'Neti neti · a book for families to talk about what AI is NOT'
ES_T = 'Neti neti · un libro para hablar en familia sobre qué NO es la IA'
for l in ('es', 'en'):
    h = src.replace('<html lang="es">', f'<html lang="{l}" data-page="{l}">', 1)
    og = re.search(r'<!--OG-->.*?<!--/OG-->', h, re.S).group(0)
    n = og.replace('<link rel="canonical" href="https://emilianotanco.com/netineti/">', f'<link rel="canonical" href="https://emilianotanco.com/netineti/{l}/">')
    n = n.replace('<meta property="og:url" content="https://emilianotanco.com/netineti/">', f'<meta property="og:url" content="https://emilianotanco.com/netineti/{l}/">')
    if l == 'es':
        n = n.replace(EN_D, ES_D).replace(EN_T, ES_T).replace('netineti-og-en-v1', 'netineti-og-es-v1')
        n = n.replace('content="en_US"', 'content="X"').replace('content="es_ES"', 'content="en_US"').replace('content="X"', 'content="es_ES"')
    h = h.replace(og, n)
    if l == 'en':
        h = re.sub(r'<title>.*?</title>', f'<title>{EN_T}</title>', h, count=1)
    open(f'netineti/{l}/index.html', 'w').write(h)
    print('ok', l)
