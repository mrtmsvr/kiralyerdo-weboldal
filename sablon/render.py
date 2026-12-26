#!/usr/bin/env python3
"""Plakát renderelése: python3 sablon/render.py sablon/adatok/X.json  -> kepek/X.jpg + kepek/X.pdf
(a repó gyökeréből futtatandó; kell: pip install playwright && playwright install chromium)"""
import sys, os, http.server, threading, functools
from playwright.sync_api import sync_playwright
src = sys.argv[1]; name = os.path.splitext(os.path.basename(src))[0]
root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
h = functools.partial(Q, directory=root)
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h); threading.Thread(target=srv.serve_forever, daemon=True).start()
url = f'http://127.0.0.1:{srv.server_port}/sablon/plakat.html?adat=/' + os.path.relpath(os.path.abspath(src), root).replace(os.sep, '/')
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 794, 'height': 1123}, device_scale_factor=1.5)
    pg.goto(url); pg.wait_for_selector('body[data-kesz="1"]')
    if pg.get_attribute('body','data-tul')=='1': print('FIGYELEM: a tartalom nem fér ki az A4-es lapra – rövidíts a szövegen!')
    pg.locator('#lap').screenshot(path=os.path.join(root, 'kepek', name + '.jpg'), type='jpeg', quality=88)
    pg.pdf(path=os.path.join(root, 'kepek', name + '.pdf'), format='A4', print_background=True, margin={'top': '0', 'bottom': '0', 'left': '0', 'right': '0'})
    b.close()
print('kész:', f'kepek/{name}.jpg', f'kepek/{name}.pdf')
