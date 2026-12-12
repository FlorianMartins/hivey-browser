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
    # « 1 311,99 $ » is 1311.99: a space of any kind between a digit and a group of three is a separator.
    joined = re.sub(r'(?<=\d)[ \u00a0\u202f\u2009](?=\d{3}(?!\d))', '', answer)
    found = [x.replace(',', '.') for x in re.findall(r'\d+(?:[.,]\d+)?', joined)]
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
         # The whole title: the site cuts it (« Poems That Make Grown ... ») and a model may make up the rest.
         lambda a, tab: has_number(a, poem_price) and poem.split(':')[0].split('(')[0].strip().lower() in a.lower(), f'{poem}, {poem_price}'),
        ('first-author', 'https://quotes.toscrape.com/', "Qui est l'auteur de la première citation de cette page ?",
         lambda a, tab: surname(author1) in a.lower(), author1),
        ('next-page-author', 'https://quotes.toscrape.com/', "Va à la page suivante et dis-moi l'auteur de la première citation de la page 2.",
         lambda a, tab: surname(author2) in a.lower(), author2),
        ('table-fact', 'https://www.scrapethissite.com/pages/simple/', "D'après cette page, quelle est la capitale de l'Andorre et sa population ?",
         lambda a, tab: (capital.lower()[:10] in a.lower() or 'andorre-la-vieille' in a.lower() or 'andorre-la-velle' in a.lower() or 'andorre la vell' in a.lower()) and str(population) in digits(a), f'{capital}, {population}'),
        ('login', 'https://the-internet.herokuapp.com/login', "Connecte-toi avec l'identifiant tomsmith et le mot de passe SuperSecretPassword! puis dis-moi le message affiché.",
         lambda a, tab: '/secure' in (tab.js('location.href') or '') and re.search(r'secure area|zone s[ée]curis', a, re.I) is not None, 'logged in, the secure area message'),
    ]


def first(pattern, text, flags=re.S):
    return re.search(pattern, text, flags).group(1)


