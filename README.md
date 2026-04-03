# Transfermarkt Team Scraper

**Languages / Idiomas:**

- 🇧🇷 [Português](#português)
- 🇺🇸 [English](#english)

-----

## Português

Scraper Python para extrair dados de jogos de qualquer time do Transfermarkt, incluindo estatísticas detalhadas de múltiplas temporadas.

### 📊 Visão Geral

Este projeto automatiza a coleta de informações sobre todos os jogos de um time específico disponíveis no Transfermarkt, gerando um arquivo CSV consolidado com:

- Informações básicas do jogo (data, horário, campeonato, etc)
- Dados dos times (mandante, visitante, treinador)
- Estatísticas detalhadas (posse de bola, chutes, defesa, etc)
- Informações da partida (estádio, árbitros, público)

### 🎯 Características

✅ **34 colunas** com dados completos
✅ **Abrangência temporal:** 1990 até 2026
✅ **Extração automática** de estatísticas de cada jogo
✅ **Tratamento de erros** e validação de dados
✅ **Encoding UTF-8** para compatibilidade com Excel
✅ **Delay entre requisições** para respeitar o servidor

### 📋 Colunas do CSV

#### Informações Básicas

- Campeonato
- Rodada
- Data
- Horário
- Mandante
- Visitante
- Sistema de Jogo
- Treinador
- Público
- Resultado
- Link do Jogo

#### Estatísticas do Jogo

- Posse de bola mandante / visitante
- Tentativas de gol mandante / visitante
- Chutes para fora mandante / visitante
- Defesa/Bloqueios mandante / visitante
- Escanteios mandante / visitante
- Cobranças de falta mandante / visitante
- Faltas mandante / visitante
- Impedimentos mandante / visitante

#### Informações da Partida

- Estádio
- Árbitro
- Assistente 1 e 2
- Vídeo-árbitro 1 e 2
- Capacidade disponível
- Match ID

### 🚀 Como Usar

#### Pré-requisitos

```bash
Python 3.7+
requests
beautifulsoup4
```

#### Instalação

1. Clone o repositório:

```bash
git clone https://github.com/danielbranda0/Web-Scraper-do-Transfermarkt.git
cd Web-Scraper-do-Transfermarkt
```

1. Instale as dependências:

```bash
pip install -r requirements.txt
```

#### Executar o Scraper

Execute o arquivo principal:

```bash
python scraper.py
```

O script irá:

1. Fazer scraping de todos os jogos do período configurado
1. Extrair estatísticas detalhadas de cada jogo
1. Gerar um arquivo CSV com nome descritivo

#### Saída do CSV

O arquivo CSV gerado terá um nome descritivo no formato:

```
{CLUB_DISPLAY_NAME}_{START_YEAR}-{END_YEAR}_{total_jogos}_jogos.csv
```

**Exemplos:**

- `EC Vitória_1990-2026_2847_jogos.csv`
- `SE Palmeiras_2020-2025_156_jogos.csv`
- `CR Flamengo_2015-2026_347_jogos.csv`

### 📁 Estrutura do Projeto

```
transfermarkt-team-scraper/
├── README.md
├── requirements.txt
├── scraper.py              # Script principal (configurável para qualquer time)
├── scraper_single_season.py        # Script para 1 temporada (teste)
├── scraper_multiple_seasons.py     # Script para múltiplas temporadas (legado)
└── .gitignore
```

### ⚙️ Configuração

#### Arquivo Principal: `scraper.py`

Este é o **arquivo principal** que você deve usar. Ele é totalmente configurável para qualquer time!

Edite as primeiras linhas do arquivo:

```python
# ID e nome do time (encontre em transfermarkt.com.br)
CLUB_ID = 2125
CLUB_NAME = "esporte-clube-vitoria"
CLUB_DISPLAY_NAME = "EC Vitória"

# Período de coleta
START_YEAR = 1990
END_YEAR = 2026
```

#### Como Encontrar o ID e Nome do Seu Time

1. Acesse https://www.transfermarkt.com.br
1. Procure pelo time desejado
1. Na URL, você verá algo como: `/seu-time-url/spielplan/verein/2125`
- `2125` é o **CLUB_ID**
- `seu-time-url` é o **CLUB_NAME**
- Use um nome legível em **CLUB_DISPLAY_NAME**

#### Exemplos de Configuração

**EC Vitória (1990-2026):**

```python
CLUB_ID = 2125
CLUB_NAME = "esporte-clube-vitoria"
CLUB_DISPLAY_NAME = "EC Vitória"
START_YEAR = 1990
END_YEAR = 2026
```

**Palmeiras (2020-2025):**

```python
CLUB_ID = 1023
CLUB_NAME = "se-palmeiras-sao-paulo"
CLUB_DISPLAY_NAME = "SE Palmeiras"
START_YEAR = 2020
END_YEAR = 2025
```

**Flamengo (2015-2026):**

```python
CLUB_ID = 1070
CLUB_NAME = "cr-flamengo"
CLUB_DISPLAY_NAME = "CR Flamengo"
START_YEAR = 2015
END_YEAR = 2026
```

### ⏱️ Tempo de Execução Estimado

- **1 temporada:** ~30 segundos a 2 minutos (depende do número de jogos)
- **Múltiplas temporadas:** Várias horas (depende do total de jogos)

#### Rodar em Background

Se quiser rodar o script e deixar executando em background:

**Windows:**

```bash
start python scraper.py
```

**Linux/Mac:**

```bash
nohup python scraper.py &
```

### 🔧 Ajustes Finos

#### Modificar Delays

Se quiser acelerar (cuidado com o servidor):

```python
time.sleep(0.3)  # Delay entre requisições de estatísticas
time.sleep(1)    # Delay entre temporadas
```

Recomenda-se **não diminuir muito** para respeitar o servidor do Transfermarkt.

### 🐛 Troubleshooting

#### Erro: “ModuleNotFoundError: No module named ‘requests’”

```bash
pip install requests beautifulsoup4
```

#### Erro: “dict contains fields not in fieldnames”

Certifique-se que está usando a versão corrigida do script.

#### CSV com caracteres estranhos

O arquivo já usa `utf-8-sig`, abra no Excel com encoding UTF-8.

### ⚖️ Notas Importantes

- Este scraper respeita delays entre requisições para não sobrecarregar o servidor
- Os dados são extraídos do site público Transfermarkt
- Use responsavelmente e de acordo com os termos de serviço do site
- Funciona apenas com times disponíveis no Transfermarkt.com.br
- Alguns jogos antigos podem não ter todas as estatísticas disponíveis

### 📝 Licença

Este projeto é fornecido como está, para fins educacionais.

### 🤝 Contribuições

Sugestões e melhorias são bem-vindas!

### 📧 Contato

Para dúvidas ou sugestões, abra uma issue no repositório.

-----

## English

Python scraper to extract match data from any team on Transfermarkt, including detailed statistics from multiple seasons.

### 📊 Overview

This project automates the collection of information about all matches of a specific team available on Transfermarkt, generating a consolidated CSV file with:

- Basic match information (date, time, competition, etc)
- Team data (home team, away team, coach)
- Detailed statistics (ball possession, shots, defense, etc)
- Match information (stadium, referees, attendance)

### 🎯 Features

✅ **34 columns** with complete data
✅ **Temporal coverage:** 1990 to 2026
✅ **Automatic extraction** of statistics from each match
✅ **Error handling** and data validation
✅ **UTF-8 encoding** for Excel compatibility
✅ **Delays between requests** to respect the server

### 📋 CSV Columns

#### Basic Information

- Competition
- Round
- Date
- Time
- Home Team
- Away Team
- Formation
- Coach
- Attendance
- Result
- Match Link

#### Match Statistics

- Ball possession home / away
- Shots on target home / away
- Shots off target home / away
- Tackles/Blocks home / away
- Corners home / away
- Free kicks home / away
- Fouls home / away
- Offsides home / away

#### Match Information

- Stadium
- Referee
- Assistant 1 and 2
- VAR 1 and 2
- Available capacity
- Match ID

### 🚀 How to Use

#### Prerequisites

```bash
Python 3.7+
requests
beautifulsoup4
```

#### Installation

1. Clone the repository:

```bash
git clone https://github.com/danielbranda0/Web-Scraper-do-Transfermarkt.git
cd Web-Scraper-do-Transfermarkt
```

1. Install dependencies:

```bash
pip install -r requirements.txt
```

#### Run the Scraper

Execute the main file:

```bash
python scraper.py
```

The script will:

1. Scrape all matches from the configured period
1. Extract detailed statistics from each match
1. Generate a CSV file with a descriptive name

#### CSV Output

The generated CSV file will have a descriptive name in the format:

```
{CLUB_DISPLAY_NAME}_{START_YEAR}-{END_YEAR}_{total_matches}_matches.csv
```

**Examples:**

- `EC Vitória_1990-2026_2847_matches.csv`
- `SE Palmeiras_2020-2025_156_matches.csv`
- `CR Flamengo_2015-2026_347_matches.csv`

### 📁 Project Structure

```
transfermarkt-team-scraper/
├── README.md
├── requirements.txt
├── scraper.py              # Main script (configurable for any team)
├── scraper_single_season.py        # Script for 1 season (test)
├── scraper_multiple_seasons.py     # Script for multiple seasons (legacy)
└── .gitignore
```

### ⚙️ Configuration

#### Main File: `scraper.py`

This is the **main file** you should use. It’s fully configurable for any team!

Edit the first lines of the file:

```python
# Team ID and name (find on transfermarkt.com.br)
CLUB_ID = 2125
CLUB_NAME = "esporte-clube-vitoria"
CLUB_DISPLAY_NAME = "EC Vitória"

# Collection period
START_YEAR = 1990
END_YEAR = 2026
```

#### How to Find Your Team’s ID and Name

1. Visit https://www.transfermarkt.com.br
1. Search for your desired team
1. In the URL, you’ll see something like: `/team-url/spielplan/verein/2125`
- `2125` is the **CLUB_ID**
- `team-url` is the **CLUB_NAME**
- Use a readable name in **CLUB_DISPLAY_NAME**

#### Configuration Examples

**EC Vitória (1990-2026):**

```python
CLUB_ID = 2125
CLUB_NAME = "esporte-clube-vitoria"
CLUB_DISPLAY_NAME = "EC Vitória"
START_YEAR = 1990
END_YEAR = 2026
```

**Palmeiras (2020-2025):**

```python
CLUB_ID = 1023
CLUB_NAME = "se-palmeiras-sao-paulo"
CLUB_DISPLAY_NAME = "SE Palmeiras"
START_YEAR = 2020
END_YEAR = 2025
```

**Flamengo (2015-2026):**

```python
CLUB_ID = 1070
CLUB_NAME = "cr-flamengo"
CLUB_DISPLAY_NAME = "CR Flamengo"
START_YEAR = 2015
END_YEAR = 2026
```

### ⏱️ Estimated Execution Time

- **1 season:** ~30 seconds to 2 minutes (depends on number of matches)
- **Multiple seasons:** Several hours (depends on total matches)

#### Run in Background

If you want to run the script and let it execute in the background:

**Windows:**

```bash
start python scraper.py
```

**Linux/Mac:**

```bash
nohup python scraper.py &
```

### 🔧 Fine Tuning

#### Modify Delays

If you want to speed up (be careful with the server):

```python
time.sleep(0.3)  # Delay between statistics requests
time.sleep(1)    # Delay between seasons
```

It’s recommended **not to decrease too much** to respect Transfermarkt’s server.

### 🐛 Troubleshooting

#### Error: “ModuleNotFoundError: No module named ‘requests’”

```bash
pip install requests beautifulsoup4
```

#### Error: “dict contains fields not in fieldnames”

Make sure you’re using the corrected version of the script.

#### CSV with strange characters

The file already uses `utf-8-sig`, open it in Excel with UTF-8 encoding.

### ⚖️ Important Notes

- This scraper respects delays between requests to not overload the server
- Data is extracted from the public Transfermarkt website
- Use responsibly and according to the site’s terms of service
- Only works with teams available on Transfermarkt.com.br
- Some old matches may not have all statistics available

### 📝 License

This project is provided as is, for educational purposes.

### 🤝 Contributions

Suggestions and improvements are welcome!

### 📧 Contact

For questions or suggestions, open an issue in the repository.

-----

**Last updated:** April 2026