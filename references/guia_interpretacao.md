# Guia de interpretação (astrologia tradicional)

Use este guia para escrever o `conteudo.json`. Todas as posições, casas, dignidades e datas vêm do
`dados_mapa.json` gerado por `scripts/calcular_mapa.py`.

---

## 1. Método

1. **Seita:** mapa **diurno** (Sol acima do horizonte) ou **noturno**.
   - Diurno: luz da seita = Sol; benéfico da seita = Júpiter; maléfico da seita = Saturno (fica "domesticado").
     Vênus e Marte ficam fora de seita (Marte é o maléfico mais difícil).
   - Noturno: luz da seita = Lua; benéfico da seita = Vênus; maléfico da seita = Marte.
     Júpiter e Saturno ficam fora de seita (Saturno é o maléfico mais difícil).
2. **Casas por signo inteiro:** o signo do Ascendente é a Casa 1, o seguinte a Casa 2, etc. Explique ao leitor
   que sites usam Placidus e que por isso alguns planetas podem aparecer em casas diferentes.
3. **Regente do mapa:** o regente do signo do Ascendente. Analise onde está, em que casa e em que condição.
4. **Força de cada planeta (dignidades):**
   - domicílio e exaltação = forte; exílio e queda = enfraquecido; peregrino = sem dignidade (depende do contexto);
   - casas angulares (1, 4, 7, 10) = ação visível; sucedentes (2, 5, 8, 11) = médio; cadentes (3, 6, 9, 12) = mais fraco;
   - casas difíceis: 6, 8 e 12 (e, para alguns, a 2). Casas boas: 1, 5, 9, 10, 11;
   - combustão (até ~8° do Sol) enfraquece; "sob os raios" (até ~15°) esconde. Lua junto ao Sol = nascimento na Lua Nova.
5. **Recepção:** planeta no signo de outro é "recebido" por ele. Recepção mútua (cada um no signo do outro) ajuda os dois.
6. **Partes:** Fortuna (corpo, bens, sorte) e Espírito (vontade, ação, propósito). Leia a casa onde caem e o regente.
7. **Aspectos:** conjunção, sextil (harmonia leve), quadratura (atrito), trígono (harmonia), oposição (tensão).
   Quanto menor o orbe, mais forte.
8. **Temperamento:** use o resultado do JSON (sanguíneo, colérico, melancólico, fleumático) e explique os fatores.
9. **Tempo:**
   - **Profecção anual:** a cada aniversário, um signo/casa "ativa"; o regente desse signo é o regente do ano.
   - **Firdárias:** grandes períodos de anos, cada um regido por um planeta, com subperíodos.
   - **Trânsitos:** Saturno (pressão, estrutura, provas, amadurecimento) e Júpiter (crescimento, apoio,
     ou exagero quando em atrito) sobre os pontos natais. Retorno de Saturno (~29 e ~58 anos), oposição de
     Saturno (~44), retorno de Júpiter (a cada ~12 anos).
10. **Leitura moderna (opcional):** Urano, Netuno e Plutão, carma e Nodos como "caminho" são da astrologia
    moderna. Se usar, diga que é leitura moderna.

---

## 2. Significados das casas

| Casa | Temas |
|---|---|
| 1 | corpo, aparência, personalidade, vitalidade, a própria pessoa |
| 2 | dinheiro, bens, recursos, valores, segurança |
| 3 | irmãos, comunicação, estudos básicos, vizinhança, viagens curtas |
| 4 | lar, família, pai (em parte), raízes, imóveis, o fim das coisas e a velhice |
| 5 | filhos, prazer, romance, criatividade, lazer (alegria de Vênus) |
| 6 | trabalho diário, rotina, saúde e doenças, serviço, empregados, animais (alegria de Marte) |
| 7 | casamento, parcerias, sócios, inimigos declarados, o público |
| 8 | morte simbólica, crises, heranças, dinheiro de outros, medos, profundidade |
| 9 | estudos superiores, viagens longas, fé, filosofia, religião (alegria do Sol) |
| 10 | carreira, reputação, autoridade, ação no mundo, a mãe (em algumas tradições) |
| 11 | amigos, grupos, aliados, esperanças, apoio (alegria de Júpiter) |
| 12 | isolamento, bastidores, inimigos ocultos, perdas, espiritualidade, hospitais (alegria de Saturno) |

