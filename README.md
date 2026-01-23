# ⚽ eFootball Radar Chart Generator

Este projeto é uma ferramenta de automação e visualização de dados desenvolvida em Python. Ela realiza a raspagem de dados (web scraping) do site **eFootballHUB**, coleta os atributos dos jogadores e gera automaticamente um **Gráfico de Radar (Radar Chart)** estilizado, similar aos encontrados nos jogos FIFA e PES.

O projeto permite simular builds personalizadas ou utilizar o nível máximo automático, além de aplicar o bônus de treinador (Manager Boost).

## 🚀 Funcionalidades

-   **Coleta Automática:** Navega e extrai dados usando `Playwright` (simula um usuário real).
-   **Dois Modos de Operação:**
    1.  **Automático:** Aplica o "Max Level" para obter o melhor overall possível.
    2.  **Personalizado:** Permite definir manualmente a distribuição de pontos de progresso.
-   **Suporte a Manager Boost:** Ativa automaticamente o bônus de proficiência (+2/+3 nos atributos) se disponível.
-   **Visualização de Dados:**
    -   Gera um gráfico de radar com as médias de 6 pilares: *Shooting, Passing, Dribbling, Dexterity, Defense, Physical*.
    -   Exporta gráficos em **PNG com fundo transparente** (ideal para thumbnails e overlays).
-   **Organização:**
    -   Salva as imagens geradas na pasta `assets/`.
    -   Salva os dados brutos (JSON) na pasta `data/`.

## 🛠️ Tecnologias Utilizadas

