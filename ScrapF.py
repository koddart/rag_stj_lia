import requests
from bs4 import BeautifulSoup
import time
import random
import json

def coletar_sumulas():
    base_url = "https://scon.stj.jus.br/SCON/sumstj/toc.jsp?numDocsPagina=10&tipo=sumula&b=SUMU&i={}&l=10&ordenacao=-%40NUM&operador=E"
    sumulas = []

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36"
    }

    for start in range(1, 1000, 10):  # Paginação
        url = base_url.format(start)
        tentativa = 0
        while tentativa < 5:
            try:
                resp = requests.get(url, headers=headers, timeout=10)
                resp.encoding = "utf-8"
                if "Nenhum resultado" in resp.text:
                    return sumulas

                soup = BeautifulSoup(resp.text, "html.parser")
                numeros = [num.get_text(strip=True) for num in soup.select(".numeroSumula")]
                textos = [txt.get_text(" ", strip=True) for txt in soup.select(".blocoVerbete a")]

                for n, t in zip(numeros, textos):
                    sumulas.append({"numero": n, "texto": t})

                # Pausa curta para não sobrecarregar o site
                time.sleep(random.uniform(0.5, 1.5))
                break

            except requests.exceptions.RequestException as e:
                print(f"Erro na requisição: {e}. Tentando novamente...")
                tentativa += 1
                time.sleep(2)

    return sumulas

# Execução
print("Coletando súmulas do STJ...")
sumulas = coletar_sumulas()
print(f"Total de súmulas coletadas: {len(sumulas)}")

# Salvar em JSON
with open("sumulas.json", "w", encoding="utf-8") as f:
    json.dump(sumulas, f, ensure_ascii=False, indent=2)

print("Súmulas salvas em 'sumulas.json'.")