Alegrias: Mercúrio na 1, Lua na 3, Vênus na 5, Marte na 6, Sol na 9, Júpiter na 11, Saturno na 12.

## 3. Significados dos planetas

| Planeta | Significa |
|---|---|
| Sol | identidade, vontade, vitalidade, autoridade, o pai (mapa diurno) |
| Lua | emoções, corpo, necessidades, a mãe (mapa noturno), o público, mudanças |
| Mercúrio | mente, comunicação, estudo, comércio, habilidade |
| Vênus | amor, prazer, beleza, arte, harmonia, a mãe (mapa diurno) |
| Marte | coragem, ação, conflito, desejo, cortes, acidentes |
| Júpiter | crescimento, fé, generosidade, sorte, sabedoria, proteção |
| Saturno | tempo, limites, disciplina, estrutura, peso, maturidade, o pai (mapa noturno) |

Significadores tradicionais do casamento: num mapa de homem, Vênus e a Lua; num mapa de mulher, o Sol e Marte.
Pai e mãe: mapa diurno, pai = Sol, mãe = Vênus; mapa noturno, pai = Saturno, mãe = Lua.

## 4. Aparência pelo Ascendente (descrições clássicas, sempre como tendência)

- **Áries:** porte atlético, traços marcantes, energia. **Touro:** robusto, sereno, olhos e pescoço marcantes.
- **Gêmeos:** esguio, ágil, expressivo, aparência jovem. **Câncer:** rosto arredondado, traços suaves.
- **Leão:** presença, postura imponente, cabelos marcantes. **Virgem:** elegância discreta, traços finos.
- **Libra:** harmonia, beleza delicada, proporção. **Escorpião:** olhar intenso, presença magnética.
- **Sagitário:** porte bom, postura aberta, sorriso fácil. **Capricórnio:** estrutura óssea marcada, sóbrio, envelhece bem.
- **Aquário:** estatura média a alta, estilo original. **Peixes:** olhar sonhador, traços suaves.
Ajuste pelo regente do mapa e por planetas na Casa 1 (Vênus embeleza; Saturno marca os traços; Marte dá vigor; Júpiter arredonda).

## 5. Associações (para "Cores, pedras, metais e dias")

| Planeta | Cores | Pedras (listas variam) | Metal | Dia |
|---|---|---|---|---|
| Sol | dourado, amarelo | citrino, olho-de-tigre | ouro | domingo |
| Lua | branco, prata | pérola, pedra-da-lua | prata | segunda |
| Marte | vermelho | rubi, granada | ferro | terça |
| Mercúrio | amarelo-claro, mesclado | ágata, citrino | mercúrio | quarta |
| Júpiter | azul-royal, roxo | ametista, topázio | estanho | quinta |
| Vênus | verde, rosa | esmeralda, quartzo rosa | cobre | sexta |
| Saturno | preto, cinza, azul-marinho | ônix, azeviche | chumbo | sábado |
Use o regente do mapa, a luz da seita e o planeta mais forte.

## 6. Arcanos (numerologia do tarô, numeração de Marselha)
Arcano de vida = soma dos dígitos da data de nascimento reduzida até 22. Arcano do ano = dígitos do dia e do
mês + dígitos do ano desejado. O JSON já traz os números. Diga que vem da numerologia do tarô, não da astrologia.

---

## 7. Estrutura obrigatória do PDF

**Capa:** título "Mapa Astral de [Nome]", subtítulo "Leitura pela astrologia tradicional", imagem do mapa,
linha "Sol em X · Lua em Y · Ascendente em Z", nota de nascimento (com "estimado" se deduzido) e aviso
curto (método + "astrologia descreve tendências simbólicas…").

Seções (cada uma em página própria; use blocos `pergunta` para as perguntas):

1. **Resumo do mapa** — 4 parágrafos (núcleo, regente, pontos fortes, desafio principal) + `destaque` "Em uma frase".
2. **Os dados do mapa** — casas por signo inteiro; tabela (Ponto, Posição, Casa, Condição tradicional) com
   os 7 planetas, Ascendente, Meio do Céu, Fortuna, Espírito, Nodo Norte; linha de pontos modernos; lista dos aspectos principais.
