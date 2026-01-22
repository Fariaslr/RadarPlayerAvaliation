from playwright.sync_api import sync_playwright
import time

url = "https://efootballhub.net/efootball23/player/89137029898200"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)  # Abre navegador visível
    page = browser.new_page()

    # Acessa a página do jogador
    page.goto(url, timeout=120000)

    # Espera a tabela principal carregar
    page.wait_for_selector("table", timeout=15000)

    print("\n📍 A página carregou.")
    print("⏸️ O Playwright Inspector vai pausar agora.")
    print("👉 Use a ferramenta de seleção (Pick Locator) para clicar no botão de manager boost.")
    print("👉 Copie o selector sugerido e depois cole no seu script principal.\n")

    # Pausa a execução e abre o Inspector
    page.pause()

    print("\n➡️ Continuando a execução...")

    # Aguarda um pouco antes de fechar
    time.sleep(3)

    browser.close()

print("🧪 Depuração finalizada!")
