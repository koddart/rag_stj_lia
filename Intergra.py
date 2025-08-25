import json
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Carregar súmulas do JSON
with open("sumulas.json", "r", encoding="utf-8") as f:
    sumulas = json.load(f)

print(f"Carregadas {len(sumulas)} súmulas.")


# Criar embeddings
print("Gerando embeddings das súmulas...")
modelo = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
textos_sumulas = [s["texto"] for s in sumulas]
emb_sumulas = modelo.encode(textos_sumulas)

# Função de verificação
def verificar_ementa(ementa, limiar=0.7):
    
    # Retorna se existe súmula parecida e as 3 mais similares
    
    emb_ementa = modelo.encode([ementa])[0]
    simil = cosine_similarity([emb_ementa], emb_sumulas)[0]
    
    # Pegar os índices das 3 maiores similaridades
    idxs_top3 = simil.argsort()[::-1][:3]
    top3 = []
    for i in idxs_top3:
        top3.append({
            "numero": sumulas[i]["numero"],
            "texto": sumulas[i]["texto"][:120] + ("..." if len(sumulas[i]["texto"])>120 else ""),
            "similaridade": float(simil[i])
        })
    
    existe = top3[0]["similaridade"] >= limiar
    return existe, top3

# Loop principal
print("\n=== Sistema de Verificação de Súmulas ===")
print("Digite 'sair' para encerrar.\n")

while True:
    ementa = input("Ementa:\n")
    if ementa.lower() == "sair":
        break

    existe, resultados = verificar_ementa(ementa)

    if existe:
        print("\nSúmula correspondente encontrada!\n")
    else:
        print("\nNenhuma súmula atingiu o limiar. Top 3 similares:\n")

    for r in resultados:
        print(f"Súmula {r['numero']} (simil {r['similaridade']:.2f}): {r['texto']}")
        print("-"*60)
