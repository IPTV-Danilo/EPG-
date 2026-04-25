from playwright.sync_api import sync_playwright
import time

URL = "https://www.telered.com.ar/buscador-grilla"

def obtener_html():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto(URL, timeout=60000)

        # Esperar que cargue la grilla
        page.wait_for_timeout(8000)

        html = page.content()

        browser.close()
        return html