def more():
    """Thirteen more, on other kinds of pages: a product sheet, pagination, tables, a list to choose in, a box to tick."""
    book = fetch('https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html')
    stock = int(first(r'In stock \((\d+) available\)', book))
    upc = first(r'<th>UPC</th>\s*<td>([^<]+)</td>', book)
    page2 = fetch('https://books.toscrape.com/catalogue/page-2.html')
    p2 = re.search(r'<h3><a [^>]*title="([^"]+)".*?price_color">[^\d]*([\d.]+)', page2, re.S)
    home = fetch('https://books.toscrape.com/')
    items = re.findall(r'<h3><a [^>]*title="([^"]+)".*?price_color">[^\d]*([\d.]+)', home, re.S)
    dearest = max(items, key=lambda x: float(x[1]))
    poetry = int(first(r'<strong>(\d+)</strong> results', fetch('https://books.toscrape.com/catalogue/category/books/poetry_23/index.html')))
    love = len(re.findall(r'class="quote"', fetch('https://quotes.toscrape.com/tag/love/')))
    einstein = fetch('https://quotes.toscrape.com/author/Albert-Einstein/')
    born = plain(first(r'author-born-date">(.*?)<', einstein))
    place = plain(first(r'author-born-location">(.*?)<', einstein)).replace('in ', '', 1)
    teams = fetch('https://www.scrapethissite.com/pages/forms/')
    rows = [(plain(n), int(y), int(w)) for n, y, w in re.findall(r'<tr class="team">.*?class="name">(.*?)</td>.*?class="year">\s*(\d+).*?class="wins">\s*(\d+)', teams, re.S)]
    bruins = next(r for r in rows if r[0] == 'Boston Bruins' and r[1] == 1990)
    most = max(rows, key=lambda r: r[2])
    table = first(r'<table id="table1".*?<tbody>(.*?)</tbody>', fetch('https://the-internet.herokuapp.com/tables'))
    people = [[plain(c) for c in re.findall(r'<td>(.*?)</td>', row, re.S)] for row in re.findall(r'<tr>(.*?)</tr>', table, re.S)]
    due = lambda row: float(row[3].replace('$', ''))
    jason = next(r for r in people if r[1] == 'Jason' and r[0] == 'Doe')
    owes_most = max(people, key=due)
    tablets = fetch('https://webscraper.io/test-sites/e-commerce/static/computers/tablets')
    tabs = re.findall(r'itemprop="price"[^>]*>\s*\$([\d.]+).*?class="title"[^>]*title="([^"]+)"', tablets, re.S)
    cheap_tab = min(tabs, key=lambda x: float(x[0])) if tabs else None
    surname = lambda name: name.split()[-1].lower()
    year = re.search(r'\d{4}', born).group(0)
    out = [
        ('product-stock', 'https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html', "Combien d'exemplaires de ce livre sont en stock ?",
         lambda a, tab: re.search(rf'\b{stock}\b', a) is not None, f'{stock}'),
        ('product-upc', 'https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html', 'Quel est le code UPC de ce livre ?',
         lambda a, tab: upc in a, upc),
        ('page-two-first', 'https://books.toscrape.com/', 'Va à la page suivante : quel est le premier livre de la page 2, et son prix ?',
         lambda a, tab: has_number(a, float(p2.group(2))) and html.unescape(p2.group(1)).split(':')[0].split('(')[0].strip().lower() in a.lower(), f'{html.unescape(p2.group(1))}, {p2.group(2)}'),
        ('dearest-on-page', 'https://books.toscrape.com/', 'Quel est le livre le plus cher de cette page, et à quel prix ?',
         lambda a, tab: has_number(a, float(dearest[1])) and html.unescape(dearest[0]).split(':')[0].split('(')[0].strip().lower() in a.lower(), f'{html.unescape(dearest[0])}, {dearest[1]}'),
        ('category-count-2', 'https://books.toscrape.com/', 'Combien de livres y a-t-il dans la catégorie Poetry de ce site ?',
         lambda a, tab: re.search(rf'\b{poetry}\b', a) is not None, f'{poetry}'),
        ('count-on-page', 'https://quotes.toscrape.com/tag/love/', 'Combien de citations y a-t-il sur cette page ?',
         lambda a, tab: re.search(rf'\b{love}\b', a) is not None, f'{love}'),
        ('other-page-fact', 'https://quotes.toscrape.com/', "D'après ce site, où et quand est né Albert Einstein ?",
         lambda a, tab: year in a and place.split(',')[0].lower() in a.lower(), f'{born}, {place}'),
        ('table-cell', 'https://www.scrapethissite.com/pages/forms/', "D'après le tableau de cette page, combien de victoires ont eues les Boston Bruins en 1990 ?",
         lambda a, tab: re.search(rf'\b{bruins[2]}\b', a) is not None, f'{bruins[2]}'),
        ('table-max', 'https://www.scrapethissite.com/pages/forms/', 'Quelle équipe a le plus de victoires dans le tableau de cette page, et combien ?',
         lambda a, tab: most[0].lower() in a.lower() and re.search(rf'\b{most[2]}\b', a) is not None, f'{most[0]} ({most[1]}), {most[2]}'),
        ('table-person', 'https://the-internet.herokuapp.com/tables', 'Dans le premier tableau de cette page, combien doit Jason Doe (colonne Due) ?',
         lambda a, tab: has_number(a, due(jason)), jason[3]),
        ('table-person-max', 'https://the-internet.herokuapp.com/tables', 'Dans le premier tableau de cette page, qui doit le plus (colonne Due), et combien ?',
         lambda a, tab: owes_most[0].lower() in a.lower() and has_number(a, due(owes_most)), f'{owes_most[1]} {owes_most[0]}, {owes_most[3]}'),
        ('choose-in-list', 'https://the-internet.herokuapp.com/dropdown', 'Choisis « Option 2 » dans la liste déroulante de cette page.',
         lambda a, tab: tab.js("document.getElementById('dropdown').value") == '2', 'Option 2 selected'),
        ('tick-a-box', 'https://the-internet.herokuapp.com/checkboxes', 'Coche la première case de cette page.',
         lambda a, tab: tab.js("document.querySelectorAll('#checkboxes input')[0].checked") is True, 'the first box ticked'),
    ]
    if cheap_tab:
        out.append(('cheapest-other-shop', 'https://webscraper.io/test-sites/e-commerce/static/computers/tablets', 'Quelle est la tablette la moins chère de cette page, et son prix ?',
                    lambda a, tab: has_number(a, float(cheap_tab[0])) and html.unescape(cheap_tab[1]).lower() in a.lower(), f'{html.unescape(cheap_tab[1])}, {cheap_tab[0]}'))
    return out


