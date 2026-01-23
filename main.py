from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import json
import time
import re
import os  # <--- Importante para criar as pastas
import numpy as np
import matplotlib.pyplot as plt

# ==============================================================================
# CONFIGURAÇÕES E INPUTS
# ==============================================================================

# Definição das pastas de saída
PASTA_IMAGENS = "assets"
PASTA_DADOS = "data"

# Cria as pastas se não existirem
os.makedirs(PASTA_IMAGENS, exist_ok=True)
os.makedirs(PASTA_DADOS, exist_ok=True)

url = "https://efootballhub.net/efootball23/player/89137029898200"

print("="*40)
print("COLETA E GERAÇÃO DE GRÁFICO EFOOTBALL")
print("="*40)
print(f"📂 As imagens serão salvas em: /{PASTA_IMAGENS}")
print(f"📂 Os JSONs serão salvos em:   /{PASTA_DADOS}")
print("-" * 40)

print("Escolha o modo de coleta:")
print("1 - Automático (Max Level / Melhor Overall)")
print("2 - Personalizado (Definir pontos manuais)")
opcao = input("Digite o número (1 ou 2): ")

meu_build = {}
if opcao == "2":
    print("\nConfigurando build manual...")
    meu_build = {
        "Shooting": 8,
        "Passing": 4,
        "Dribbling": 8,
        "Dexterity": 8,
        "Lower Body Strength": 8,
        "Aerial Strength": 4
    }

# ==============================================================================
# 1. FUNÇÃO DE RASPAGEM DE DADOS (SCRAPER)
# ==============================================================================
def raspar_dados(url, opcao, meu_build):
    print("\n🚀 Iniciando navegador...")
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(url, timeout=120000)
        
        try:
            page.wait_for_selector("table", timeout=15000)
        except:
            print("⚠️ Tempo excedido aguardando tabela, tentando continuar...")

        # --- 1) Max Level automático ---
        if opcao == "1":
            try:
                max_btn = page.get_by_text("Max Level", exact=False)
                if max_btn.count():
                    max_btn.first.click()
                    time.sleep(1)
                    print("✅ Max Level aplicado.")
            except Exception as e:
                print("⚠️ Erro no Max Level:", e)

        # --- 2) Build personalizado ---
        if opcao == "2":
            try:
                reset_btn = page.get_by_text("Reset", exact=True)
                if reset_btn.count():
                    reset_btn.click()
                    time.sleep(1)
            except:
                pass
            
            print("⚙️ Aplicando pontos manuais...")
            for categoria, valor in meu_build.items():
                try:
                    campo = page.locator(f"tr:has-text('{categoria}') input[type='number']")
                    if campo.count():
                        campo.fill(str(valor))
                        page.click("body")
                        time.sleep(0.2)
                except Exception as e:
                    print(f"⚠️ Erro ao setar {categoria}: {e}")

        # --- 3) Manager Boost ---
        try:
            manager_btn = page.locator("#boost-icon")
            if manager_btn.count():
                manager_btn.click()
                time.sleep(1)
                print("✅ Manager Boost ativado.")
        except Exception as e:
            print("⚠️ Erro ao clicar no Manager Boost:", e)

        time.sleep(2)

        html = page.content()
        
        try:
            player_name = page.locator("#player-name").first.inner_text().strip()
        except:
            player_name = "Jogador Desconhecido"

        browser.close()

    soup = BeautifulSoup(html, "html.parser")
    atributos_brutos = {}

    for tr in soup.find_all("tr"):
        th = tr.find("th")
        td_valor = tr.find("td", class_="stat-value") or tr.find("td", class_="ability")
        
        if th and td_valor:
            stat_name = th.get_text(strip=True)
            stat_value = td_valor.get_text(strip=True)
            atributos_brutos[stat_name] = stat_value

    return player_name, atributos_brutos

