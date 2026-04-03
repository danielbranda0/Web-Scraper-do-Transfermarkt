# Transfermarkt Team Scraper

Scraper Python para extrair dados de jogos de qualquer time do Transfermarkt, incluindo estatísticas detalhadas de múltiplas temporadas.

## 📊 Visão Geral

Este projeto automatiza a coleta de informações sobre todos os jogos de um time específico disponíveis no Transfermarkt, gerando um arquivo CSV consolidado com:

- Informações básicas do jogo (data, horário, campeonato, etc)
- Dados dos times (mandante, visitante, treinador)
- Estatísticas detalhadas (posse de bola, chutes, defesa, etc)
- Informações da partida (estádio, árbitros, público)

## 🎯 Características

✅ **34 colunas** com dados completos
✅ **Abrangência temporal:** 1990 até 2026
✅ **Extração automática** de estatísticas de cada jogo
✅ **Tratamento de erros** e validação de dados
✅ **Encoding UTF-8** para compatibilidade com Excel
✅ **Delay entre requisições** para respeitar o servidor

## 📋 Colunas do CSV

### Informações Básicas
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

### Estatísticas do Jogo
- Posse de bola mandante / visitante
- Tentativas de gol mandante / visitante
- Chutes para fora mandante / visitante
- Defesa/Bloqueios mandante / visitante
- Escanteios mandante / visitante
- Cobranças de falta mandante / visitante
- Faltas mandante / visitante
- Impedimentos mandante / visitante

### Informações da Partida
- Estádio
- Árbitro
- Assistente 1 e 2
- Vídeo-árbitro 1 e 2
- Capacidade disponível
- Match ID

## 🚀 Como Usar

### Pré-requisitos

```bash
Python 3.7+
requests
beautifulsoup4
```

### Instalação

1. Clone o repositório:
```bash
git clone https://github.com/seu-usuario/vitoria-scraper.git
cd vitoria-scraper
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

### Executar o Scraper

#### Opção 1: Ano único (para teste)
```bash
python scraper_single_season.py
```

Resultado: `team_matches_single_season.csv`

#### Opção 2: Múltiplas temporadas (base completa)
```bash
python scraper_multiple_seasons.py
```

Resultado: `team_matches_complete.csv`

## 📁 Estrutura do Projeto

```
transfermarkt-team-scraper/
├── README.md
├── requirements.txt
├── scraper_single_season.py        # Script para 1 temporada (teste)
├── scraper_multiple_seasons.py     # Script para múltiplas temporadas
└── .gitignore
```

## ⚙️ Configuração

### Definir Time e ID

Edite o arquivo `scraper_multiple_seasons.py`:

```python
CLUB_ID = 2125              # ID do time no Transfermarkt
CLUB_NAME = "seu-time-url"  # Nome do time na URL
```

Para encontrar o ID e nome do seu time:
1. Acesse transfermarkt.com.br
2. Procure pelo time
3. Na URL, você verá algo como `/seu-time-url/spielplan/verein/2125`
   - `2125` é o CLUB_ID
   - `seu-time-url` é o CLUB_NAME

### Modificar Intervalo de Anos

```python
START_YEAR = 1990  # Ano inicial
END_YEAR = 2026    # Ano final
```

### Ajustar Delays

Para reduzir tempo de execução (cuidado com o servidor):

```python
time.sleep(0.3)  # Delay entre requisições de estatísticas (linha ~308)
time.sleep(1)    # Delay entre temporadas (linha ~318)
```

## 📊 Exemplo de Saída

| Campeonato | Rodada | Data | Mandante | Visitante | Resultado | Posse % Mandante | Tentativas Mandante | ... |
|------------|--------|------|----------|-----------|-----------|------------------|---------------------|-----|
| Série A | 1 | 26/01/1990 | Vitória | Time X | 1:0 | 45 | 12 | ... |

## ⏱️ Tempo de Execução Estimado

- **1 temporada (teste):** ~30 segundos a 2 minutos (depende do número de jogos)
- **Múltiplas temporadas:** Várias horas (depende do número total de jogos e intervalo de anos)

Recomenda-se rodar o script em background:

**Windows:**
```bash
start python scraper_multiple_seasons.py
```

**Linux/Mac:**
```bash
nohup python scraper_multiple_seasons.py &
```

## 🐛 Troubleshooting

### Erro: "ModuleNotFoundError: No module named 'requests'"
```bash
pip install requests beautifulsoup4
```

### Erro: "dict contains fields not in fieldnames"
Certifique-se que está usando a versão corrigida do script.

### CSV com caracteres estranhos
O arquivo já usa `utf-8-sig`, abra no Excel com encoding UTF-8.

## ⚖️ Notas Importantes

- Este scraper respeita delays entre requisições para não sobrecarregar o servidor
- Os dados são extraídos do site público Transfermarkt
- Use responsavelmente e de acordo com os termos de serviço do site
- Funciona apenas com times disponíveis no Transfermarkt.com.br
- Alguns jogos antigos podem não ter todas as estatísticas disponíveis

## 📝 Licença

Este projeto é fornecido como está, para fins educacionais.

## 🤝 Contribuições

Sugestões e melhorias são bem-vindas!

## 📧 Contato

Para dúvidas ou sugestões, abra uma issue no repositório.

---

**Última atualização:** Abril de 2026
