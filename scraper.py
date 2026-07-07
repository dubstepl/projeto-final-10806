#!/usr/bin/env python3
"""
scraper.py
Vai buscar a "Citação do Dia" ao website de testes quotes.toscrape.com
Usa apenas a biblioteca padrão do Python (não precisa de pip install).
Imprime apenas a citação (para o Bash conseguir capturar o output facilmente).
"""

import sys
import re
import urllib.request

URL = "http://quotes.toscrape.com/"


def get_quote_of_the_day():
    try:
        with urllib.request.urlopen(URL, timeout=10) as resposta:
            html = resposta.read().decode("utf-8")
    except Exception as e:
        print(f"Erro ao aceder ao website: {e}", file=sys.stderr)
        sys.exit(1)

    match_texto = re.search(r'<span class="text"[^>]*>(.*?)</span>', html, re.DOTALL)
    match_autor = re.search(r'<small class="author"[^>]*>(.*?)</small>', html, re.DOTALL)

    if not match_texto or not match_autor:
        print("Não foi possível encontrar nenhuma citação na página.", file=sys.stderr)
        sys.exit(1)

    texto = match_texto.group(1).strip().strip("“”")
    autor = match_autor.group(1).strip()

    return f'"{texto}" - {autor}'


if __name__ == "__main__":
    print(get_quote_of_the_day())