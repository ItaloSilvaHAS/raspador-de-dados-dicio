import requests
from bs4 import BeautifulSoup
import csv
import time
import random

# Pegar as informações de dicionario do site "Dicio" e montar um dicionario em CSV:

# Faz uma requisição GET para o site
PAGINA = requests.get('https://www.ime.usp.br/~pf/dicios/br-utf8.txt')

# Obtem o conteúdo da página como texto
conteudo = PAGINA.text

# Divide o conteúdo em linhas
linhas = conteudo.splitlines()

# Função para inicializar o arquivo CSV
def inicializar_csv(nome_arquivo):
    with open(nome_arquivo, 'w', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Palavra', 'Definicao'])

# Função para adicionar dados ao arquivo CSV
def adicionar_ao_csv(nome_arquivo, linha):
    with open(nome_arquivo, 'a', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(linha)

# Inicializa o arquivo CSV
inicializar_csv('DICIO.csv')

# Processa cada palavra e escreve no CSV
for linha in linhas:
    # Aqui você pode colocar a lógica para encontrar a definição de cada palavra
    Palavra = linha.strip()

    URL = f'https://www.dicio.com.br/{Palavra}/'
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
                         'AppleWebKit/537.36 (KHTML, like Gecko) '
                         'Chrome/109.0.0.0 Safari/537.36'}
    DICIONARIO = requests.get(URL, headers=headers, timeout=60)
    TRATAR_PAGINA = BeautifulSoup(DICIONARIO.text, 'html.parser')
    PROCURANDO = TRATAR_PAGINA.find_all('p', class_="significado textonovo")

    if PROCURANDO:
        for p in PROCURANDO:
            spans = p.find_all('span')
            definicao = ""
            for span in spans:
                significado = span.get_text(strip=True)
                definicao += significado + " "

            Definicao = definicao.strip()

    else:
        PROCURANDO = PROCURANDO = TRATAR_PAGINA.find_all('p', class_="conjugacao")
        if PROCURANDO:
            for p in PROCURANDO:
                spans = p.find_all('span')
                definicao = ""
                for span in spans:
                    significado = span.get_text(strip=True)
                    definicao += significado + " "

                Definicao = definicao.strip()

        else:
            PROCURANDO = TRATAR_PAGINA.find_all('p', class_="significado")
            if PROCURANDO:
                for p in PROCURANDO:
                    spans = p.find_all('span')
                    definicao = ""
                    for span in spans:
                        significado = span.get_text(strip=True)
                        definicao += significado + " "

                    Definicao = definicao.strip()

            else:
                Definicao = 'Significado não encontrado.'


    # Adiciona a palavra e a definição no CSV
    adicionar_ao_csv('DICIO.csv', [Palavra, Definicao])

print("Palavras e definições foram salvas no arquivo DICIO.csv.")
