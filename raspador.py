import requests
from bs4 import BeautifulSoup
import csv
import time
import random
from requests.exceptions import RequestException

# ============================================
# CONFIGURAÇÕES - AJUSTE AQUI CONFORME NECESSÁRIO
# ============================================
ARQUIVO_CSV = 'DICIO.csv'

# Para testar com poucas palavras, mude para um número (ex: 100)
# Para processar TODAS as palavras (~260 mil!), deixe None
# ATENÇÃO: processar tudo pode demorar DIAS!
MAX_PALAVRAS = None  

# Tempo de espera entre requisições (em segundos)
# Isso evita sobrecarregar o site
DELAY_MIN = 0.5
DELAY_MAX = 1.5

def baixar_lista_palavras():
    """Baixa a lista de palavras em português da USP"""
    print("Baixando lista de palavras...")
    try:
        resposta = requests.get('https://www.ime.usp.br/~pf/dicios/br-utf8.txt', timeout=30)
        resposta.raise_for_status()
        palavras = resposta.text.splitlines()
        palavras = [p.strip() for p in palavras if p.strip()]
        print(f"✓ {len(palavras)} palavras carregadas")
        return palavras
    except RequestException as e:
        print(f"✗ Erro ao baixar lista de palavras: {e}")
        return []

def buscar_definicao(palavra):
    """Busca a definição de uma palavra no Dicio.com.br"""
    url = f'https://www.dicio.com.br/{palavra}/'
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
                     'AppleWebKit/537.36 (KHTML, like Gecko) '
                     'Chrome/109.0.0.0 Safari/537.36'
    }
    
    try:
        resposta = requests.get(url, headers=headers, timeout=30)
        resposta.raise_for_status()
        
        soup = BeautifulSoup(resposta.text, 'html.parser')
        
        # Tenta encontrar a definição em diferentes classes
        classes_para_buscar = [
            "significado textonovo",
            "conjugacao",
            "significado"
        ]
        
        for classe in classes_para_buscar:
            elementos = soup.find_all('p', class_=classe)
            if elementos:
                definicao_completa = []
                for elemento in elementos:
                    spans = elemento.find_all('span')
                    for span in spans:
                        texto = span.get_text(strip=True)
                        if texto:
                            definicao_completa.append(texto)
                
                if definicao_completa:
                    return ' '.join(definicao_completa)
        
        return 'Significado não encontrado.'
        
    except RequestException as e:
        return f'Erro ao buscar: {str(e)}'

def inicializar_csv(nome_arquivo):
    """Cria o arquivo CSV com cabeçalho"""
    with open(nome_arquivo, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Palavra', 'Definicao'])

def adicionar_ao_csv(nome_arquivo, palavra, definicao):
    """Adiciona uma linha ao CSV"""
    with open(nome_arquivo, 'a', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([palavra, definicao])

def main():
    print("=" * 60)
    print("RASPADOR DE DICIONÁRIO - DICIO.COM.BR")
    print("=" * 60)
    
    # Baixa a lista de palavras
    palavras = baixar_lista_palavras()
    
    if not palavras:
        print("Não foi possível obter a lista de palavras. Encerrando.")
        return
    
    # Limita o número de palavras se configurado
    if MAX_PALAVRAS:
        palavras = palavras[:MAX_PALAVRAS]
        print(f"Processando apenas as primeiras {MAX_PALAVRAS} palavras")
    
    # Inicializa o CSV
    inicializar_csv(ARQUIVO_CSV)
    print(f"\nArquivo '{ARQUIVO_CSV}' criado")
    
    # Processa cada palavra
    total = len(palavras)
    sucessos = 0
    erros = 0
    
    print(f"\nIniciando raspagem de {total} palavras...")
    print("-" * 60)
    
    for i, palavra in enumerate(palavras, 1):
        # Busca a definição
        definicao = buscar_definicao(palavra)
        
        # Salva no CSV
        adicionar_ao_csv(ARQUIVO_CSV, palavra, definicao)
        
        # Conta sucessos e erros
        if definicao.startswith('Erro'):
            erros += 1
            status = "✗"
        elif definicao == 'Significado não encontrado.':
            status = "○"
        else:
            sucessos += 1
            status = "✓"
        
        # Mostra progresso
        if i % 10 == 0 or i == total:
            print(f"[{i}/{total}] {status} {palavra[:30]:<30} | Sucessos: {sucessos} | Erros: {erros}")
        
        # Aguarda antes da próxima requisição (exceto na última)
        if i < total:
            time.sleep(random.uniform(DELAY_MIN, DELAY_MAX))
    
    print("-" * 60)
    print(f"\n✓ CONCLUÍDO!")
    print(f"  Total processado: {total}")
    print(f"  Definições encontradas: {sucessos}")
    print(f"  Não encontradas: {total - sucessos - erros}")
    print(f"  Erros: {erros}")
    print(f"\n  Arquivo salvo: {ARQUIVO_CSV}")
    print("=" * 60)

if __name__ == "__main__":
    main()