3. **Identidade e personalidade** — perguntas: qualidades e defeitos (subtítulos "Qualidades" e
   "Defeitos e desafios", 6–7 itens cada, com a justificativa astrológica); como as pessoas a veem; aparência;
   temperamento; planeta mais forte e mais fraco; almuten; emoções, raiva e estresse; maior medo; razão ou
   emoção; o que dá energia e o que esgota.
4. **Propósito e vocação** — propósito (`destaque`); profissões; empreendedor/funcionário/autônomo; estilo
   de trabalho ou liderança; ambiente de trabalho; reconhecimento; como criar um projeto próprio.
5. **Dinheiro** — relação com dinheiro; melhores fontes; investimentos/salário/negócio; melhores anos; por onde escapa.
6. **Amor e relacionamentos** — como são as relações e casamento; onde conhecer alguém; tipo de pessoa;
   o que precisa; erros repetidos; como demonstra e recebe amor; filhos (sem garantir); quando o amor é favorecido.
7. **Família e origens** — pai e mãe (pela seita); herança familiar; irmãos (Casa 3); lar ideal (Casa 4).
8. **Amizades e vida social** — tipo de amigo; em quem confiar; grupos; negócios com amigos.
9. **Saúde e bem-estar (pela tradição)** — aviso em `pequeno`; pontos do corpo; hábitos para o temperamento;
   como lidar com o planeta mais pesado; melhor dia e horário.
10. **Tempo e previsões** — próximos 2 anos mês a mês (subtítulos por ano); tabela das profecções dos
    próximos ~11 anos (Período, Casa do ano, Regente, Tema); firdária atual e tabela de subperíodos;
    melhores meses do ano para cada coisa; Revolução Solar (precisa de hora e cidade exatas); anos passados
    para teste de precisão; próximo ciclo de crescimento; períodos de cautela. Se o usuário contar que a
    pessoa passa por um período difícil, inclua uma subseção explicando esse período no mapa, "A boa
    notícia", "O que ajuda" e, se for o caso, contato de apoio emocional.
11. **Espiritualidade e curiosidades** — lições profundas ("dores cármicas", dizendo que é leitura moderna);
    arcanos; caminho espiritual (Casas 9 e 12); práticas; tabela de cores, pedras, metais e dias; cidades
    (precisa de hora e cidade exatas); figura histórica (só com dados confiáveis); o mapa contado como uma
    história (`destaque`, 3 parágrafos, imagens simbólicas dos planetas principais).
12. **Entendendo o mapa** — seita, dignidade e recepção explicadas com o próprio mapa; diferença entre
    leitura tradicional e moderna (incluindo Placidus x signo inteiro); como ler um mapa passo a passo (7 passos).
- **Nota final** (pode ficar na mesma página da seção 12, usando `"sem_quebra_depois": true` na seção 12) —
  lembrar o que foi estimado e que as escolhas são da pessoa.

## 8. Estilo de escrita
- Frases claras, sem jargão sem explicação. Negrito nos pontos-chave.
- Cada afirmação traz o "porquê" astrológico entre parênteses ou na mesma frase.
- Equilíbrio: para cada desafio, mostre também o recurso do próprio mapa.
- Datas sempre no formato "março de 2027", "maio e outubro de 2027".
- Não repita a mesma informação em várias seções; remeta quando necessário.

## 9. Termos que sempre precisam de explicação

Algumas palavras são entendidas de jeitos diferentes pelo leitor. Sempre que usá-las, explique na
mesma frase (ou na seguinte) **o que significam naquele mapa**, **de onde vêm** e **como aparecem na prática**.

