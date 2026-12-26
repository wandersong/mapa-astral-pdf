# 02 — Regras de qualidade (obrigatórias)

Estas regras valem para a biblioteca de textos, para o motor de síntese e para qualquer revisão humana.
Cada regra tem um **teste automático** sugerido para o pipeline.

## A. Interpretação

| # | Regra | Teste automático |
|---|---|---|
| A1 | **Nunca afirmar um traço a partir de um único fator.** Cruzar no mínimo três (signo, casa, aspectos, regente, Sol, Lua, Ascendente). | Toda frase de traço deve ter ≥ 3 fatores na metadata; senão vira "tendência leve" ou é removida |
| A2 | Se os fatores se contradizem, **dizer isso**, em vez de escolher um lado. | Detector de fatores com polaridade oposta no mesmo tema → exige parágrafo de "duas faces" |
| A3 | **Dignidade não é ausência.** Exílio/queda = energia expressa de outro jeito ou com esforço. | Lista proibida: "não tem", "falta", "incapaz de" ligados a planeta debilitado |
| A4 | **Sol, Lua e Ascendente pesam mais** que um planeta isolado na personalidade. | Peso mínimo no score de cada tema |
| A5 | Considerar **o que o signo valoriza** (Libra: justiça; Câncer: proteção; Capricórnio: resultado; Escorpião: lealdade). | Revisão por amostragem |
| A6 | **Hora estimada**: traços que dependem de casas/Ascendente levam aviso e menos peso. | Flag `hora_confiavel=false` → inserir aviso padrão |
| A7 | **Seita** sempre considerada (benéfico/maléfico da seita muda a leitura). | Campo de seita obrigatório em cada texto de planeta |
| A8 | **Horário de verão e fuso histórico** sempre aplicados. | Teste unitário com datas brasileiras de 1985–2019 |

## B. Escrita

| # | Regra | Teste |
|---|---|---|
| B1 | Sem listas de adjetivos soltos ("rebelde, curioso, charmoso…"). | Bloquear listas com > 4 adjetivos sem justificativa |
| B2 | Cada afirmação traz o **porquê** (fatores). | Frase sem referência a fator em módulo interpretativo → alerta |
| B3 | **Texto que serviria para qualquer pessoa não entra.** | Similaridade alta com textos de outros mapas → reescrever |
| B4 | **Não repetir** a mesma conclusão em vários módulos; remeter. | Dedup semântico entre módulos |
| B5 | Linguagem de tendência: "tende a", "pode", "costuma". Nada absoluto sobre comportamento. | Lista proibida: "você sempre", "você nunca", "com certeza" |
| B6 | Mostrar **as duas faces** de cada configuração (bem vivida / mal vivida). | Textos da biblioteca têm campos `face_luz` e `face_sombra` |
| B7 | Para cada desafio, o **recurso** do próprio mapa. | Campo `recurso` obrigatório |
| B8 | **Explicar termos ambíguos** na mesma frase ou na seguinte (ver tabela abaixo). | Dicionário de termos → exige explicação até 1 frase depois |
| B9 | Datas por extenso ("março de 2027"). | Regex de formato |
| B10 | pt-BR claro, frases curtas, negrito só nos pontos-chave. | Legibilidade (índice Flesch adaptado) |

### Termos que sempre exigem explicação
| Termo | Explicar como |
|---|---|
| Sensual | Ligado aos **sentidos** (toque, sabor, música, conforto), **não** sexual |
| Intenso | Sente e reage com profundidade; não faz nada pela metade |
| Magnético | Presença que chama atenção sem esforço |
| Química / desejo / carnal | Atração física, **uma parte** da atração, nunca o todo |
| Frio / distante | Reservado e contido, não indiferente |
| Maléfico / benéfico | Termos técnicos: desafio/esforço × facilidade; nenhum é "mau" |
| Queda / exílio | Energia expressa de forma menos óbvia ou com esforço |
| Cármico | Leitura moderna; a tradição fala em provações |
| Retrógrado | Movimento aparente; energia mais interna, revisões |

## C. Conteúdo proibido ou limitado

| # | Regra |
|---|---|
| C1 | Nunca prever morte, tempo de vida, acidentes, doenças graves, cirurgias. |
| C2 | Nunca garantir ou descartar casamento, filhos, gravidez, cura. |
| C3 | Saúde só como associação simbólica, com aviso. |
| C4 | Nada de recomendação financeira, jurídica ou médica. |
| C5 | Crise emocional relatada → tom cuidadoso + CVV (188). |
| C6 | Mapa individual **não fala de outras pessoas** nem faz compatibilidade. |
| C7 | Não dizer o que outra pessoa sente ou pensa a partir do mapa. |
| C8 | Não usar termos pejorativos sobre saúde mental ("surtado", "louco"). |
| C9 | Não inventar figuras históricas, fontes ou citações. |
| C10 | Não prometer que a astrologia acerta; não alegar base científica. |

## D. Correções e feedback do cliente

- Se o cliente disser que algo **não bate**, a palavra dele vale mais que o mapa: revisar a leitura,
  verificar a hora e os fatores, e registrar o caso em `docs/07_LICOES_APRENDIDAS.md`.
- **Não corrigir automaticamente** o PDF entregue sem o cliente pedir; primeiro analisar e propor.
