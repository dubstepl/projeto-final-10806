#!/usr/bin/env python3
"""
scraper.py
Vai buscar a "Citação do Dia" ao website de testes quotes.toscrape.com
Imprime apenas a citação (para o Bash conseguir capturar o output facilmente).
"""

import sys
import requests
from bs4 import BeautifulSoup

URL = "http://quotes.toscrape.com/"


def get_quote_of_the_day():
    try:
        response = requests.get(URL, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Erro ao aceder ao website: {e}", file=sys.stderr)
        sys.exit(1)

    soup = BeautifulSoup(response.text, "html.parser")
    primeira_citacao = soup.find("div", class_="quote")

    if primeira_citacao is None:
        print("Não foi possível encontrar nenhuma citação na página.", file=sys.stderr)
        sys.exit(1)

    texto = primeira_citacao.find("span", class_="text").get_text(strip=True)
    autor = primeira_citacao.find("small", class_="author").get_text(strip=True)

    # Remove as aspas curvas que o site usa, para ficar mais limpo no log
    texto = texto.strip("“”")

    return f'"{texto}" — {autor}'


if __name__ == "__main__":
    print(get_quote_of_the_day())