| Termo | O que significa na leitura | De onde costuma vir | Como explicar na prática |
|---|---|---|---|
| **Sensual** | Ligado aos **sentidos**, não "sexual" | Lua ou Vênus em Touro, Vênus angular ou no Ascendente, muitos planetas de terra | Sente o mundo pelo corpo: toque, abraço, conforto, comida boa, perfume, música, natureza, coisas bonitas; demonstra carinho com gestos concretos; precisa de calma para relaxar |
| **Intenso** | Sente e reage com profundidade e força | Escorpião, Marte forte, Plutão (moderno), Casa 8 | Não faz nada pela metade; se envolve de verdade; também pode guardar mágoa |
| **Magnético** | Presença que chama atenção sem esforço | Vênus ou Marte angular, Marte junto a Vênus, Escorpião no Ascendente | As pessoas notam quando chega; desperta curiosidade |
| **Desejo / química / carnal** | Atração física | Contatos de Marte com Vênus (no mapa ou entre dois mapas) | Diga que é **uma parte** da atração e mostre as outras (afeto, admiração, segurança, mente); nunca reduza a pessoa a isso |
| **Frio / distante** | Reservado, contido, não indiferente | Saturno no Ascendente, Capricórnio, Lua em atrito com Saturno | Parece sério à primeira vista, mas sente muito; abre-se com confiança e tempo |
| **Maléfico / benéfico** | Termos técnicos da tradição | Marte e Saturno / Vênus e Júpiter | Maléfico = traz desafio e esforço; benéfico = traz facilidade. Nenhum é "mau" |
| **Queda / exílio** | Planeta enfraquecido no signo | Tabela de dignidades | O tema daquele planeta pede mais esforço ou se expressa de forma menos fácil, não "dá errado" |
| **Cármico** | Lição de vida (leitura moderna) | Nodos, Saturno, Casa 12 | Diga que é uma interpretação moderna e espiritual, não da astrologia tradicional |

Regra geral: se uma palavra puder ser lida com conotação sexual, negativa ou fatalista, **troque por
uma descrição concreta** ou explique o sentido logo em seguida. Em temas de atração e intimidade,
escreva com elegância e sem detalhes explícitos.


## 10. Como chegar a um traço sem errar

Erro típico: afirmar um traço a partir de um único fator. Exemplo real: concluir que alguém "evita
conflito" só por ter Marte em Libra, quando o Sol em Sagitário (franqueza), Marte oposto ao Meio do Céu
(enfrenta autoridades) e o próprio Libra (signo da justiça) indicavam o contrário: alguém que enfrenta
de frente o que considera injusto.

Passo a passo antes de escrever qualquer traço de comportamento:

1. **Liste todos os fatores ligados ao tema.** Para conflito/raiva: Marte (signo, casa, dignidade,
   aspectos), o regente de Marte, planetas na Casa 1, Sol, Lua e Ascendente.
2. **Veja para onde a maioria aponta.** Três ou mais fatores na mesma direção: pode afirmar como tendência.
   Fatores divididos: descreva as duas faces ("pode fazer X em uma situação e Y em outra").
3. **Interprete a dignidade com nuance.** Planeta em exílio ou queda age de forma indireta, irregular ou
   com esforço; não fica fraco nem ausente. Considere o que o signo valoriza (Libra: justiça; Câncer:
   proteção; Capricórnio: resultado; Escorpião: lealdade).
4. **Sol, Lua e Ascendente pesam mais** do que um planeta isolado na descrição da personalidade.
5. **Escreva como tendência**, apresente as duas formas de viver a configuração e evite frases absolutas
   sobre o jeito da pessoa.
6. **Se a hora for estimada**, não baseie traços importantes só em casas ou no Ascendente.

| Configuração | Leitura apressada (evitar) | Leitura completa |
|---|---|---|
| Marte em Libra | "Evita conflito" | Luta por justiça e equilíbrio; pode enfrentar de frente o que é injusto ou hesitar quando não há causa clara |
| Lua em Escorpião (queda) | "Emoções fracas ou frias" | Emoções profundas e reservadas; lealdade forte; dificuldade de esquecer mágoas |
| Vênus em Escorpião/Áries (exílio) | "Dificuldade de amar" | Ama com intensidade e de forma direta; não gosta de relação morna |
| Saturno forte | "Pessoa fria" | Responsável, reservada no início, constrói confiança com o tempo |
| Mercúrio em Peixes (queda) | "Pensa mal" | Pensa por imagens e intuição; menos linear, muito criativo |
