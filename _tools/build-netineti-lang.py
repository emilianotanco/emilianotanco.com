#!/usr/bin/env python3
"""Genera netineti/index.html, netineti/es/index.html y netineti/en/index.html
desde _tools/netineti-src.html (la fuente bilingüe, con spans lang="es"/lang="en").
Cada página publicada lleva SOLO su idioma en el HTML, para que Google no mezcle
textos en el extracto. El switch ES|EN navega entre /netineti/es/ y /netineti/en/.
La raíz /netineti/ es la versión en español (x-default) y manda a /en/ a quien eligió inglés.
Correr desde la raíz del repo después de cada cambio en _tools/netineti-src.html."""
import re
src = open('_tools/netineti-src.html').read()
EN_D = 'Read it aloud and make sense of today’s world. Guided by a very old idea: to understand something, start with what it is not.'
ES_D = 'Para leer en voz alta y entender el mundo de hoy. De la mano de una idea muy antigua: para entender algo, empieza por lo que no es.'
EN_T = 'Neti neti · a book for families to talk about what AI is NOT'
ES_T = 'Neti neti · un libro para hablar en familia sobre qué NO es la IA'

def strip(h, other):
    # quita del <body> todo elemento marcado con el otro idioma
    head, body = h.split('<body>', 1)
    pat = re.compile(r'<(span|p|small|div|a|h1)\b[^>]*\slang="%s"[^>]*>.*?</\1>' % other, re.S)
    body, n = pat.subn('', body)
    return head + '<body>' + body, n

for out, l, url in (('netineti/index.html', 'es', ''), ('netineti/es/index.html', 'es', 'es/'), ('netineti/en/index.html', 'en', 'en/')):
    page = 'x' if url == '' else l
    h = src.replace('<html lang="es">', f'<html lang="{l}" data-page="{page}">', 1)
    og = re.search(r'<!--OG-->.*?<!--/OG-->', h, re.S).group(0)
    n = og.replace('<link rel="canonical" href="https://emilianotanco.com/netineti/">', f'<link rel="canonical" href="https://emilianotanco.com/netineti/{url}">')
    n = n.replace('<meta property="og:url" content="https://emilianotanco.com/netineti/">', f'<meta property="og:url" content="https://emilianotanco.com/netineti/{url}">')
    if l == 'es':
        n = n.replace(EN_D, ES_D).replace(EN_T, ES_T).replace('netineti-og-en-v1', 'netineti-og-es-v1')
        n = n.replace('content="en_US"', 'content="X"').replace('content="es_ES"', 'content="en_US"').replace('content="X"', 'content="es_ES"')
    h = h.replace(og, n)
    h = re.sub(r'<title>.*?</title>', f'<title>{EN_T if l == "en" else ES_T}</title>', h, count=1)
    h, k = strip(h, 'en' if l == 'es' else 'es')
    open(out, 'w').write(h)
    print('ok', out, 'quitados', k)
