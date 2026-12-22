# Auditoria de SEO para Codex e Claude Code

Skill reutilizável para revisar projetos web em desenvolvimento ou sites publicados. Ela orienta o Codex e Claude Code a verificar critérios de busca, reunir evidências e entregar um plano de correção com exemplos adaptados ao projeto.

## CODEX

## Sumário

- [O que a skill faz](#o-que-a-skill-faz)
- [Requisitos](#requisitos)
- [Instalação](#instalação)
- [Como utilizar](#como-utilizar)
- [Como funciona a auditoria](#como-funciona-a-auditoria)
- [Critérios verificados](#critérios-verificados)
- [Como interpretar o relatório](#como-interpretar-o-relatório)
- [Leitor de HTML local](#leitor-de-html-local)
- [Limitações e privacidade](#limitações-e-privacidade)
- [Estrutura e manutenção](#estrutura-e-manutenção)

## O que a skill faz

A skill organiza uma revisão de SEO técnico, conteúdo, reputação, experiência de uso, busca local, comércio eletrônico e visibilidade em respostas de IA. O Codex adapta a análise ao tipo de projeto e às ferramentas disponíveis.

Para cada problema encontrado, a auditoria deve apresentar a evidência, a razão da correção, o efeito provável na busca e uma ação concreta. Quando couber, deve mostrar um exemplo de HTML, JSON-LD, configuração ou alteração no código, acompanhado de uma forma de validar o resultado.

A auditoria funciona em dois cenários principais.

- **Projeto local** — examina código, modelos de página e configurações disponíveis. Verificações que dependem de produção ficam pendentes.
- **Site publicado** — pode examinar páginas públicas e respostas HTTP, conforme os recursos e permissões disponíveis. A cobertura deve indicar quais URLs foram verificadas.

A revisão é somente leitura por padrão. Para modificar o projeto, solicite a implementação explicitamente.

## Requisitos

- Codex com suporte a skills locais.
- A pasta do projeto ou uma URL pública para análise.
- Acesso à internet quando for necessário consultar páginas públicas ou documentação atualizada.
- Python 3 para executar manualmente o leitor de HTML incluído. O leitor usa apenas a biblioteca padrão.
- Acesso autorizado às contas de Search Console, Bing Webmaster Tools ou ferramentas de análise para verificar dados privados dessas plataformas.

A skill não exige uma conta de buscador para examinar arquivos locais. Ferramentas de navegador, desempenho e rastreamento podem ampliar a análise quando estiverem disponíveis.

## Instalação

### Windows

1. Extraia o pacote completo, preservando a pasta `auditoria-seo` e suas subpastas.
2. Copie essa pasta para `%USERPROFILE%\.codex\skills\`.
3. Confira se o arquivo principal está em `%USERPROFILE%\.codex\skills\auditoria-seo\SKILL.md`.
4. Abra o Codex. Se a skill ainda não aparecer, reinicie a sessão ou o aplicativo e confira novamente.

Se `CODEX_HOME` estiver configurado, use a pasta `skills` dentro desse diretório.

Exemplo no PowerShell, depois de extrair o pacote na pasta atual

~~~powershell
$destino = Join-Path $env:USERPROFILE ".codex\skills"
New-Item -ItemType Directory -Force $destino | Out-Null
Copy-Item -LiteralPath ".\auditoria-seo" -Destination $destino -Recurse
~~~

Se já existir uma instalação, faça uma cópia de segurança e compare os arquivos antes de substituir. A instalação anterior pode conter personalizações.

### macOS e Linux

Copie a pasta extraída para `~/.codex/skills/` ou para `$CODEX_HOME/skills/` quando essa variável estiver definida.

~~~bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
cp -R ./auditoria-seo "${CODEX_HOME:-$HOME/.codex}/skills/"
~~~

Confira se `SKILL.md` está diretamente dentro de `auditoria-seo`. Evite criar uma pasta duplicada com o mesmo nome.

### Uso em um único projeto

Para manter a skill junto ao repositório, uma opção é colocá-la em `.agents/skills/auditoria-seo/` na raiz do projeto, caso sua versão do Codex reconheça skills de projeto. Preserve os arquivos e as subpastas. Use a instalação global quando quiser reutilizá-la em vários projetos.

Se a skill não for reconhecida, confira o diretório, o nome exato de `SKILL.md` e a versão do Codex. A pasta deve conter o arquivo principal com o campo `name: auditoria-seo`.

## Como utilizar

Abra o projeto no Codex e escreva uma solicitação como as seguintes.

### Auditoria completa

~~~text
Use $auditoria-seo para auditar este projeto web. Verifique todos os critérios aplicáveis e apresente os problemas por prioridade, com evidências, impactos, correções e exemplos.
~~~

### Site publicado

~~~text
Use $auditoria-seo para analisar https://example.com. Inclua a página inicial, páginas de serviços e artigos. Informe as URLs examinadas e o que não foi possível verificar.
~~~

### Projeto antes da publicação

~~~text
Use $auditoria-seo para revisar o código antes do lançamento. Verifique títulos, canonical, robots, sitemap, renderização e dados estruturados. Liste também os testes pendentes em produção.
~~~

### Negócio local ou loja

~~~text
Use $auditoria-seo para revisar esta loja virtual. Verifique produtos, preço, estoque, dados estruturados, frete e devoluções. Identifique as divergências que dependem de acesso ao Merchant Center.
~~~

### Implementação das correções

~~~text
Com base na auditoria anterior, implemente as correções P0 e P1 no código. Preserve as funcionalidades existentes, execute os testes disponíveis e indique o que precisa ser validado após a publicação.
~~~

Informe domínio de produção, público, idioma e objetivo comercial quando essas informações não estiverem no projeto. Isso ajuda a distinguir páginas que devem ser públicas das que precisam permanecer privadas.

## Como funciona a auditoria

1. O Codex identifica o objetivo, a tecnologia e o escopo disponível.
2. Examina os critérios aplicáveis e registra evidências em arquivos, URLs ou resultados de ferramentas.
3. Em sites publicados, seleciona páginas representativas dos modelos existentes e amplia a análise quando encontra falhas recorrentes.
4. Consulta ferramentas e documentação disponíveis para confirmar questões que dependem de dados externos ou regras atualizadas.
5. Entrega o inventário de achados, a cobertura e a sequência recomendada de correções.

Uma amostra de páginas não garante cobertura integral do site. Para uma verificação exaustiva, forneça um inventário de URLs ou solicite rastreamento completo com limites adequados ao servidor.

## Critérios verificados

| Área | Exemplos de verificação |
| --- | --- |
| Rastreamento e indexação | Respostas HTTP, redirecionamentos, robots.txt, noindex, cabeçalhos, sitemap e canonical |
| Arquitetura | Links internos, páginas órfãs, parâmetros, filtros, paginação e versões por idioma |
| Conteúdo | Intenção da busca, títulos, descrição, clareza, originalidade, atualização e fontes |
| Renderização | HTML inicial, conteúdo carregado por JavaScript, diferenças entre celular e computador |
| Experiência | Navegação, acessibilidade, anúncios intrusivos e Core Web Vitals |
| Dados estruturados | Sintaxe, tipos pertinentes, consistência com o conteúdo e elegibilidade para resultados enriquecidos |
| Reputação | Identidade, fontes, links recebidos quando verificáveis, avaliações e sinais de spam |
| Busca local | Perfil da empresa, categorias, horários, endereço ou área de atendimento |
| Comércio | Produtos, preço, moeda, estoque, políticas comerciais e consistência dos feeds |
| Busca com IA | Acesso dos robôs de busca, clareza, fontes e dados verificáveis |
| Monitoramento | Indexação, impressões, cliques, CTR, posição, conversões e relatórios de IA disponíveis |

A skill diferencia requisitos técnicos, recomendações e hipóteses. Um recurso opcional ausente só deve virar problema quando houver uma razão concreta para utilizá-lo.

## Como interpretar o relatório

### Estados dos critérios

- **Aprovado** — a evidência disponível indica conformidade no escopo examinado.
- **Falha** — existe um problema identificado.
- **Aviso** — há risco ou oportunidade que exige análise contextual.
- **Não aplicável** — o critério não se aplica ao projeto.
- **Não verificado** — faltam dados, ferramentas ou acesso para concluir.

### Prioridades

| Prioridade | Significado |
| --- | --- |
| P0 | Bloqueio confirmado de páginas essenciais, exposição indevida ou falha grave |
| P1 | Problema de impacto relevante, comprovado ou provável |
| P2 | Melhoria contextual |
| P3 | Oportunidade de menor impacto |

As prioridades dependem da abrangência e da finalidade da página. Um `noindex` em uma área privada pode ser intencional. Em uma página pública essencial, pode impedir sua indexação.

### Exemplo ilustrativo de achado

**P1 — Página de serviço com noindex acidental**

- **Evidência** — o HTML da página pública contém `<meta name="robots" content="noindex">`.
- **Motivo** — a página deveria estar disponível para pesquisa.
- **Impacto provável** — buscadores que processarem a diretiva podem excluir a página dos resultados.
- **Correção** — remover a diretiva apenas dessa página e revisar também o cabeçalho X-Robots-Tag.
- **Exemplo** — manter o título e o conteúdo públicos sem a diretiva de exclusão.
- **Validação** — conferir a resposta publicada e utilizar a inspeção de URL do buscador.

O exemplo é fictício. Em uma auditoria real, o relatório deve identificar a URL ou o arquivo afetado.

## Leitor de HTML local

O arquivo `scripts/inspecionar_html.py` extrai informações de um HTML salvo e imprime JSON. Ele registra títulos, metadados, canonical, cabeçalhos, imagens, links e a validade sintática de JSON-LD.

No Windows, com a skill instalada no diretório padrão

~~~powershell
python "$env:USERPROFILE\.codex\skills\auditoria-seo\scripts\inspecionar_html.py" ".\pagina.html"
~~~

No macOS ou Linux

~~~bash
python3 "${CODEX_HOME:-$HOME/.codex}/skills/auditoria-seo/scripts/inspecionar_html.py" ./pagina.html
~~~

Para salvar a saída, redirecione para um arquivo, por exemplo `> relatorio-html.json`.

O leitor não acessa URLs, não executa JavaScript, não mede desempenho e não verifica cabeçalhos HTTP. Suas observações são pistas para revisão. A ausência de H1 ou de descrição, por exemplo, exige interpretação conforme a página. JSON válido também precisa ser conferido quanto ao vocabulário e às regras do buscador.

## Limitações e privacidade

- Nenhuma auditoria garante indexação, posição nos resultados ou citações em respostas de IA.
- Dados de tráfego, backlinks, ações manuais e relatórios privados dependem de ferramentas e acessos específicos.
- Métricas de laboratório não substituem dados de usuários reais. Quando houver dados de campo, a análise deve distinguir as duas fontes.
- O acesso a robôs de busca e a permissão para treinamento de modelos podem ser independentes. A decisão pertence ao responsável pelo site.
- Não inclua senhas, tokens ou dados pessoais nos relatórios. Use exemplos fictícios quando necessário.
- As regras dos buscadores mudam. A skill orienta consultar documentação oficial atual quando isso afetar a conclusão.

## Estrutura e manutenção

~~~text
auditoria-seo/
├── SKILL.md
├── README.md
├── agents/
│   └── openai.yaml
├── references/
│   ├── criterios.md
│   ├── relatorio.md
│   ├── fontes-e-exemplos.md
│   └── cenarios.md
└── scripts/
    └── inspecionar_html.py
~~~

- `SKILL.md` orienta o fluxo da auditoria.
- `agents/openai.yaml` contém informações de apresentação da skill.
- `references/criterios.md` reúne os critérios de análise.
- `references/relatorio.md` define a estrutura dos achados e das prioridades.
- `references/fontes-e-exemplos.md` reúne fontes oficiais e exemplos técnicos.
- `references/cenarios.md` traz exemplos de migração, desempenho, produtos e idiomas.
- `scripts/inspecionar_html.py` auxilia a inspeção estática local.

Para manter a skill, atualize os critérios conforme a documentação oficial dos buscadores. Ao alterar o leitor de HTML, teste uma página válida e outra com erros conhecidos. Preserve o nome da pasta e as referências relativas.

