---
name: mapa-astral-pdf
description: Gera uma leitura completa de mapa astral pela astrologia tradicional e entrega em PDF, a partir da imagem de um mapa (roda/lista de planetas) ou dos dados de nascimento. Use quando alguém enviar um mapa astral ou data, hora e local de nascimento e pedir leitura, interpretação, previsões ou um PDF do mapa.
---

# Mapa Astral em PDF (astrologia tradicional)

Esta skill transforma um mapa astral em um **PDF completo, de 15 a 20 páginas**, com leitura pela
astrologia tradicional (helenística e medieval): personalidade, propósito, carreira, dinheiro, amor,
família, amizades, saúde (simbólica), previsões dos próximos anos, espiritualidade e curiosidades.

Funciona em qualquer ambiente que rode Python 3.9+ (Claude Code, Claude.ai com ferramentas de código,
Cursor, Windsurf, VS Code com agentes, Codex, ou o terminal). Dependências:

```bash
pip install -r requirements.txt      # pyswisseph, reportlab, pillow
```

## O que a pessoa envia

Uma destas opções:
1. **A imagem do mapa** (roda com graus ou lista de planetas, por exemplo de sites como Astrolink/Astro.com).
2. **Data, hora e cidade de nascimento** (o mais preciso).

E, opcionalmente: o nome da pessoa, o gênero (para algumas regras tradicionais de casamento) e o idioma desejado.

## Fluxo de trabalho

### 1. Obter os dados de nascimento
- **Se vieram data, hora e cidade:** use-os direto. Descubra latitude, longitude e fuso (atenção ao
  horário de verão histórico do país naquela data).
- **Se veio só a imagem:** leia na imagem o signo e o grau de cada planeta (Sol, Lua, Mercúrio, Vênus,
  Marte, Júpiter, Saturno e, se houver, Urano, Netuno, Plutão) e o Ascendente. Depois rode:

  ```bash
  python scripts/encontrar_nascimento.py \
    --obs "Sol=24.3 Vir; Lua=25 Vir; Mercúrio=17 Lib; Vênus=12 Vir; Marte=28 Esc; Júpiter=9 Esc; Saturno=21.5 Lib" \
    --asc "17 Sag" --lat -23.55 --lon -46.63 --fuso -3 --de 1930 --ate 2025
  ```
  - O primeiro candidato com `erro_total` baixo (menos de ~3) é a data provável.
  - Se a cidade não for conhecida, use a capital do país e **diga ao usuário que a hora é estimada**.
  - Em imagens que mostram dois conjuntos de planetas (cores diferentes), um deles costuma ser o
    **céu do dia** (trânsitos). Use só o conjunto do nascimento e explique isso ao usuário.
  - Se o Ascendente estiver no último ou no primeiro grau de um signo, avise que a hora exata pode mudar
    o signo do Ascendente.

### 2. Calcular todos os dados técnicos
```bash
python scripts/calcular_mapa.py --data 17/09/1982 --hora 10:45 --fuso -3 --lat -23.55 --lon -46.63 \
  --passado 2015 --ate 2030 --saida dados_mapa.json
```
O JSON traz: planetas com signo, grau, casa (signo inteiro), dignidades, papel na seita, combustão;
Ascendente, Meio do Céu, regentes das casas; Partes da Fortuna, do Espírito e do Casamento; aspectos com
orbes; fase da Lua; temperamento calculado; profecções anuais; firdárias com subperíodos; trânsitos de
Saturno e Júpiter sobre os pontos natais (com datas); e os arcanos pessoais (numerologia do tarô).

**Não invente posições nem datas:** toda afirmação técnica do PDF deve vir desse JSON.

### 3. Escrever a leitura
Leia `references/guia_interpretacao.md` antes de escrever. Ele traz o método tradicional, os significados
de casas, planetas e dignidades, e **a estrutura obrigatória do PDF** (12 seções + nota final, com todas
as perguntas). Escreva o conteúdo num arquivo `conteudo.json` no formato de `exemplos/conteudo_exemplo.json`.

### 4. Gerar o PDF
```bash
python scripts/gerar_pdf.py conteudo.json "Mapa Astral de Fulana.pdf"
```
Coloque o caminho da imagem do mapa em `imagem_mapa` para ela aparecer na capa (recorte bordas de print
de celular, se houver). Depois de gerar, confira o número de páginas e, se possível, veja a capa e uma
página interna. Entregue o PDF ao usuário com um resumo de 3 a 5 linhas no chat.