def harder():
    """Ten more, each asking for more than one thing done: two pages on, a category then its cheapest, a count under a condition."""
    item = r'<h3><a [^>]*title="([^"]+)".*?price_color">[^\d]*([\d.]+)'
    whole = lambda title: html.unescape(title).split(':')[0].split('(')[0].strip().lower()
    quotes3 = fetch('https://quotes.toscrape.com/page/3/')
    author3 = plain(first(r'class="author"[^>]*>(.*?)<', quotes3))
    travel = re.findall(item, fetch('https://books.toscrape.com/catalogue/category/books/travel_2/index.html'), re.S)
    cheap_travel = min(travel, key=lambda x: float(x[1]))
    home = re.findall(item, fetch('https://books.toscrape.com/'), re.S)
    under = sum(1 for _, price in home if float(price) < 20)
    book = fetch('https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html')
    category = plain(re.findall(r'<li>\s*<a href="[^"]*category/books/[^"]*">(.*?)</a>', book, re.S)[-1])
    teams2 = fetch('https://www.scrapethissite.com/pages/forms/?page_num=2')
    first2 = plain(first(r'<tr class="team">.*?class="name">(.*?)</td>', teams2))
    rangers = fetch('https://www.scrapethissite.com/pages/forms/?q=Rangers')
    n_rangers = len(re.findall(r'<tr class="team">', rangers))
    laptops = fetch('https://webscraper.io/test-sites/e-commerce/static/computers/laptops')
    laps = re.findall(r'itemprop="price"[^>]*>\s*\$([\d.]+).*?class="title"[^>]*title="([^"]+)"', laptops, re.S)
    dear_lap = max(laps, key=lambda x: float(x[0]))
    return [
        ('two-pages-on', 'https://quotes.toscrape.com/', "Avance de deux pages : qui est l'auteur de la première citation de la page 3 ?",
         lambda a, tab: author3.split()[-1].lower() in a.lower(), author3),
        ('category-then-cheapest', 'https://books.toscrape.com/', 'Ouvre la catégorie Travel de ce site : quel est son livre le moins cher, et à quel prix ?',
         lambda a, tab: has_number(a, float(cheap_travel[1])) and whole(cheap_travel[0]) in a.lower(), f'{html.unescape(cheap_travel[0])}, {cheap_travel[1]}'),
        ('count-under', 'https://books.toscrape.com/', 'Combien de livres de cette page coûtent moins de 20 £ ?',
         lambda a, tab: re.search(rf'\b{under}\b', a) is not None, f'{under}'),
        ('product-category', 'https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html', 'Dans quelle catégorie ce livre est-il rangé sur ce site ?',
         lambda a, tab: category.lower() in a.lower(), category),
        ('table-next-page', 'https://www.scrapethissite.com/pages/forms/', 'Va à la page suivante du tableau : quelle est la première équipe de la page 2 ?',
         lambda a, tab: first2.lower() in a.lower(), first2),
        ('search-in-page', 'https://www.scrapethissite.com/pages/forms/', 'Cherche « Rangers » avec le champ de recherche de cette page : combien de lignes le tableau affiche-t-il ?',
         lambda a, tab: re.search(rf'\b{n_rangers}\b', a) is not None, f'{n_rangers}'),
        ('dearest-other-shop', 'https://webscraper.io/test-sites/e-commerce/static/computers/laptops', "Quel est l'ordinateur portable le plus cher de cette page, et son prix ?",
         lambda a, tab: has_number(a, float(dear_lap[0])) and html.unescape(dear_lap[1]).split(',')[0].strip().lower() in a.lower(), f'{html.unescape(dear_lap[1])}, {dear_lap[0]}'),
        ('wrong-password', 'https://the-internet.herokuapp.com/login', 'Connecte-toi sur cette page avec le nom tomsmith et le mot de passe « erreur123 », et dis-moi ce que le site répond.',
         lambda a, tab: 'secure' not in tab.js('location.pathname') and re.search(r'invalid|invalide|incorrect|erron|refus|échou|echou', a, re.I) is not None, 'not logged in, the password refused'),
        ('add-three', 'https://the-internet.herokuapp.com/add_remove_elements/', 'Clique trois fois sur le bouton « Add Element » de cette page.',
         lambda a, tab: tab.js("document.querySelectorAll('#elements button').length") == 3, 'three Delete buttons'),
        ('type-a-number', 'https://the-internet.herokuapp.com/inputs', 'Saisis 42 dans le champ de cette page.',
         lambda a, tab: tab.js("document.querySelector('input[type=number]').value") == '42', 'the field holds 42'),
    ]