-   [Python 3](https://www.python.org/)
-   [Playwright](https://playwright.dev/) (Automação de navegador)
-   [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/) (Parsing de HTML)
-   [Matplotlib](https://matplotlib.org/) & [NumPy](https://numpy.org/) (Geração de gráficos)

## 📦 Instalação

1.  **Clone o repositório:**
    ```bash
    git clone [https://github.com/Fariaslr/RadarPlayerAvaliation.git](https://github.com/Fariaslr/RadarPlayerAvaliation.git)
    cd NOME-DO-REPO
    ```

2.  **Crie um ambiente virtual (Opcional, mas recomendado):**
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Linux/Mac
    source venv/bin/activate
    ```

3.  **Instale as dependências:**
    ```bash
    pip install playwright beautifulsoup4 matplotlib numpy
    ```

4.  **Instale os navegadores do Playwright:**
    ```bash
    playwright install chromium
    ```

## ⚙️ Como Usar

1.  Abra o arquivo principal (ex: `main.py`) e edite a variável `url` com o link do jogador desejado no eFootballHUB:
    ```python
    url = "[https://efootballhub.net/efootball23/player/89137029898200](https://efootballhub.net/efootball23/player/89137029898200)"
    ```

2.  Se desejar usar o **Modo Personalizado**, edite o dicionário `meu_build` no código:
    ```python
    meu_build = {
        "Shooting": 8,
        "Passing": 4,
        "Dribbling": 8,
        # ...
    }
    ```

3.  Execute o script:
    ```bash
    python main.py
    ```

4.  Siga as instruções no terminal:
    -   Digite `1` para Automático (Max Level).
    -   Digite `2` para Personalizado (Seus pontos manuais).

5.  Verifique os resultados:
    -   O gráfico será salvo em `assets/Radar_NomeDoJogador.png`.
    -   O JSON com os dados será salvo em `data/Ficha NomeDoJogador.json`.

## 📂 Estrutura do Projeto

Com certeza! Um bom README.md é essencial para que outras pessoas (e você mesmo no futuro) entendam como instalar e usar o seu projeto.

Aqui está uma sugestão completa e profissional.

1. Descrição do Repositório (About)
Copie e cole isso na seção "About" (barra lateral direita) do seu repositório no GitHub:

Descrição: Ferramenta de automação em Python que coleta dados de jogadores do eFootballHUB via Playwright e gera gráficos de radar personalizados (estilo FIFA/PES) com fundo transparente usando Matplotlib.

Tags: python, playwright, matplotlib, web-scraping, efootball, data-visualization

2. Arquivo README.md
Crie um arquivo chamado README.md na raiz do seu projeto e cole o conteúdo abaixo:

Markdown
# ⚽ eFootball Radar Chart Generator

Este projeto é uma ferramenta de automação e visualização de dados desenvolvida em Python. Ela realiza a raspagem de dados (web scraping) do site **eFootballHUB**, coleta os atributos dos jogadores e gera automaticamente um **Gráfico de Radar (Radar Chart)** estilizado, similar aos encontrados nos jogos FIFA e PES.

O projeto permite simular builds personalizadas ou utilizar o nível máximo automático, além de aplicar o bônus de treinador (Manager Boost).

## 🚀 Funcionalidades

-   **Coleta Automática:** Navega e extrai dados usando `Playwright` (simula um usuário real).
-   **Dois Modos de Operação:**
    1.  **Automático:** Aplica o "Max Level" para obter o melhor overall possível.
    2.  **Personalizado:** Permite definir manualmente a distribuição de pontos de progresso.
-   **Suporte a Manager Boost:** Ativa automaticamente o bônus de proficiência (+2/+3 nos atributos) se disponível.
-   **Visualização de Dados:**
    -   Gera um gráfico de radar com as médias de 6 pilares: *Shooting, Passing, Dribbling, Dexterity, Defense, Physical*.
    -   Exporta gráficos em **PNG com fundo transparente** (ideal para thumbnails e overlays).
-   **Organização:**
    -   Salva as imagens geradas na pasta `assets/`.
    -   Salva os dados brutos (JSON) na pasta `data/`.

## 🛠️ Tecnologias Utilizadas

-   [Python 3](https://www.python.org/)
-   [Playwright](https://playwright.dev/) (Automação de navegador)
-   [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/) (Parsing de HTML)
-   [Matplotlib](https://matplotlib.org/) & [NumPy](https://numpy.org/) (Geração de gráficos)

## 📦 Instalação

1.  **Clone o repositório:**
    ```bash
    git clone [https://github.com/SEU-USUARIO/NOME-DO-REPO.git](https://github.com/SEU-USUARIO/NOME-DO-REPO.git)
    cd NOME-DO-REPO
    ```

2.  **Crie um ambiente virtual (Opcional, mas recomendado):**
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Linux/Mac
    source venv/bin/activate
    ```

3.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Instale os navegadores do Playwright:**
    ```bash
    playwright install chromium
    ```

## ⚙️ Como Usar

1.  Abra o arquivo principal (ex: `main.py`) e edite a variável `url` com o link do jogador desejado no eFootballHUB:
    ```python
    url = "[https://efootballhub.net/efootball23/player/89137029898200](https://efootballhub.net/efootball23/player/89137029898200)"
    ```

2.  Se desejar usar o **Modo Personalizado**, edite o dicionário `meu_build` no código:
    ```python
    meu_build = {
        "Shooting": 8,
        "Passing": 4,
        "Dribbling": 8,
        # ...
    }
    ```

3.  Execute o script:
    ```bash
    python main.py
    ```

4.  Siga as instruções no terminal:
    -   Digite `1` para Automático (Max Level).
    -   Digite `2` para Personalizado (Seus pontos manuais).

5.  Verifique os resultados:
    -   O gráfico será salvo em `assets/Radar_NomeDoJogador.png`.
    -   O JSON com os dados será salvo em `data/Ficha NomeDoJogador.json`.

## 📂 Estrutura do Projeto

├── assets/ # Imagens geradas (PNG Transparente) ├── data/ # Arquivos JSON com os atributos coletados ├── main.py # Script principal ├── README.md # Documentação └── requirements.txt # Lista de dependências

## 🤝 Contribuição

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou enviar pull requests.

## 📝 Licença

Este projeto está sob a licença MIT.