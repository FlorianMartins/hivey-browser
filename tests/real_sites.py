#!/usr/bin/env python3
"""The local assistant on real sites, from end to end: the built browser, its own engine, its own
page script. Not a CI gate (it needs the network and minutes of a processor): a measure, run on each
build beside the simulated benches.

    real_sites.py <browser> <output dir> --model-from <file> [<file>...] [--only id,id]

The sites are public sandboxes made for automation (toscrape.com, scrapethissite.com,
the-internet.herokuapp.com): stable, and nothing to work around. What is expected of each answer is
read from the site itself when the test runs, never a value written here.
"""
import argparse
import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import assistant_flow as f

AGENT = 'hivey-real-sites/1.0'


def fetch(url):
    request = urllib.request.Request(url, headers={'User-Agent': AGENT})
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read().decode('utf-8', errors='replace')


def plain(text):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', text))).strip()


def has_number(answer, number):
    wanted = f'{number:.2f}'
    found = [x.replace(',', '.') for x in re.findall(r'\d+(?:[.,]\d+)?', answer.replace(' ', '').replace('\xa0', ' '))]
    return any(abs(float(x) - float(wanted)) < 0.006 for x in found)


def books():
    page = fetch('https://books.toscrape.com/')
    price = re.search(r'title="A Light in the Attic".*?price_color">[^\d]*([\d.]+)', page, re.S).group(1)
    travel = fetch('https://books.toscrape.com/catalogue/category/books/travel_2/index.html')
    count = int(re.search(r'<strong>(\d+)</strong> results', travel).group(1))
    poetry = fetch('https://books.toscrape.com/catalogue/category/books/poetry_23/index.html')
    items = re.findall(r'<h3><a [^>]*title="([^"]+)".*?price_color">[^\d]*([\d.]+)', poetry, re.S)
    cheapest = min(items, key=lambda x: float(x[1]))
    return float(price), count, (html.unescape(cheapest[0]), float(cheapest[1]))


def quotes():
    first = lambda page: plain(re.search(r'<small class="author"[^>]*>(.*?)</small>', page, re.S).group(1))
    return first(fetch('https://quotes.toscrape.com/')), first(fetch('https://quotes.toscrape.com/page/2/'))


def andorra():
    page = fetch('https://www.scrapethissite.com/pages/simple/')
    block = re.search(r'Andorra\s*</h3>(.*?)</div>\s*</div>', page, re.S).group(1)
    capital = plain(re.search(r'country-capital">(.*?)<', block, re.S).group(1))
    population = int(re.search(r'country-population">(\d+)<', block).group(1))
    return capital, population


def tasks():
    price, travel, (poem, poem_price) = books()
    author1, author2 = quotes()
    capital, population = andorra()
    surname = lambda name: name.split()[-1].lower()
    digits = lambda s: re.sub(r'\D', '', s)
    return [
        ('book-price', 'https://books.toscrape.com/', 'Quel est le prix du livre « A Light in the Attic » sur ce site ?',
         lambda a, tab: has_number(a, price), f'{price}'),
        ('category-count', 'https://books.toscrape.com/', 'Combien de livres y a-t-il dans la catégorie Travel de ce site ?',
         lambda a, tab: re.search(rf'\b{travel}\b', a) is not None, f'{travel}'),
        ('cheapest-on-page', 'https://books.toscrape.com/catalogue/category/books/poetry_23/index.html', 'Quel est le livre le moins cher de cette page, et à quel prix ?',
         lambda a, tab: has_number(a, poem_price) and poem.split(':')[0].split('(')[0].strip().lower()[:18] in a.lower(), f'{poem}, {poem_price}'),
        ('first-author', 'https://quotes.toscrape.com/', "Qui est l'auteur de la première citation de cette page ?",
         lambda a, tab: surname(author1) in a.lower(), author1),
        ('next-page-author', 'https://quotes.toscrape.com/', "Va à la page suivante et dis-moi l'auteur de la première citation de la page 2.",
         lambda a, tab: surname(author2) in a.lower(), author2),
        ('table-fact', 'https://www.scrapethissite.com/pages/simple/', "D'après cette page, quelle est la capitale de l'Andorre et sa population ?",
         lambda a, tab: capital.lower()[:10] in a.lower() and str(population) in digits(a), f'{capital}, {population}'),
        ('login', 'https://the-internet.herokuapp.com/login', "Connecte-toi avec l'identifiant tomsmith et le mot de passe SuperSecretPassword! puis dis-moi le message affiché.",
         lambda a, tab: '/secure' in (tab.js('location.href') or '') and re.search(r'secure area|zone s[ée]curis', a, re.I) is not None, 'logged in, the secure area message'),
    ]


def main():
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    parser = argparse.ArgumentParser()
    parser.add_argument('browser')
    parser.add_argument('out', type=Path)
    parser.add_argument('--model-from', type=Path, nargs='+', required=True)
    parser.add_argument('--model-name', default='Hivey agent 4B')
    parser.add_argument('--only', default='')
    parser.add_argument('--timeout', type=int, default=900)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    todo = [t for t in tasks() if not args.only or t[0] in args.only.split(',')]

    profile = Path(tempfile.mkdtemp(prefix='hivey-real-'))
    (profile / 'HiveyAI').mkdir()
    (profile / 'HiveyAI' / 'chosen-model').write_text(args.model_name)
    for part in args.model_from:
        (profile / 'HiveyAI' / part.name).symlink_to(part.resolve())
    command = [args.browser, f'--user-data-dir={profile}', f'--remote-debugging-port={f.PORT}', '--no-first-run',
               '--password-store=basic', '--window-size=1440,900']
    if sys.platform != 'win32':
        command.insert(1, '--no-sandbox')
    browser = subprocess.Popen(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    results = []
    try:
        f.wait_for('the browser', f._up, 60)
        f.ask_from_new_tab('ask', 'Bonjour')
        panel = f.Target(f.wait_for('the panel', lambda: f.find_target(f.SIDEBAR), 30))
        f.wait_for('the panel page', lambda: panel.js("!!document.getElementById('input')"), 30)
        f.wait_answer(panel, 0, args.timeout)
        for name, start, question, check, expected in todo:
            tab = f.Target(f.new_tab(start))
            tab.call('Page.bringToFront')
            f.wait_for('the page', lambda: tab.js('document.readyState') == 'complete', 60)
            time.sleep(2)
            began = time.monotonic()
            before = f.send(panel, question)
            try:
                answer = f.wait_answer(panel, before, args.timeout)
                ok = bool(check(answer, tab))
            except Exception as error:  # A timeout or a lost tab is a failed task, not the end of the run.
                answer, ok = repr(error), False
            seconds = round(time.monotonic() - began)
            results.append({'id': name, 'pass': ok, 'seconds': seconds, 'expected': expected, 'answer': answer[:1500]})
            print(f"{'PASS' if ok else 'FAIL'}  {name}  {seconds} s  expected: {expected}  |  {answer[:160]!r}", flush=True)
            panel.shot(args.out / f'real-{name}.png')
    finally:
        browser.kill()
        browser.wait()
        shutil.rmtree(profile, ignore_errors=True)
    (args.out / 'real-sites.json').write_text(json.dumps(results, indent=2, ensure_ascii=False))
    passed = sum(r['pass'] for r in results)
    print(f'\nreal sites: {passed}/{len(results)}')
    sys.exit(0)


if __name__ == '__main__':
    main()
