# Correções por cenário

Adapte os exemplos ao framework e aos dados reais. São exemplos ilustrativos, sem garantia de classificação.

## JavaScript e páginas públicas

Se o HTML inicial não contém a informação principal, compare com o DOM renderizado e a inspeção de URL. Considere renderização no servidor ou geração estática para páginas públicas. Preserve conteúdo e links na hidratação.

~~~html
<main>
  <h1>Reparação de bicicletas em Recife</h1>
  <p>Consulte os serviços disponíveis e os horários da oficina.</p>
  <a href="/servicos/revisao">Conheça o serviço de revisão</a>
</main>
~~~

## URLs e migração

Para uma mudança permanente, redirecione a URL antiga diretamente à equivalente nova com HTTP 301 ou 308. Atualize links internos e sitemap. Não redirecione páginas sem equivalente indiscriminadamente para a inicial. Use 404 ou 410 quando apropriado.

## Desempenho

Se o elemento LCP for uma imagem principal, dimensione-a para a tela, comprima e evite carregamento tardio nessa imagem. Verifique medições reais antes e depois.

~~~html
<img src="/imagens/oficina-800.webp"
     srcset="/imagens/oficina-800.webp 800w, /imagens/oficina-1600.webp 1600w"
     sizes="(max-width: 800px) 100vw, 800px"
     width="800" height="450" fetchpriority="high"
     alt="Bancada da oficina">
~~~

Use prioridade alta apenas quando justificada. Para imagens abaixo da dobra, considere loading="lazy".

## Produto

Mantenha preço, moeda e disponibilidade consistentes com a oferta visível e o feed. Adicione os demais campos exigidos pelo recurso desejado e valide na ferramenta oficial.

~~~json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "Bicicleta Modelo Exemplo",
  "image": "https://example.com/bicicleta.webp",
  "offers": {
    "@type": "Offer",
    "url": "https://example.com/bicicleta",
    "priceCurrency": "BRL",
    "price": "1299.00",
    "availability": "https://schema.org/InStock"
  }
}
~~~

## Negócio local

Preencha o perfil com categoria, horários, telefone e endereço ou área atendida conforme as regras da plataforma. Publique informações verdadeiras na página de contato. Evite endereços fictícios e avaliações fabricadas. Confira a elegibilidade do negócio antes de criar perfis.

## Idiomas

Use URLs próprias para traduções equivalentes e referências recíprocas. Os exemplos exigem URLs reais e acessíveis.

~~~html
<link rel="alternate" hreflang="pt-BR" href="https://example.com/br/servicos">
<link rel="alternate" hreflang="en" href="https://example.com/en/services">
~~~

## Validação e ferramentas

- Search Console e Bing Webmaster Tools para inspeção e desempenho mediante acesso autorizado.
- PageSpeed Insights para dados disponíveis de campo e diagnóstico de laboratório.
- Rich Results Test para recursos suportados pelo Google, validador Schema.org para vocabulário.
- IndexNow pode notificar buscadores participantes sobre alterações. Confirmar suporte e propriedade antes de usar. Notificação não garante indexação.
- Ao avaliar uma queda após atualização, verificar o painel de status, aguardar o término e comparar períodos equivalentes considerando sazonalidade.

