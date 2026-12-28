"""Writes data-les/go.json: the links from every structure of the 3D bodies to its photographs and to the Histology, Embryology and Radiology atlases.
Start a web server in the main folder (python3 -m http.server 8170), then: python3 tools/golinks.py [address]
Run it again when photographs, histowords.js, embwords.js or radwords.js have changed."""
import asyncio, json, sys, re
from playwright.async_api import async_playwright
URL = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8170/'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--no-sandbox'])
        c = await b.new_context(service_workers='block', locale='en'); await c.route(re.compile('googleapis'), lambda r: r.abort())
        g = await c.new_page(); await g.goto(URL); v = re.search(r'v=(ui\w+)', await g.content())[1]
        await g.goto(URL + '#library=liver'); await g.wait_for_selector('.libO h3', timeout=90000)
        t = await g.evaluate(f"import('./library.js?v={v}').then(m => m.table())"); await b.close()
    t['ix'] = dict(sorted(t['ix'].items())); json.dump(t, open('data-les/go.json', 'w'), ensure_ascii=False, separators=(',', ':')); R = t['rows']
    print(len(t['ix']), 'names;', 'photographs', sum(1 for r in R if r[1]), 'histology', sum(1 for r in R if r[3]), 'embryology', sum(1 for r in R if r[4]), 'radiology', sum(1 for r in R if r[5]))
asyncio.run(main())
