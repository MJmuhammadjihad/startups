"""Exercise the checked-in atlas offline. Use --export to refresh all four CSV files."""
import argparse
import shutil
import sys
from collections import Counter
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from atlas import HTML, ROOT, read_data, require, selections

URL = "http://localhost:3987/"


def exercise(browser, write_exports):
    rows = read_data()
    review = selections(rows)
    companies = [x for x in rows if not x.get("lead") and not x.get("form")]
    context = browser.new_context(accept_downloads=True, offline=True,
                                  viewport={"width": 1366, "height": 880})
    page = context.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))

    def route(request):
        if request.request.url == URL:
            request.fulfill(path=str(HTML), content_type="text/html")
        else:
            errors.append(request.request.url)
            request.abort()

    page.route("**/*", route)
    page.goto(URL)

    def click(selector):
        page.locator(selector).first.click()

    def total(expected):
        actual = int(page.inner_text("#total").replace(",", ""))
        require(actual == expected, f"Expected {expected}, saw {actual}")

    def export(name):
        total(len(review[name]))
        with page.expect_download(timeout=60000) as event:
            click("#export")
        content = event.value.path().read_bytes()
        file = ROOT / f"VentureAtlas-{name}.csv"
        if write_exports:
            file.write_bytes(content)
        else:
            require(file.read_bytes() == content, f"Stale export {name}")
        print(f"Checked {name} in Chromium")

    total(len(companies))
    click("[data-save]")
    page.reload()
    click("[data-page=saved]")
    total(1)
    click(".card [data-save]")
    total(0)
    click("#home")
    click("[data-fresh]")
    export("Additions")
    click("nav [data-page=leads]")
    export("Recheck")
    click("[data-lens=repeated]")
    total(sum(x.get("repeatYear") == "Same year" for x in review["Recheck"]))
    click("article [data-detail]")
    require(page.locator('#details a[href*="sec.gov"]').count() >= 2, "Missing related filing")
    page.keyboard.press("Escape")
    click("[data-lens=follow]")
    export("Followup")
    for group in ["recheck", "pending", "filings", "follow", "leads"]:
        click("[data-lens=" + group + "]")
        subset = review["Lead-Review"] if group == "leads" else review["Followup"]
        if group == "recheck":
            subset = review["Recheck"]
        if group in ("pending", "filings"):
            subset = [v for v in subset if v["lead"] == (1 if group == "pending" else 2)]
        total(len(subset))
        if group == "leads":
            export("Lead-Review")
        for result, size in Counter(x["review"] for x in subset).items():
            click(f'[data-outcome="{result}"]')
            total(size)
    click('[data-outcome="Founding year"]')
    click("article [data-detail]")
    target = page.evaluate("byId.get(cur).target")
    click("#details [data-detail]")
    require(target and page.evaluate("cur") == target, "Broken review link")
    page.keyboard.press("Escape")
    click("[data-page=forms]")
    total(sum(bool(x.get("form")) for x in rows))
    page.fill("#query", "zzzz-no-company-zzzz")
    total(0)
    click("#clearq")
    for width in [320, 390, 768, 1366]:
        page.set_viewport_size({"width": width, "height": 880})
        for view in ("explore", "forms", "leads"):
            click(f"nav [data-page={view}]")
            require(page.evaluate("document.body.scrollWidth <= innerWidth"),
                    f"Overflow in {view} at {width}px")
    context.close()
    require(not errors, f"Unexpected requests or script errors {errors}")
    print("Offline interaction checks passed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export", action="store_true", help="Overwrite the four repository CSVs")
    args = parser.parse_args()
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=shutil.which("chromium"))
        try:
            exercise(browser, args.export)
        finally:
            browser.close()
