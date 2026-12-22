# Mapa Astral em PDF: skill para agentes de IA

Gera uma leitura completa de mapa astral pela **astrologia tradicional** e entrega em **PDF** (15 a 20 páginas):
personalidade, aparência, temperamento, propósito, carreira, dinheiro, amor, família, amizades, saúde simbólica,
previsões dos próximos anos (profecções, firdárias e trânsitos), espiritualidade, arcanos e curiosidades.

## Como usar (para qualquer pessoa)

Envie para a IA, junto com esta skill:
1. **A imagem do mapa astral** (print da roda com os graus ou da lista de planetas), **ou** a data, hora e cidade de nascimento;
2. O **nome** da pessoa;
3. A frase: **"Gere o mapa astral em PDF"**.

A IA vai:
1. deduzir a data e a hora a partir da imagem (ou usar os dados enviados);
2. calcular tudo com efemérides astronômicas (Swiss Ephemeris);
3. mostrar um **resumo no chat**;
4. gerar e entregar o **PDF**.

> Dica: se você souber a **hora e a cidade exatas** de nascimento, envie também. A leitura das casas e as datas
> de previsão ficam bem mais precisas.

## Instalação por ambiente

A skill segue o formato aberto de *Agent Skills* (uma pasta com `SKILL.md`, scripts e referências).
Em todos os casos é preciso **Python 3.9+** e instalar as dependências:

```bash
pip install -r requirements.txt
```

| Ambiente | Como instalar |
|---|---|
| **Claude (claude.ai / app)** | Envie o arquivo `.skill` (ou `.zip`) em Configurações → Skills, se a sua conta permitir. Depois, é só mandar a imagem do mapa e pedir o PDF. |
| **Claude Code** | Copie a pasta `mapa-astral-pdf` para `~/.claude/skills/` (todas as conversas) ou para `.claude/skills/` dentro do projeto. |
| **Cursor, Windsurf, VS Code (Copilot/agentes), Codex, Gemini CLI e outros** | Copie a pasta para o seu projeto e, nas regras do agente (`AGENTS.md`, `.cursorrules`, `.github/copilot-instructions.md`, etc.), adicione: *"Para mapas astrais, siga as instruções de `mapa-astral-pdf/SKILL.md`."* Ou simplesmente anexe o `SKILL.md` na conversa. |
| **Terminal, sem IA** | Os scripts funcionam sozinhos para os cálculos; a parte da interpretação (o texto do PDF) é escrita pela IA ou por você no `conteudo.json`. |

## Uso manual dos scripts

```bash
# 1) Deduzir data e hora a partir de uma imagem (posições lidas no mapa)
python scripts/encontrar_nascimento.py --obs "Sol=24.3 Vir; Lua=25 Vir; Júpiter=9 Esc; Saturno=21.5 Lib" \
  --asc "17 Sag" --lat -23.55 --lon -46.63 --fuso -3

# 2) Calcular todos os dados técnicos
python scripts/calcular_mapa.py --data 17/09/1982 --hora 10:45 --fuso -3 --lat -23.55 --lon -46.63 --saida dados_mapa.json

# 3) Gerar o PDF a partir do texto da leitura
python scripts/gerar_pdf.py exemplos/conteudo_exemplo.json "Mapa Astral de Exemplo.pdf"
```

## Avisos
- Astrologia é uma linguagem simbólica, sem comprovação científica: o PDF descreve **tendências**, não destino.
- A seção de saúde traz apenas associações tradicionais e **não substitui** orientação médica.
- Por padrão, o PDF fala **apenas da pessoa do mapa**, sem comparações com outras pessoas.

## Licença
Uso livre (MIT). Cálculos com [pyswisseph](https://pypi.org/project/pyswisseph/) (Swiss Ephemeris, licença AGPL/profissional da Astrodienst) e PDF com [ReportLab](https://www.reportlab.com/).
