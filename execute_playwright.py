# execute_playwright.py - simple Playwright wrapper to perform actions
# Requires: playwright installed and playwright drivers installed via `playwright install`
from playwright.sync_api import sync_playwright
import time

class PlaywrightExecutor:
    def __init__(self, headless=True):
        self.headless = headless

    def run(self, actions):
        # actions: list of dicts like {"action": "goto", "url": ...} or {"action": "click", "selector": ...}
        results = []
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=self.headless)
            page = browser.new_page()
            for a in actions:
                act = a.get('action')
                try:
                    if act == 'goto':
                        url = a.get('url')
                        page.goto(url, timeout=15000)
                        results.append({'status':'ok','action':'goto','url':url})
                    elif act == 'click':
                        sel = a.get('selector')
                        page.click(sel)
                        results.append({'status':'ok','action':'click','selector':sel})
                    elif act == 'text':
                        sel = a.get('selector')
                        text = page.query_selector(sel).inner_text()
                        results.append({'status':'ok','action':'text','selector':sel,'text':text})
                    elif act == 'type':
                        sel = a.get('selector')
                        txt = a.get('text','')
                        page.fill(sel, txt)
                        results.append({'status':'ok','action':'type','selector':sel})
                    time.sleep(0.5)
                except Exception as e:
                    results.append({'status':'error','action':act,'error': str(e)})
            browser.close()
        return results

# Example usage:
if __name__ == '__main__':
    ex = PlaywrightExecutor(headless=True)
    actions = [
        {'action':'goto','url':'https://example.com'},
        {'action':'text','selector':'h1'}
    ]
    print(ex.run(actions))
