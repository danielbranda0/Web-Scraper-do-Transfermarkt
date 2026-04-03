import requests
from bs4 import BeautifulSoup
import csv
import time
import re
from urllib.parse import urljoin

# URL base do Transfermarkt
BASE_URL = "https://www.transfermarkt.com.br"
CLUB_ID = 2125
CLUB_NAME = "ec-vitoria"

# Temporadas: ID da temporada = Ano - 1 (ex: 1990 = 1989)
# De 1990 até 2026
START_YEAR = 1990
END_YEAR = 2026

# Lista para armazenar todos os jogos
all_matches = []

# Headers para simular um navegador
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

def get_season_id(year):
    """Converte o ano para o ID da temporada (ano - 1)"""
    return year - 1

def extract_matches_from_page(html_content, season_year):
    """Extrai todos os jogos da página HTML"""
    soup = BeautifulSoup(html_content, 'html.parser')
    matches = []
    
    # Encontra todas as seções de competições
    competition_sections = soup.find_all('h2', class_='content-box-headline')
    
    for section in competition_sections:
        # Encontra o nome da competição
        competition_link = section.find('a')
        if not competition_link:
            continue
        
        competition_name = competition_link.get_text(strip=True)
        
        # Encontra a próxima tabela após este h2
        table = section.find_next('table')
        if not table:
            continue
        
        tbody = table.find('tbody')
        if not tbody:
            continue
        
        # Extrai cada linha da tabela
        rows = tbody.find_all('tr')
        
        for row in rows:
            cells = row.find_all('td')
            if len(cells) < 11:
                continue
            
            try:
                # Rodada
                rodada = cells[0].get_text(strip=True)
                
                # Data - remove o dia da semana
                data_raw = cells[1].get_text(strip=True)
                data_parts = data_raw.split(' ', 1)
                data = data_parts[1] if len(data_parts) > 1 else data_raw
                
                # Horário
                horario = cells[2].get_text(strip=True)
                
                # Time 1 (célula 4)
                time1 = ""
                time1_link = cells[4].find('a')
                if time1_link:
                    time1 = time1_link.get_text(strip=True)
                else:
                    time1 = cells[4].get_text(strip=True)
                
                # Time 2 (célula 6)
                time2 = ""
                time2_link = cells[6].find('a')
                if time2_link:
                    time2 = time2_link.get_text(strip=True)
                else:
                    time2 = cells[6].get_text(strip=True)
                
                # Identifica mandante/visitante
                if cells[6].find('a', class_='hauptlink'):
                    mandante = time1
                    visitante = time2
                elif cells[4].find('a', class_='hauptlink'):
                    mandante = time2
                    visitante = time1
                else:
                    mandante = time1
                    visitante = time2
                
                # Sistema de jogo
                sistema_jogo = cells[7].get_text(strip=True)
                
                # Treinador
                treinador_elem = cells[8].find('a')
                treinador = treinador_elem.get_text(strip=True) if treinador_elem else cells[8].get_text(strip=True)
                
                # Público
                publico = cells[9].get_text(strip=True)
                
                # Resultado e Link
                resultado_elem = cells[10].find('a')
                resultado = resultado_elem.get_text(strip=True) if resultado_elem else cells[10].get_text(strip=True)
                
                # Link do jogo e Match ID
                link_jogo = ""
                match_id = ""
                if resultado_elem:
                    href = resultado_elem.get('href')
                    if href:
                        match_id_search = re.search(r'spielbericht/(\d+)', href)
                        if match_id_search:
                            match_id = match_id_search.group(1)
                        
                        if href.startswith('/'):
                            link_jogo = "https://www.transfermarkt.com.br" + href
                        else:
                            link_jogo = href
                
                match = {
                    'Campeonato': competition_name,
                    'Rodada': rodada,
                    'Data': data,
                    'Horário': horario,
                    'Mandante': mandante,
                    'Visitante': visitante,
                    'Sistema de Jogo': sistema_jogo,
                    'Treinador': treinador,
                    'Público': publico,
                    'Resultado': resultado,
                    'Link do Jogo': link_jogo,
                    'Match ID': match_id
                }
                
                matches.append(match)
            
            except Exception as e:
                continue
    
    return matches

