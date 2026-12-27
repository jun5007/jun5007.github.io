"""Browser smoke tests: three viewport sizes and both language versions."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(root)))
Thread(target=server.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{server.server_port}"
try:
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for width, height in [(1440,900),(768,1024),(390,844)]:
            for locale, path in [("en","/"),("ko","/ko/")]:
                page = browser.new_page(viewport={"width":width,"height":height})
                errors = []
                page.on("pageerror", lambda err: errors.append(str(err)))
                assert page.goto(base+path).ok
                assert page.locator("html").get_attribute("lang") == locale
                assert page.locator("h1").count() == 1
                page.keyboard.press("Tab")
                assert page.locator(":focus").get_attribute("href") == "#content"
                for img in page.locator("img").all():
                    img.scroll_into_view_if_needed()
                    img.evaluate("el => el.decode()")
                    assert img.evaluate("el => el.naturalWidth > 0")
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), (width,locale)
                for file in ("cv","portfolio"):
                    response=page.request.get(base+f"/downloads/seokjun-lee-{file}-{locale}.pdf")
                    assert response.ok and response.body().startswith(b"%PDF-")
                page.goto(base+path+"#evidence")
                page.locator("[data-language-link]").first.click()
                assert page.url.endswith("#evidence")
                assert not errors, errors
                page.close()
                print(f"PASS: {locale} {width}x{height}")
        browser.close()
finally:
    server.shutdown()