## Regras de conteúdo (obrigatórias)

- **Fale só da pessoa do mapa.** Não mencione outras pessoas nem faça comparações/compatibilidade
  **a menos que o usuário peça explicitamente**. Se pedir, faça um documento separado.
- **Mostre primeiro um resumo no chat** (núcleo do mapa, qualidades, desafios, momento atual) e depois gere o PDF.
- **Deixe claro o que é estimado:** data deduzida, hora aproximada, cidade não informada.
- **Linguagem acessível:** explique cada termo técnico na primeira vez que aparecer.
- **Palavras com duplo sentido:** nunca use termos ambíguos sem explicar o que querem dizer ali.
  O caso mais comum é **"sensual"**: na leitura, significa *ligado aos sentidos* (toque, conforto,
  sabor, beleza, natureza, presença física, afeto concreto) e **não** "sexual". Sempre que usar
  "sensual", "intenso", "magnético", "carnal", "desejo", "química" ou parecidos, diga de onde vem no
  mapa e descreva em exemplos concretos o que isso significa no dia a dia. Veja a seção 9 do guia.
- **Analise o mapa inteiro antes de afirmar um traço.** Nunca tire uma característica de um único fator
  (ex.: "Marte em Libra = evita conflito"). Antes de afirmar qualquer traço de comportamento, cruze pelo
  menos três pontos: signo, casa, aspectos, regente do planeta, Sol, Lua e Ascendente. Se eles se
  contradizem, diga isso no texto em vez de escolher um lado. Veja a seção 10 do guia.
- **Dignidade não é ausência.** Exílio ou queda mostram que a energia se expressa de um jeito diferente ou
  com mais esforço, não que ela falta. Ex.: Marte em Libra pode brigar muito, só que por justiça.
- **A pessoa se conhece melhor que o mapa.** Em traços de comportamento, use linguagem de tendência e
  apresente as duas formas possíveis de viver a configuração. Se a pessoa disser que algo não bate, não
  insista: reveja a leitura.
- **Horário estimado:** quando a hora for deduzida ou aproximada, avise que traços ligados ao Ascendente e
  às casas podem não bater, e dê mais peso aos signos dos planetas.
- **Nada de fatalismo:** astrologia descreve tendências simbólicas. Use "tende a", "costuma", "pode".
- **Saúde:** só associações simbólicas tradicionais, sempre com o aviso de que não é diagnóstico.
- **Filhos, morte, doenças graves:** nunca preveja datas de morte; sobre filhos, diga que nenhum mapa garante ou descarta.
- **Sofrimento emocional:** se o usuário contar que a pessoa está em crise, inclua com delicadeza a
  recomendação de apoio profissional e um contato de crise do país (no Brasil, **CVV 188**, cvv.org.br).
  Não use termos como "surtado" no PDF: prefira "período de muita pressão".
- **Não invente fontes:** em "figura histórica com mapa parecido", só cite alguém se tiver certeza dos
  dados; caso contrário, diga que não incluiu para não arriscar informação imprecisa.
- **Teste de precisão:** inclua anos passados marcados por trânsitos fortes (retorno de Saturno,
  Saturno sobre Ascendente/Sol/Lua), para a pessoa conferir se a hora estimada está boa.
- **Idioma:** escreva no idioma do usuário (padrão: português do Brasil).
- **Nome do arquivo:** só letras, números, espaços, `-` e `_` (ex.: `Mapa Astral de Fulana.pdf`).

## Arquivos da skill

- `scripts/astro_core.py`: cálculos (posições, casas, dignidades, seita, partes, aspectos, temperamento,
  profecções, firdárias, trânsitos, arcanos).
- `scripts/encontrar_nascimento.py`: deduz data e hora a partir das posições lidas numa imagem.
- `scripts/calcular_mapa.py`: gera o `dados_mapa.json` com tudo o que a leitura precisa.
- `scripts/gerar_pdf.py`: monta o PDF (capa, sumário, seções, tabelas, rodapé).
- `references/guia_interpretacao.md`: método, significados e a estrutura completa do PDF.
- `exemplos/conteudo_exemplo.json`: modelo do arquivo de conteúdo.
