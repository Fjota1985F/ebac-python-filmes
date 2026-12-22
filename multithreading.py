"""Coleta as páginas do catálogo didático com escrita ordenada do CSV."""
import csv
import time
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

CATALOGO = 'https://havokkmorands.github.io/movie-catalog/'


def pagina(url):
    resposta = requests.get(url, timeout=25)
    resposta.raise_for_status()
    return BeautifulSoup(resposta.content, 'html.parser', from_encoding='utf-8')


def detalhes(url):
    ficha = pagina(url).select_one('[data-testid="movie-detail"]')
    linha = []
    for chave in ['title', 'release', 'rating', 'synopsis']:
        campo = ficha.select_one(f'[data-testid="movie-{chave}"]')
        texto = campo.get_text(' ', strip=True)
        if chave != 'title':
            texto = texto.partition(':')[-1].strip()
        if not texto:
            raise ValueError(f'Campo ausente em {url}: {chave}')
        linha.append(texto)
    return linha


def coletar(threads):
    inicio = time.perf_counter()
    links = pagina(CATALOGO).select('a[data-testid="movie-link"][href]')
    urls = list(dict.fromkeys(urljoin(CATALOGO, item['href']) for item in links))
    if not urls or not all(url.startswith(CATALOGO) for url in urls):
        raise ValueError('Catálogo vazio ou link externo')
    with ThreadPoolExecutor(max_workers=threads) as pool:
        filmes = list(pool.map(detalhes, urls))
    with open('movies.csv', 'w', newline='', encoding='utf-8') as arquivo:
        csv.writer(arquivo).writerows(filmes)
    print(f'{threads} threads, {len(filmes)} filmes, {time.perf_counter()-inicio:.2f} s')


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--threads', type=int, choices=range(1, 21), default=5)
    coletar(parser.parse_args().threads)