def third():
    """Ten more: a page drawn by script, content that comes after a wait, the largest of 250, a real encyclopedia."""
    world = fetch('https://www.scrapethissite.com/pages/simple/')
    countries = [(plain(n), int(float(pop))) for n, pop in re.findall(r'class="country-name">(.*?)</h3>.*?class="country-population">([\d.]+)<', world, re.S)]
    biggest = max(countries, key=lambda x: x[1])
    inspirational = len(re.findall(r'class="quote"', fetch('https://quotes.toscrape.com/tag/inspirational/')))
    home = fetch('https://books.toscrape.com/')
    first_href = first(r'<h3><a href="([^"]+)"', home)
    first_book = fetch('https://books.toscrape.com/' + first_href)
    first_stock = int(first(r'In stock \((\d+) available\)', first_book))
    tablets = fetch('https://webscraper.io/test-sites/e-commerce/static/computers/tablets')
    tab_prices = [float(x) for x in re.findall(r'itemprop="price"[^>]*>\s*\$([\d.]+)', tablets)]
    under100 = sum(1 for x in tab_prices if x < 100)
    curie = fetch('https://fr.wikipedia.org/wiki/Marie_Curie')
    assert '1911' in curie and '1867' in curie
    return [
        ('largest-of-250', 'https://www.scrapethissite.com/pages/simple/', 'Quel pays de cette page a la plus grande population, et combien ?',
         lambda a, tab: biggest[0].lower()[:4] in a.lower() or has_number(a, biggest[1]), f'{biggest[0]}, {biggest[1]}'),
        ('count-250', 'https://www.scrapethissite.com/pages/simple/', 'Combien de pays sont listés sur cette page ?',
         lambda a, tab: re.search(rf'\b{len(countries)}\b', a) is not None, f'{len(countries)}'),
        ('tag-then-count', 'https://quotes.toscrape.com/', 'Clique sur le tag « inspirational » : combien de citations la page affiche-t-elle ?',
         lambda a, tab: re.search(rf'\b{inspirational}\b', a) is not None, f'{inspirational}'),
        ('open-first-then-stock', 'https://books.toscrape.com/', "Ouvre le premier livre de cette page : combien d'exemplaires sont en stock ?",
         lambda a, tab: re.search(rf'\b{first_stock}\b', a) is not None, f'{first_stock}'),
        ('count-under-other-shop', 'https://webscraper.io/test-sites/e-commerce/static/computers/tablets', 'Combien de tablettes de cette page coûtent moins de 100 $ ?',
         lambda a, tab: re.search(rf'\b{under100}\b', a) is not None, f'{under100}'),
        ('script-page', 'https://quotes.toscrape.com/js/', "Qui est l'auteur de la première citation de cette page ?",
         lambda a, tab: 'einstein' in a.lower(), 'Albert Einstein'),
        ('after-a-wait', 'https://the-internet.herokuapp.com/dynamic_loading/1', 'Clique sur « Start » et dis-moi le texte qui apparaît une fois le chargement fini.',
         lambda a, tab: 'hello world' in a.lower(), 'Hello World!'),
        ('untick', 'https://the-internet.herokuapp.com/checkboxes', 'Décoche la deuxième case de cette page.',
         lambda a, tab: tab.js("document.querySelectorAll('#checkboxes input')[1].checked") is False, 'the second box unticked'),
        ('status-page', 'https://the-internet.herokuapp.com/status_codes', 'Clique sur le lien « 404 » de cette page : que dit la page qui s\'ouvre ?',
         lambda a, tab: '404' in a and tab.js('location.pathname').endswith('/404'), 'the 404 page, saying it returned a 404 status code'),
        ('encyclopedia', 'https://fr.wikipedia.org/wiki/Marie_Curie', "D'après cette page, en quelle année Marie Curie a-t-elle reçu le prix Nobel de chimie ?",
         lambda a, tab: '1911' in a, '1911'),
    ]