# ==============================================================================
# 2. FUNÇÃO DE CÁLCULO E GERAÇÃO DO GRÁFICO
# ==============================================================================
def gerar_grafico(player_name, atributos_str):
    print(f"\n📊 Gerando gráfico para: {player_name}")

    stats = {}
    for key, value in atributos_str.items():
        if value.isdigit():
            stats[key] = int(value)
        else:
            stats[key] = 0

    radar_stats = {
        "DRI": (stats.get("Ball Control", 0) + stats.get("Dribbling", 0) + 
                stats.get("Tight Possession", 0) + stats.get("Balance", 0)) / 4,
        "PAS": (stats.get("Low Pass", 0) + stats.get("Lofted Pass", 0) + 
                stats.get("Place Kicking", 0) + stats.get("Curl", 0)) / 4,
        "SHO": (stats.get("Finishing", 0) + stats.get("Place Kicking", 0) + 
                stats.get("Offensive Awareness", 0)) / 3,
        "VEL": (stats.get("Speed", 0) + stats.get("Acceleration", 0)) / 2,
        "DEF": (stats.get("Defensive Awareness", 0) + stats.get("Tackling", 0) + 
                stats.get("Aggression", 0) + stats.get("Defensive Engagement", 0) + 
                stats.get("Heading", 0)) / 5,
        "FIS": (stats.get("Physical Contact", 0) + stats.get("Stamina", 0) + 
                stats.get("Jump", 0)) / 3
    }

    labels = list(radar_stats.keys())
    values = list(radar_stats.values())

    values += values[:1]
    angles = np.linspace(0, 2 * np.pi, len(labels), endpoint=False).tolist()
    angles += angles[:1]

    fig, ax = plt.subplots(figsize=(7, 7), subplot_kw=dict(polar=True))

    ax.set_ylim(0, 100)
    ax.grid(True, alpha=0.3)
    ax.set_yticklabels([])
    ax.set_theta_offset(np.pi / 2)
    ax.set_theta_direction(-1)
    ax.set_thetagrids(np.degrees(angles[:-1]), labels, color="black", fontsize=10, weight="bold")
    ax.plot(angles, values, linewidth=2, color="#1f77b4")
    ax.fill(angles, values, alpha=0.35, color="#1f77b4")

    for angle, value in zip(angles[:-1], values[:-1]):
        ax.text(
            angle, value + 8, f"{value:.0f}", 
            ha="center", va="center", fontsize=9, fontweight="bold", color="#111111"
        )

    # Limpeza do nome para usar no arquivo
    safe_name = re.sub(r"[\\/:\*\?\"<>\|]", "", player_name)
    ax.set_title(f"{safe_name} – Radar Stats", color="black", pad=20, weight="bold", size=12)
    plt.subplots_adjust(top=0.85, bottom=0.08, left=0.08, right=0.92)

    # --- SALVANDO A IMAGEM NA PASTA ASSETS ---
    caminho_imagem = os.path.join(PASTA_IMAGENS, f"Radar_{safe_name}.png")
    plt.savefig(caminho_imagem, dpi=300, bbox_inches="tight",transparent=True)
    print(f"🖼️  Gráfico salvo em: {caminho_imagem}")
    
    # --- SALVANDO O JSON NA PASTA DATA ---
    caminho_json = os.path.join(PASTA_DADOS, f"Ficha {safe_name}.json")
    with open(caminho_json, "w", encoding="utf-8") as f:
        data_save = {
            "nome": player_name, 
            "atributos_raw": atributos_str, 
            "medias_radar": radar_stats
        }
        json.dump(data_save, f, indent=4, ensure_ascii=False)
    print(f"💾 JSON salvo em: {caminho_json}")

    plt.show()

# ==============================================================================
# EXECUÇÃO PRINCIPAL
# ==============================================================================

if __name__ == "__main__":
    nome_jogador, dados_atributos = raspar_dados(url, opcao, meu_build)
    
    if dados_atributos:
        gerar_grafico(nome_jogador, dados_atributos)
    else:
        print("❌ Falha ao coletar atributos.")