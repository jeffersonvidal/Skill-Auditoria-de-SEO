# Critérios de auditoria

Percorra os grupos abaixo. Registre evidências por URL ou arquivo e linha. Ausência de um recurso opcional só constitui problema quando houver finalidade demonstrável.

## Escopo e descoberta
- Objetivo de busca, público, idiomas, região, tipos de página e páginas que devem permanecer privadas.
- HTTP e HTTPS, cadeia de redirecionamento, status 200/3xx/4xx/5xx, erros leves com status 200, disponibilidade e certificados quando verificáveis.
- robots.txt por agente e caminho, meta robots e X-Robots-Tag, conflitos entre rastreamento e noindex. Autenticação para conteúdo privado.
- Sitemap válido com URLs canônicas indexáveis, datas verdadeiras e links internos rastreáveis. Páginas órfãs e profundidade de navegação.
- Canonical, duplicatas, parâmetros, paginação, filtros, redirecionamentos permanentes e consistência entre links, sitemap e canonical.
- HTML inicial e renderizado, dependência de JavaScript, links com href, recursos bloqueados e conteúdo visível sem interação. Inspecionar diferenças entre mobile e desktop.
- Para sites multilíngues, hreflang recíproco, códigos válidos e URLs equivalentes.

## Conteúdo e apresentação
- Intenção da consulta, título único e descritivo, descrição útil, título principal e hierarquia compreensível.
- Conteúdo principal original, correto, suficiente e atualizado quando necessário. Identificar duplicação, páginas vazias e criação em massa sem valor.
- Evidências, exemplos próprios, referências, autor e credenciais verificáveis conforme tema. Maior rigor em saúde, finanças e segurança.
- Identidade da organização, contato, políticas pertinentes e transparência comercial.
- Imagens com contexto e texto alternativo apropriado, alt vazio para decorativas, vídeos acessíveis e relevantes.
- Links contextuais, texto âncora descritivo, links quebrados e fontes externas pertinentes.
- Navegação, legibilidade, acessibilidade, anúncios e intersticiais intrusivos. Testar teclado e layout responsivo quando possível.

## Desempenho
- Core Web Vitals de campo no percentil 75 quando houver dados. LCP até 2,5 s, INP até 200 ms e CLS até 0,1 para faixa boa.
- Separar dados de campo e laboratório. Lighthouse e PageSpeed ajudam a diagnosticar, sem substituir INP de campo.
- Investigar imagens, fontes, scripts, cache, resposta do servidor e mudanças de layout conforme evidência.

## Dados estruturados
- JSON-LD ou outra marcação suportada, sintaxe válida, correspondência com conteúdo visível e requisitos do tipo.
- Organization, LocalBusiness, Article, Product/Offer, BreadcrumbList, Event e VideoObject somente quando pertinentes.
- Verificar documentação atual de resultados enriquecidos. Não prometer exibição. FAQ visível pode ajudar leitores mesmo sem resultado enriquecido.
- Validar com ferramentas oficiais e distinguir validade Schema.org de elegibilidade para o buscador.

## Reputação e spam
- Links externos recebidos e menções relevantes com dados disponíveis; avaliar contexto e naturalidade.
- Avaliações autênticas, identidade, políticas e evidências. Não inferir reputação de pontuação comercial isolada.
- Detectar cloaking enganoso, textos ocultos para manipulação, links pagos manipulativos, spam, páginas de entrada repetitivas, malware, avaliações falsas e marcação enganosa.
- Verificar ações manuais e problemas de segurança somente com acesso autorizado.

## Busca local, se aplicável
- Perfil da empresa, categoria, nome, endereço ou área atendida, telefone, horários, fotos reais e avaliações genuínas.
- Consistência em diretórios pertinentes e páginas locais úteis. Relevância, distância e destaque dependem da consulta e localização.

## Comércio, se aplicável
- Produtos, variantes, marca, identificadores, preço, moeda, estoque, fotos e descrições.
- Frete, devolução, vendedor, avaliações reais e coerência de dados com feeds e Merchant Center quando disponível.

## Busca por IA
- Acesso de Googlebot, Bingbot, OAI-SearchBot e PerplexityBot conforme preferência do proprietário. Verificar robots e possíveis bloqueios de CDN com evidência.
- Distinguir robôs de busca, treinamento e acesso solicitado pelo usuário. Não alterar permissões sem autorização.
- Clareza, informações verificáveis, conteúdo original, identificação consistente de entidades e links para fontes.
- Consultar relatórios de visibilidade em IA quando disponíveis. Citações variam por pergunta e momento. llms.txt não é requisito do Google.

## Medição
- Search Console e Bing Webmaster Tools, inspeção de URL, cobertura, consultas, impressões, cliques, CTR e posição.
- Relatórios de IA disponíveis, conversões e segmentação por página, dispositivo, país e período.
- Comparar períodos equivalentes e considerar sazonalidade. Sem acesso, indicar como verificar e marcar não verificado.

