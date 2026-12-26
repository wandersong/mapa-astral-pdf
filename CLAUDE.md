# CLAUDE.md — Contexto para quem for trabalhar neste repositório

Este repositório começou como uma **skill** que gera mapas astrais em PDF pela **astrologia tradicional**
e agora é a base de um **microSaaS** de mapas astrais premium, em português do Brasil.

Dono do projeto: Wanderson (GitHub `wandersong`). Idioma de trabalho e do produto: **pt-BR**.

## Leia nesta ordem antes de escrever código ou texto

1. `PROJETO.md`: visão do produto, diferenciação, oferta, roadmap e pendências legais.
2. `docs/01_ESTRUTURA_COMPLETA_DO_MAPA.md`: **tudo** o que o mapa deve conter (módulos, seções, perguntas, páginas).
3. `docs/02_REGRAS_DE_QUALIDADE.md`: regras obrigatórias de interpretação e escrita. **Não negociáveis.**
4. `docs/03_BIBLIOTECA_DE_TEXTOS.md`: como montar a biblioteca de textos base (combinações e formato).
5. `docs/04_ARQUITETURA_SAAS.md`: arquitetura proposta do sistema.
6. `docs/05_CONCORRENCIA_ASTROLINK.md`: o que a concorrência entrega e como superar.
7. `docs/06_TECNICAS_E_CALCULOS.md`: fórmulas e técnicas tradicionais usadas no cálculo.
8. `docs/07_LICOES_APRENDIDAS.md`: erros reais que já aconteceram e não podem se repetir.
9. `docs/modulos/*.md`: roteiro detalhado de cada um dos 26 módulos do mapa (perguntas, fatores, exemplos).
10. `exemplos/mapa_completo_exemplo_helena.md`: **modelo de referência** de um mapa inteiro preenchido
    (pessoa fictícia, dados astronômicos reais). Use como padrão de tom e formato.
11. `exemplos/antes_e_depois.md`, `exemplos/prompt_sintese_modulo.md`, `exemplos/biblioteca_exemplo.json`,
    `exemplos/formulario_de_pedido.md`, `exemplos/checklist_revisao.md`.
12. `SKILL.md` e `references/guia_interpretacao.md`: a skill original (continua válida).

## O que já existe e funciona

- `scripts/astro_core.py`: cálculos (pyswisseph): mapa natal, seita, dignidades, Partes, aspectos,
  temperamento, profecções, firdárias, trânsitos de Saturno e Júpiter, arcanos.
- `scripts/encontrar_nascimento.py`: deduz data/hora a partir das posições lidas numa imagem.
- `scripts/calcular_mapa.py`: gera um JSON com todos os dados técnicos.
- `scripts/gerar_pdf.py`: gera o PDF (reportlab) a partir de um JSON de conteúdo.

## Regras que valem para qualquer tarefa

- **Nunca** afirmar um traço a partir de um único fator astrológico. Cruzar pelo menos três.
- **Nunca** mencionar outras pessoas ou fazer comparações/compatibilidade num mapa individual,
  a menos que o cliente compre ou peça esse produto.
- **Sempre** explicar termos ambíguos (sensual, intenso, química, maléfico, queda…).
- **Nunca** prever morte, tempo de vida, doenças graves ou garantir filhos/casamento.
- **Sempre** aplicar horário de verão histórico e fuso correto antes de calcular.
- **Nunca** prometer que a astrologia "acerta": ela é uma linguagem simbólica sem comprovação científica.
- Texto que serviria para qualquer pessoa **não entra** no produto.