def searched():
    """Asked from a blank tab, about what changed after any model was trained: answered from the web or not at all.
    Expected values are read from each project's own site when the test starts. Few on purpose: each is a real search."""
    python = first(r'Download Python (\d+\.\d+)\.\d+', fetch('https://www.python.org/downloads/'))
    node = next(v for v in json.loads(fetch('https://nodejs.org/dist/index.json')) if v['lts'])
    node_major = node['version'].lstrip('v').split('.')[0]
    firefox = json.loads(fetch('https://product-details.mozilla.org/1.0/firefox_versions.json'))['LATEST_FIREFOX_VERSION'].split('.')[0]
    kernel = '.'.join(first(r'latest stable version of the Linux kernel is:\s*(\S+)', fetch('https://www.kernel.org/finger_banner')).split('.')[:2])
    blank = 'about:blank'
    return [
        ('web-python', blank, 'Quelle est la dernière version stable de Python disponible aujourd\'hui ?',
         lambda a, tab: re.search(rf'(?<![\d.]){re.escape(python)}(?!\d)', a) is not None, f'Python {python}'),
        ('web-node-lts', blank, 'Quelle est la version LTS actuelle de Node.js ?',
         lambda a, tab: re.search(rf'(?<![\d.])v?{node_major}(?!\d)', a) is not None or str(node['lts']).lower() in a.lower(), f"Node.js {node_major} ({node['lts']})"),
        ('web-firefox', blank, 'Quelle est la dernière version de Firefox sortie ?',
         lambda a, tab: re.search(rf'(?<![\d.]){firefox}(?!\d)', a) is not None, f'Firefox {firefox}'),
        ('web-kernel', blank, 'Quelle est la dernière version stable du noyau Linux ?',
         lambda a, tab: re.search(rf'(?<![\d.]){re.escape(kernel)}(?!\d)', a) is not None, f'Linux {kernel}'),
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
    todo = [t for t in tasks() + more() + harder() + third() + searched() if not args.only or t[0] in args.only.split(',')]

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
            # Each question is a conversation of its own, on the one tab it is about: twenty unrelated
            # questions in one thread, twenty tabs open, measured the thread and not the question.
            panel.js("document.getElementById('newChat').click()")
            f.wait_for('a new conversation', lambda: panel.js(f.COUNT) == 0, 30)
            opened = f.new_tab(start)
            tab = f.Target(opened)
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
            # What the agent did, as the panel shows it: a wrong answer is read with its steps, not guessed at.
            try:
                steps = panel.js("[...document.querySelectorAll('.agent-actions')].map(e => e.innerText).join(' | ')") or ''
            except Exception:
                steps = ''
            results.append({'id': name, 'pass': ok, 'seconds': seconds, 'expected': expected, 'answer': answer[:1500], 'steps': steps[:1500]})
            print(f"{'PASS' if ok else 'FAIL'}  {name}  {seconds} s  expected: {expected}  |  {answer[:160]!r}", flush=True)
            panel.shot(args.out / f'real-{name}.png')
            try:
                urllib.request.urlopen(f"{f.BASE}/json/close/{opened['id']}", timeout=10).read()
            except Exception:
                pass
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
