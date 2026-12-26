# 03 — Biblioteca de textos base

A biblioteca é a **matéria-prima escondida**. O cliente nunca vê um texto da biblioteca "cru": o motor
escolhe as peças certas e escreve a síntese cruzada. Isso dá consistência, reduz custo de IA e permite
revisão humana uma única vez.

## 1. Inventário de combinações

| Família | Chave | Quantidade | Prioridade |
|---|---|---|---|
| Ascendente | signo | 12 | Núcleo |
| Planeta em signo × seita | planeta, signo, seita | 7 × 12 × 2 = 168 | Núcleo |
| Planeta em casa | planeta, casa | 84 | Núcleo |
| Regente da casa X na casa Y | X, Y | 144 | Núcleo |
| Aspectos entre clássicos | par, aspecto | 21 × 5 = 105 | Núcleo |
| Aspectos a Ascendente e MC | planeta, ângulo, aspecto | 70 | Núcleo |
| Condições especiais | planeta, condição (R, sob os raios, combusto, cazimi) | ~25 | Completo |
| Partes em casa | parte, casa | 13 × 12 = 156 | Completo/Premium |
| Regente de Parte em casa | parte, casa | 156 | Premium |
| Profecção: casa do ano | casa | 12 | Completo |
| Senhor do ano em condição | planeta, condição resumida (forte/médio/fraco, seita) | ~42 | Completo |
| Firdária maior | planeta, condição | ~42 | Completo |
| Subperíodo de firdária | maior, menor | 49 | Completo |
| Trânsito de Saturno | ponto natal, aspecto | 10 × 5 = 50 | Completo |
| Trânsito de Júpiter | ponto natal, aspecto | 50 | Completo |
| Eclipse em ponto | ponto, tipo | ~20 | Premium |
| Temperamento | tipo + misto | 8 | Núcleo |
| Revolução Solar: Asc da RS em casa natal | casa | 12 | Premium |
| Temas de vida por configuração | tema, configuração | ~400 | Completo/Premium |
| **Total aproximado** | | **~1.600 a 2.000** | |

**Núcleo (~600 textos)** sustenta um mapa de 80 a 100 páginas. Começar por ele.

## 2. Formato de cada texto (JSON)

```json
{
  "id": "planeta_signo:marte:libra:noturno",
  "familia": "planeta_signo",
  "chaves": {"planeta": "marte", "signo": "libra", "seita": "noturno"},
  "dignidade": "exilio",
  "temas": ["conflito", "acao", "relacionamentos", "justica"],
  "resumo": "Ação guiada por senso de justiça e equilíbrio.",
  "texto_base": "Em Libra, Marte age de forma medida ...",
  "face_luz": "Defende com firmeza o que é justo; negocia bem; coragem a serviço do outro.",
  "face_sombra": "Pode comprar todas as brigas por princípio, ou hesitar quando não vê causa clara.",
  "recurso": "Vênus, regente de Libra: escolher batalhas, buscar acordos.",
  "na_pratica": ["Reage forte a injustiças", "Prefere resolver conversando, mas não recua quando acha que tem razão"],
  "nao_afirmar_sozinho": ["evita conflito", "é passivo", "não sabe se impor"],
  "cruzar_com": ["sol", "ascendente", "regente_de_marte", "aspectos_de_marte", "casa_de_marte"],
  "termos_a_explicar": ["exílio"],
  "fontes": ["Valens, Antologia II", "Lilly, Christian Astrology I"],
  "revisado_por": "",
  "versao": 1
}
```

Campos-chave:
- `nao_afirmar_sozinho`: conclusões que **só** podem aparecer se outros fatores confirmarem (proteção contra o Caso 1).
- `cruzar_com`: o que o motor precisa consultar antes de usar o texto.
- `face_luz` / `face_sombra` / `recurso`: garantem equilíbrio (regras B6 e B7).

## 3. Guia de escrita dos textos base

- 120 a 250 palavras no `texto_base`.
- Falar do planeta **no signo** e do que o signo valoriza, sem fatalismo.
- Nunca usar "você sempre/nunca".
- Não citar casas no texto de signo (casas têm textos próprios): evita repetição.
- Fontes: só citar se o conceito realmente vier daquele autor.

## 4. Exemplo completo de 3 textos

### planeta_signo:lua:touro:diurno
> **Resumo:** emoções estáveis, necessidade de segurança concreta.
> **Texto base:** A Lua está exaltada em Touro, a posição mais forte para ela na tradição. As emoções
> tendem a ser constantes e a se acalmar com o que é concreto: o corpo, a natureza, uma casa organizada,
> comida boa, rotina. A pessoa costuma ser leal e paciente com quem ama, e precisa de tempo para mudar de
> sentimento ou de opinião. Num mapa diurno, a Lua não é a luz da seita, o que deixa essa força mais
> voltada para a vida privada do que para a visibilidade pública.
> **Luz:** constância, lealdade, presença física e afetiva. **Sombra:** apego, teimosia, dificuldade de
> lidar com mudanças bruscas. **Recurso:** Vênus, regente de Touro: prazer e beleza como forma de se
> regular.
> **Não afirmar sozinho:** "possessiva", "materialista".

### regente_casa:7:5
> O regente da Casa 7 está na Casa 5: os relacionamentos se misturam com prazer, criatividade e lazer. É
> comum conhecer parceiros em contextos de diversão, arte ou eventos, e buscar relações com leveza e
> alegria. Em leitura tradicional, a Casa 5 é "boa fortuna": as parcerias tendem a trazer contentamento
> quando o regente está em boa condição.

### transito:saturno:conjuncao:ascendente
> Saturno passa sobre o Ascendente: fase de peso pessoal, responsabilidade e redefinição de identidade. O
> corpo pode pedir mais descanso; a pessoa tende a amadurecer, cortar excessos e assumir compromissos.
> Costuma ser lembrado depois como um período de virada. **Duração:** de algumas semanas a meses, com até
> três passagens.

## 5. Produção e revisão
1. Gerar com IA em lotes de 20, usando este documento + `02_REGRAS_DE_QUALIDADE.md` como instrução.
2. Validar o JSON (schema) e as listas proibidas automaticamente.
3. Revisão humana: 100% do Núcleo; 20% por amostragem nas demais famílias.
4. Versionar no Git (`biblioteca/*.json`), com campo `versao`.
