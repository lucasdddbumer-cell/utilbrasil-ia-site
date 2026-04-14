import csv
import datetime as dt
import json
import os
import re
from pathlib import Path

try:
    import requests
except Exception:  # pragma: no cover
    requests = None

ROOT = Path(__file__).resolve().parents[1]
TOPICS_CSV = ROOT / "content" / "topics.csv"
OUTPUT_JSON = ROOT / "data" / "daily-content.json"

AI_API_URL = os.getenv("AI_API_URL", "")
AI_API_KEY = os.getenv("AI_API_KEY", "")
AI_MODEL = os.getenv("AI_MODEL", "")


def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9áàâãéêíóôõúç\s-]", "", text)
    replace_map = str.maketrans("áàâãéêíóôõúç", "aaaaeeiooouc")
    text = text.translate(replace_map)
    text = re.sub(r"\s+", "-", text)
    return text.strip("-")


def fallback_post(category: str, theme: str, keyword: str) -> dict:
    today = dt.date.today().isoformat()
    title = f"Como usar {keyword} de forma prática"
    return {
        "slug": slugify(title),
        "titulo": title,
        "categoria": category,
        "data": today,
        "resumo": f"Resumo automatizado sobre {theme}, pensado para responder a uma busca específica e gerar tráfego útil.",
        "conteudo": [
            f"Esta página foi gerada a partir do tema '{theme}' com foco em utilidade direta.",
            f"A ideia é responder buscas ligadas a '{keyword}' com uma estrutura objetiva e legível.",
            "Você pode enriquecer esta saída com dados próprios, FAQs reais e links internos para aumentar a qualidade."
        ],
        "faq": [
            {
                "pergunta": f"O que é {keyword}?",
                "resposta": f"É um tema buscado por usuários que querem uma solução clara e rápida sobre {theme}."
            },
            {
                "pergunta": f"Como melhorar uma página sobre {keyword}?",
                "resposta": "Adicione exemplos reais, cálculos, comparação, perguntas frequentes e recomendações úteis."
            }
        ]
    }


def build_prompt(category: str, theme: str, keyword: str) -> str:
    return f"""
Você é um redator de SEO em português do Brasil.
Crie um objeto JSON com as chaves: slug, titulo, categoria, data, resumo, conteudo, faq.
Regras:
- categoria: {category}
- tema: {theme}
- palavra-chave: {keyword}
- titulo claro e útil, sem clickbait
- resumo com 1 frase
- conteudo com 3 parágrafos curtos
- faq com 2 perguntas e respostas
- data em formato YYYY-MM-DD
- resposta apenas JSON válido
""".strip()


def ai_post(category: str, theme: str, keyword: str) -> dict | None:
    if not (AI_API_URL and AI_API_KEY and AI_MODEL and requests):
        return None

    payload = {
        "model": AI_MODEL,
        "messages": [
            {"role": "system", "content": "Responda apenas com JSON válido."},
            {"role": "user", "content": build_prompt(category, theme, keyword)}
        ],
        "temperature": 0.6
    }
    headers = {
        "Authorization": f"Bearer {AI_API_KEY}",
        "Content-Type": "application/json"
    }

    try:
        response = requests.post(AI_API_URL, headers=headers, json=payload, timeout=60)
        response.raise_for_status()
        data = response.json()
        content = data["choices"][0]["message"]["content"]
        post = json.loads(content)
        return post
    except Exception:
        return None


def main() -> None:
    posts = []
    with TOPICS_CSV.open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            category = row["categoria"].strip()
            theme = row["tema"].strip()
            keyword = row["palavra_chave"].strip()
            post = ai_post(category, theme, keyword) or fallback_post(category, theme, keyword)
            post["categoria"] = category
            posts.append(post)

    OUTPUT_JSON.write_text(json.dumps(posts, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Arquivo atualizado em {OUTPUT_JSON}")


if __name__ == "__main__":
    main()
