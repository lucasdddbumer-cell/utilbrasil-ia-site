# UtilBrasil IA

MVP de site automatizado com foco em utilidade, páginas programáticas e monetização.

## O que já vem pronto
- homepage em HTML/CSS/JS
- 3 ferramentas funcionais
- carregamento de conteúdos diários via JSON
- gerador de páginas estáticas para SEO
- FAQ schema e WebSite schema
- sitemap.xml e robots.txt
- workflow diário via GitHub Actions

## Como publicar
1. Crie um repositório no GitHub.
2. Envie todos os arquivos deste projeto.
3. Ative GitHub Pages no repositório.
4. Ajuste `https://example.com` para seu domínio em:
   - `index.html`
   - `automation/build_site.py`
   - `robots.txt`
5. Rode localmente:
   - `python automation/generate_daily_content.py`
   - `python automation/build_site.py`

## Como automatizar com IA
O script `automation/generate_daily_content.py` aceita um endpoint compatível com chat completions por variáveis de ambiente:
- `AI_API_URL`
- `AI_API_KEY`
- `AI_MODEL`

Se essas variáveis não existirem, o projeto gera conteúdos de fallback. Assim o site continua funcionando.

## Como monetizar
### 1) Anúncios display
- coloque AdSense ou rede equivalente nas páginas mais acessadas
- use blocos acima da dobra, no meio do conteúdo e ao final

### 2) Afiliados
- ligue cada tipo de página a uma oferta coerente
- exemplos:
  - finanças -> corretora / conta digital / curso
  - negócios -> ERP / maquininha / plataforma de loja
  - compras -> cupons / comparadores / marketplace

### 3) Leads
- adicione formulário para captar orçamento, consultoria ou parceria

### 4) Produto digital
- ofereça planilhas, packs, checklists ou mini curso

## Expansão recomendada
- criar 30 a 100 páginas long-tail por categoria
- transformar cada ferramenta em um cluster de páginas
- conectar as páginas com links internos
- acompanhar Search Console semanalmente