def extract_match_stats(match_id, mandante_nome=None):
    """Extrai estatísticas detalhadas da página de estatísticas do jogo"""
    stats_url = f"{BASE_URL}/spielbericht/statistik/spielbericht/{match_id}"
    
    try:
        response = requests.get(stats_url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        stats = {}
        
        # ===== POSSE DE BOLA =====
        try:
            ballbesitz = soup.find('div', class_='sb-st-ballbesitz')
            if ballbesitz:
                percentages = re.findall(r'(\d+)\s*%', ballbesitz.get_text())
                if len(percentages) >= 2:
                    stats['Posse de bola mandante %'] = percentages[0]
                    stats['Posse de bola visitante %'] = percentages[1]
                else:
                    stats['Posse de bola mandante %'] = ''
                    stats['Posse de bola visitante %'] = ''
            else:
                stats['Posse de bola mandante %'] = ''
                stats['Posse de bola visitante %'] = ''
        except:
            stats['Posse de bola mandante %'] = ''
            stats['Posse de bola visitante %'] = ''
        
        # ===== ESTATÍSTICAS NUMÉRICAS =====
        try:
            stat_sections = soup.find_all('div', class_='sb-statistik')
            
            stat_columns = [
                ('Tentativas de gol mandante', 'Tentativas de gol visitante'),
                ('Chutes para fora mandante', 'Chutes para fora visitante'),
                ('Defesa/Bloqueios mandante', 'Defesa/Bloqueios visitante'),
                ('Escanteios mandante', 'Escanteios visitante'),
                ('Cobranças de falta mandante', 'Cobranças de falta visitante'),
                ('Faltas mandante', 'Faltas visitante'),
                ('Impedimentos mandante', 'Impedimentos visitante')
            ]
            
            for i, (home_col, away_col) in enumerate(stat_columns):
                home_value = ''
                away_value = ''
                
                if i < len(stat_sections):
                    numbers = stat_sections[i].find_all('div', class_='sb-statistik-zahl')
                    if len(numbers) >= 2:
                        home_value = numbers[0].get_text(strip=True)
                        away_value = numbers[1].get_text(strip=True)
                
                stats[home_col] = home_value
                stats[away_col] = away_value
        
        except Exception as e:
            for col_pair in [
                ('Tentativas de gol mandante', 'Tentativas de gol visitante'),
                ('Chutes para fora mandante', 'Chutes para fora visitante'),
                ('Defesa/Bloqueios mandante', 'Defesa/Bloqueios visitante'),
                ('Escanteios mandante', 'Escanteios visitante'),
                ('Cobranças de falta mandante', 'Cobranças de falta visitante'),
                ('Faltas mandante', 'Faltas visitante'),
                ('Impedimentos mandante', 'Impedimentos visitante')
            ]:
                stats[col_pair[0]] = ''
                stats[col_pair[1]] = ''
        
        # ===== INFORMAÇÕES DA PARTIDA =====
        try:
            # Estádio
            stadium_link = soup.find('a', href=lambda x: x and '/stadion/stadion/' in x if x else False)
            stats['Estádio'] = stadium_link.get_text(strip=True) if stadium_link else ''
            
            # Capacidade disponível
            stats['Capacidade disponível'] = ''
            
            tables = soup.find_all('table', class_='profilheader')
            for table in tables:
                rows = table.find_all('tr')
                for row in rows:
                    th = row.find('th')
                    td = row.find('td')
                    if th and td:
                        label = th.get_text(strip=True)
                        value = td.get_text(strip=True)
                        
                        if 'Capacidade disponível' in label or 'Capacidade' in label:
                            stats['Capacidade disponível'] = value
        
        except:
            stats['Estádio'] = ''
            stats['Capacidade disponível'] = ''
        
        # ===== ÁRBITRO E ASSISTENTES =====
        try:
            referee_links = soup.find_all('a', href=lambda x: x and '/profil/schiedsrichter/' in x if x else False)
            
            stats['Árbitro'] = ''
            stats['Assistente 1'] = ''
            stats['Assistente 2'] = ''
            stats['Vídeo-árbitro 1'] = ''
            stats['Vídeo-árbitro 2'] = ''
            
            if len(referee_links) > 0:
                stats['Árbitro'] = referee_links[0].get_text(strip=True)
            
            if len(referee_links) > 1:
                stats['Assistente 1'] = referee_links[1].get_text(strip=True)
            
            if len(referee_links) > 2:
                stats['Assistente 2'] = referee_links[2].get_text(strip=True)
            
            if len(referee_links) > 3:
                stats['Vídeo-árbitro 1'] = referee_links[3].get_text(strip=True)
            
            if len(referee_links) > 4:
                stats['Vídeo-árbitro 2'] = referee_links[4].get_text(strip=True)
        
        except:
            stats['Árbitro'] = ''
            stats['Assistente 1'] = ''
            stats['Assistente 2'] = ''
            stats['Vídeo-árbitro 1'] = ''
            stats['Vídeo-árbitro 2'] = ''
        
        return stats
    
    except requests.exceptions.RequestException as e:
        print(f"      Erro ao extrair: {e}")
        return {
            'Posse de bola mandante %': '',
            'Posse de bola visitante %': '',
            'Tentativas de gol mandante': '',
            'Tentativas de gol visitante': '',
            'Chutes para fora mandante': '',
            'Chutes para fora visitante': '',
            'Defesa/Bloqueios mandante': '',
            'Defesa/Bloqueios visitante': '',
            'Escanteios mandante': '',
            'Escanteios visitante': '',
            'Cobranças de falta mandante': '',
            'Cobranças de falta visitante': '',
            'Faltas mandante': '',
            'Faltas visitante': '',
            'Impedimentos mandante': '',
            'Impedimentos visitante': '',
            'Estádio': '',
            'Árbitro': '',
            'Assistente 1': '',
            'Assistente 2': '',
            'Vídeo-árbitro 1': '',
            'Vídeo-árbitro 2': '',
            'Capacidade disponível': ''
        }

def scrape_season(season_year):
    """Faz scraping de uma temporada específica"""
    season_id = get_season_id(season_year)
    url = f"{BASE_URL}/{CLUB_NAME}/spielplan/verein/{CLUB_ID}/saison_id/{season_id}/plus/1"
    
    print(f"[{season_year}] Scraping... ", end='', flush=True)
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        matches = extract_matches_from_page(response.text, season_year)
        print(f"✓ {len(matches)} jogos")
        return matches
    
    except requests.exceptions.RequestException as e:
        print(f"✗ Erro: {e}")
        return []

def main():
    """Função principal"""
    print("=" * 100)
    print("TRANSFERMARKT TEAM SCRAPER - MÚLTIPLAS TEMPORADAS")
    print("=" * 100)
    print()
    
    total_matches = 0
    total_with_stats = 0
    
    # Itera por todas as temporadas
    for year in range(START_YEAR, END_YEAR + 1):
        matches = scrape_season(year)
        
        # Para cada jogo, extrai as estatísticas
        for i, match in enumerate(matches, 1):
            if match.get('Match ID'):
                stats = extract_match_stats(match['Match ID'], match['Mandante'])
                match.update(stats)
                total_with_stats += 1
                time.sleep(0.3)  # Delay entre requisições
        
        all_matches.extend(matches)
        total_matches += len(matches)
        
        # Aguarda um pouco entre temporadas
        time.sleep(1)
    
    print()
    print("=" * 100)
    print(f"Total de jogos extraídos: {total_matches}")
    print(f"Total com estatísticas: {total_with_stats}")
    print("=" * 100)
    print()
    
    # Remove jogos sem Match ID
    all_matches_clean = [match for match in all_matches if match.get('Match ID')]
    
    # Salva em CSV
    output_file = "team_matches_complete.csv"
    
    if all_matches_clean:
        fieldnames = [
            'Campeonato',
            'Rodada',
            'Data',
            'Horário',
            'Mandante',
            'Visitante',
            'Sistema de Jogo',
            'Treinador',
            'Público',
            'Resultado',
            'Posse de bola mandante %',
            'Posse de bola visitante %',
            'Tentativas de gol mandante',
            'Tentativas de gol visitante',
            'Chutes para fora mandante',
            'Chutes para fora visitante',
            'Defesa/Bloqueios mandante',
            'Defesa/Bloqueios visitante',
            'Escanteios mandante',
            'Escanteios visitante',
            'Cobranças de falta mandante',
            'Cobranças de falta visitante',
            'Faltas mandante',
            'Faltas visitante',
            'Impedimentos mandante',
            'Impedimentos visitante',
            'Estádio',
            'Árbitro',
            'Assistente 1',
            'Assistente 2',
            'Vídeo-árbitro 1',
            'Vídeo-árbitro 2',
            'Capacidade disponível',
            'Match ID',
            'Link do Jogo'
        ]
        
        with open(output_file, 'w', newline='', encoding='utf-8-sig') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(all_matches_clean)
        
        print(f"✓ Arquivo salvo: {output_file}")
        print(f"✓ Total de linhas: {len(all_matches_clean)}")
        print(f"✓ Total de colunas: {len(fieldnames)}")
    else:
        print("✗ Nenhum dado foi extraído")

if __name__ == "__main__":
    main()
