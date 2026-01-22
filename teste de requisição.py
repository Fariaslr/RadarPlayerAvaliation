from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import json
import time
import re

print("Escolha o modo de coleta:")
print("1 - Automático (Max Level / Melhor Overall)")
print("2 - Personalizado (Definir pontos manuais)")
opcao = input("Digite o número (1 ou 2): ")

meu_build = {}
if opcao == "2":
    meu_build = {
        "Shooting": 8,
        "Passing": 4,
        "Dribbling": 8,
        "Dexterity": 8,
        "Lower Body Strength": 8,
        "Aerial Strength": 4
    }

url = "https://efootballhub.net/efootball23/player/89137029898200"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto(url, timeout=120000)
    page.wait_for_selector("table", timeout=15000)

    # 1) Max Level automático
    if opcao == "1":
        try:
            max_btn = page.get_by_text("Max Level", exact=False)
            if max_btn.count():
                max_btn.first.click()
                time.sleep(1)
        except Exception as e:
            print("Erro no Max Level:", e)

    # 2) Build personalizado
    if opcao == "2":
        try:
            reset_btn = page.get_by_text("Reset", exact=True)
            if reset_btn.count():
                reset_btn.click()
                time.sleep(1)
        except:
            pass
        for categoria, valor in meu_build.items():
            try:
                campo = page.locator(f"tr:has-text('{categoria}') input[type='number']")
                if campo.count():
                    campo.fill(str(valor))
                    page.click("body")
                    time.sleep(0.3)
            except Exception as e:
                print(f"Erro ao setar {categoria}: {e}")

    # 3) Manager Boost
    try:
        manager_btn = page.locator("#boost-icon")
        if manager_btn.count():
            manager_btn.click()
            time.sleep(1)
    except Exception as e:
        print("Erro ao clicar no Manager Boost:", e)

    time.sleep(2)

    # Captura o HTML final
    html = page.content()

    # Coleta o nome via Playwright
    try:
        player_name = page.locator("#player-name").first.inner_text().strip()
    except:
        player_name = None

    # Tenta pegar textos adicionais
    style_texts = []
    try:
        for text_option in ["Prolific Winger"]:
            try:
                el = page.get_by_text(text_option, exact=True)
                if el.count():
                    style_texts.append(el.first.inner_text().strip())
            except:
                pass
    except:
        pass

    try:
        img_el = page.locator(".player-image").first
        player_image_src = img_el.get_attribute("src") if img_el.count() else None
    except:
        player_image_src = None

    try:
        ov_el = page.locator(".overall-field-image").first
        overall_icon_src = ov_el.get_attribute("src") if ov_el.count() else None
    except:
        overall_icon_src = None

    browser.close()

# --- Interpretar com BeautifulSoup ---
soup = BeautifulSoup(html, "html.parser")

player_data = {
    "modo": "automatico" if opcao == "1" else "personalizado",
    "build": meu_build,
    "nome_jogador": player_name,
    "style_texts": style_texts,
    "player_image": player_image_src,
    "overall_icon": overall_icon_src,
    "atributos": {}
}

for tr in soup.find_all("tr"):
    th = tr.find("th")
    td_valor = tr.find("td", class_="ability") or tr.find("td", class_="stat-value")
    if th and td_valor:
        stat_name = th.get_text(strip=True)
        stat_value = td_valor.get_text(strip=True)
        player_data["atributos"][stat_name] = stat_value

# --- Nome dinâmico do arquivo ---
if player_name:
    # Remove caracteres inválidos para arquivos
    safe_name = re.sub(r"[\\/:\*\?\"<>\|]", "", player_name)
else:
    safe_name = "Jogador"

filename = f"Ficha {safe_name}.json"

with open(filename, "w", encoding="utf-8") as f:
    json.dump(player_data, f, indent=4, ensure_ascii=False)

print(f"🟢 JSON salvo como: {filename}")
