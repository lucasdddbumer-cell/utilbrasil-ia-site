import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "daily-content.json"
POSTS_DIR = ROOT / "posts"
SITEMAP_FILE = ROOT / "sitemap.xml"
BASE_URL = "https://example.com"

POST_TEMPLATE = """<!DOCTYPE html>
<html lang=\"pt-BR\">
<head>
  <meta charset=\"UTF-8\" />
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\" />
  <title>{title}</title>
  <meta name=\"description\" content=\"{description}\" />
  <link rel=\"canonical\" href=\"{canonical}\" />
  <link rel=\"stylesheet\" href=\"../assets/style.css\" />
  <script type=\"application/ld+json\">{schema}</script>
</head>
<body>
  <header class=\"header\">
    <div class=\"container nav\">
      <div class=\"brand\">UtilBrasil IA</div>
      <nav><a href=\"../index.html\">Início</a></nav>
    </div>
  </header>
  <main class=\"section\">
    <div class=\"container\">
      <article class=\"card\" style=\"max-width:860px;margin:auto;\">
        <div class=\"post-meta\"><span class=\"tag\">{category}</span><span>{date}</span></div>
        <h1 style=\"font-size:2.4rem;\">{title}</h1>
        <p class=\"lead\">{description}</p>
        {content_blocks}
        <div class=\"affiliate-box\">Monetização sugerida nesta página: anúncio display + link de afiliado contextual + captura de lead.</div>
        <section style=\"margin-top:28px;\">
          <h2>Perguntas frequentes</h2>
          {faq_blocks}
        </section>
      </article>
    </div>
  </main>
</body>
</html>"""


def build_schema(post: dict, canonical: str) -> str:
    faq_entities = []
    for item in post.get("faq", []):
        faq_entities.append({
            "@type": "Question",
            "name": item["pergunta"],
            "acceptedAnswer": {
                "@type": "Answer",
                "text": item["resposta"]
            }
        })
    schema = [
        {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": post["titulo"],
            "datePublished": post["data"],
            "mainEntityOfPage": canonical,
            "description": post["resumo"]
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": faq_entities
        }
    ]
    return html.escape(json.dumps(schema, ensure_ascii=False))


def main() -> None:
    posts = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    POSTS_DIR.mkdir(exist_ok=True)
    sitemap_urls = [f"  <url><loc>{BASE_URL}/</loc></url>"]

    for post in posts:
        slug = post["slug"]
        canonical = f"{BASE_URL}/posts/{slug}.html"
        content_blocks = "\n".join(
            f"<p style='line-height:1.8;color:#a9b5d6'>{html.escape(p)}</p>" for p in post.get("conteudo", [])
        )
        faq_blocks = "\n".join(
            f"<div class='card' style='margin-top:12px;padding:18px;'><strong>{html.escape(item['pergunta'])}</strong><p style='color:#a9b5d6'>{html.escape(item['resposta'])}</p></div>"
            for item in post.get("faq", [])
        )
        page = POST_TEMPLATE.format(
            title=html.escape(post["titulo"]),
            description=html.escape(post["resumo"]),
            canonical=canonical,
            category=html.escape(post["categoria"]),
            date=html.escape(post["data"]),
            content_blocks=content_blocks,
            faq_blocks=faq_blocks,
            schema=build_schema(post, canonical),
        )
        (POSTS_DIR / f"{slug}.html").write_text(page, encoding="utf-8")
        sitemap_urls.append(f"  <url><loc>{canonical}</loc></url>")

    sitemap = "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<urlset xmlns=\"http://www.sitemaps.org/schemas/sitemap/0.9\">\n" + "\n".join(sitemap_urls) + "\n</urlset>\n"
    SITEMAP_FILE.write_text(sitemap, encoding="utf-8")
    print(f"Geradas {len(posts)} páginas em {POSTS_DIR}")


if __name__ == "__main__":
    main()
