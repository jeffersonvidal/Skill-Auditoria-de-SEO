# Fontes e exemplos de correção

Consulte as versões atuais das fontes quando necessário.

- Google, funcionamento da busca https://developers.google.com/search/docs/fundamentals/how-search-works
- Google, guia inicial https://developers.google.com/search/docs/fundamentals/seo-starter-guide
- Google, conteúdo útil https://developers.google.com/search/docs/fundamentals/creating-helpful-content
- Google, spam https://developers.google.com/search/docs/essentials/spam-policies
- Google, robots https://developers.google.com/search/docs/crawling-indexing/robots/intro
- Google, canonical https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls
- Google, JavaScript https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics
- Google, desempenho https://developers.google.com/search/docs/appearance/core-web-vitals
- Google, dados estruturados https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data
- Google, IA https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- Google, busca local https://support.google.com/business/answer/7091
- Bing https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a
- OpenAI https://developers.openai.com/api/docs/bots
- Perplexity https://docs.perplexity.ai/docs/resources/perplexity-crawlers

## Exemplos ilustrativos

### Página pública indexável
Remova noindex acidental apenas de páginas que devem aparecer na busca. Verifique também cabeçalhos HTTP e regras de produção.

~~~html
<head>
  <title>Consultoria ambiental em Recife | Empresa Exemplo</title>
  <meta name="description" content="Conheça os serviços de consultoria ambiental em Recife e solicite uma proposta.">
  <link rel="canonical" href="https://example.com/consultoria-ambiental">
</head>
~~~

### Navegação rastreável
~~~html
<a href="/consultoria-ambiental">Consultoria ambiental</a>
~~~

### Dados estruturados
Use apenas informações presentes na página e substitua os dados ilustrativos pelos reais.

~~~html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Empresa Exemplo",
  "url": "https://example.com/"
}
</script>
~~~

### Sitemap
Inclua apenas URLs públicas preferidas. Valide o XML e a resposta HTTP.

~~~xml
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://example.com/consultoria-ambiental</loc></url>
</urlset>
~~~

### Robots
Ajuste às necessidades reais. robots.txt não protege dados privados. Uma página bloqueada pode continuar aparecendo como URL na busca. Para noindex funcionar, o robô precisa conseguir ler a diretiva.

~~~text
User-agent: *
Disallow: /area-interna/
Sitemap: https://example.com/sitemap.xml
~~~

Para conteúdo privado, implemente autenticação. Verifique grupos específicos de robôs antes de alterar permissões. Busca e treinamento podem ter controles independentes.

