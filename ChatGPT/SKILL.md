---
name: auditoria-seo
description: Audita projetos web quanto a SEO técnico, conteúdo, reputação, busca local, comércio e visibilidade em buscas com IA. Use para revisar sites ou projetos em desenvolvimento e entregar achados priorizados com correções e exemplos aplicáveis.
---

# Auditoria de SEO

Produza uma auditoria baseada em evidências, com todos os problemas encontrados e correções concretas. Adapte a cobertura ao tipo de projeto.

## Procedimento

1. Identifique o escopo, ambiente, domínio pretendido, tecnologia e objetivos. Examine instruções do projeto e arquivos relevantes. Sem URL pública, audite o código e marque verificações de produção como pendentes.
2. Leia [references/criterios.md](references/criterios.md) e percorra todos os critérios aplicáveis. Registre cada item como aprovado, falha, aviso, não aplicável ou não verificado, com evidência e motivo.
3. Para site público, faça amostragem representativa de modelos de página e páginas críticas, registrando URLs e cobertura. Verifique respostas HTTP, HTML recebido e, quando possível, HTML renderizado, mobile e cabeçalhos. Amplie a amostra diante de falhas sistêmicas. Respeite limites de acesso e evite carga excessiva.
4. Use ferramentas disponíveis para medições reais. O script [scripts/inspecionar_html.py](scripts/inspecionar_html.py) auxilia na leitura de HTML local estático. Não substitui navegador, rastreamento, testes de desempenho ou dados de ferramentas oficiais.
5. Consulte [references/fontes-e-exemplos.md](references/fontes-e-exemplos.md) para fontes e padrões de correção. Confira documentação oficial atual quando critérios ou recursos puderem ter mudado. Diferencie requisitos técnicos, recomendações e hipóteses.
   Para exemplos de desempenho, produtos, idiomas e migrações, consulte [references/cenarios.md](references/cenarios.md).
6. Entregue relatório conforme [references/relatorio.md](references/relatorio.md). Liste todos os pontos críticos encontrados e demais achados, com evidências, impacto, correção e exemplo ideal adaptado. Inclua cobertura e limitações.

## Limites

- Auditoria é somente leitura por padrão. Só altere arquivos quando o usuário solicitar implementação. Nesse caso valide alterações e relate o que mudou.
- Não invente medições, posições, tráfego, backlinks, credenciais ou acesso a contas. Dados de Search Console, Bing e analytics exigem acesso autorizado.
- Não confunda elegibilidade com garantia de indexação, ranking ou citação por IA. Não atribua pesos universais aos fatores.
- Não exponha segredos ou dados pessoais em relatórios. Use exemplos fictícios identificados.

