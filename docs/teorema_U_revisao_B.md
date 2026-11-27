# Fase 4: agente B (crítico e revisor). Contador único, 4 casos novos e revisão de fase4_A.md

## (1) Contador único: `fase4_contador.py`
- **Objeto abstrato:** fluxo s(t) = s₀ + t·a em ℝ²; famílias de retas {β_f·s + c_f ∈ ℤ}, com β_f inteiro; rótulo lab(f, k, s) **no ponto** de cruzamento (pode variar ao longo da reta). Previsão: D·Σ_P(n + μ_P − 1) no toro base, com D = o índice do reticulado de períodos dos rótulos, calculado pelo código.
- **Adaptadores:**
  - cubo: β_f = coluna f de B; rótulo = f;
  - prisma: rótulos de face por coloração de vértices;
  - polígonos: quadrado, equilátero e 45-45-90 por paridade ou coloração; **30-60-90** por tipos de vértice (rede, centro, ponto médio), em que o lado recebe o tipo ausente.
- **Contagem:** "nuvem" de pontos do toro de recobrimento, ou órbita a partir de s₀ com hash duplo e ocorrência mínima.
- **Validação (calibração):** cubo 3n+3; A1 18n+24; B1 12n+16 (n₀ = 17); quadrado 4(n+1); equilátero 3(n+2); 45-45-90 4(n+2) (n₀ = 12). **Todos ✔.** O 30-60-90 com a = (1, √2) foi visto durante a validação e por isso virou calibração. Está em transição até n = 20 e chega a 6n+12 em n = 20.

**Casos novos**, registrados às **06:59:17** em `fase4_previsoes.md` e contados por órbita de 3M (`fase4_conta.log`):

| caso | previsto D·Σ | medido (órbita) | n₀ | ocorrência mínima | perfil da F5_regra |
|---|---|---|---|---|---|
| Q1, cubo B = [(1,0,3),(0,1,−1)], a = (1, √6) | 5n+5 | **5n+5** | 7 | 1867 | — |
| Q2, prisma RT, a = (1, √6) | 12n+16 | **12n+16** | 5 | 1292 | **idêntico** (5, 18, 36, 60, 76, …) |
| Q3, polígono 30-60-90, a = (1, √5) | 6n+12 = 6(n+2) (Hubert/CHT) | **6n+12** | 10 | 5177 | — |
| Q4, sorteado (semente 4242 → RT, c = (2, 1), m = 3, x₀ sorteado) | 36n+44 | **36n+44** | 8 | 740 | **idêntico** (5, 20, 52, 104, 164, …) |

**4/4 confirmados com o mesmo contador.** No polígono, o resultado coincide com o valor publicado de Hubert; no prisma com início sorteado, o perfil inteiro coincide com o da F5_regra.

## (2) Revisão de fase4_A.md: tentativa de derrubar cada passo

**R1, FALHA DE ENUNCIADO (grave): "rótulo constante por curva em T′" é falso para prismas e polígonos.** Teste direto no contador:
- **equilátero:** na reta u = 0, os rótulos em v = 0,5; 1,5; 2,5 são **1, 0, 2**;
- **30-60-90:** na reta u−v = 0, em t = 0,1; 0,25 | 0,4; 0,6 os rótulos são **2, 2 | 0, 0**. Mudam no centro, porque a hipotenusa vira cateto curto.

No ladrilhamento por reflexão, o rótulo é por **aresta** (o segmento entre vértices), não por reta. Passar ao recobrimento T′ torna os rótulos **periódicos**, não **constantes ao longo da curva**. Consequências:
- o §4 ("no recobrimento T′ eles ficam constantes") está errado;
- o Teorema U, como está escrito, **não contém** prismas nem polígonos como casos particulares;
- o Lema 1M precisa de rótulos **dependentes do lado**: na cópia P^{σ_r}, a própria letra difere de um lado e do outro de P ao longo da curva σ_r;
- a hipótese (H_lab) deve ser reescrita como ℓ⁺(σ₁) ≠ ℓ⁻(σ_μ) (rótulos de saída e de entrada no bloco). O próprio A usou essa forma no F3.

O resultado **numérico** sobrevive (Q2, Q3, Q4 e os 17 prismas). O que cai é a **redução formal** que o texto afirma.

**R2, o Lema 1M (contagem) está correto, e eu o aceito.** |D_n| = Σ(μ + n − 1): são μ cópias de profundidade 0 mais as profundidades 1…n−1. A genuinidade (ii) também está certa: se |A| > |B| e A·z = B·z, então A = BC e C·z = z, logo z = C^∞ é periódica. Com rótulos dependentes do lado, a prova da genuinidade das cópias fica **mais fácil**, não mais difícil, porque a primeira letra já pode diferir. Mas é preciso reescrevê-la.

**R3, (G2′) precisa de quantificador.** Para prismas e cubo, os pontos múltiplos dependem de x₀ (via c = F·x₀). Dois deles na mesma linha de fluxo é uma condição de **medida zero em x₀**, mas não é vazia. O teorema deve dizer "para quase todo x₀". Nos polígonos (c = 0), os pontos são racionais, a inclinação é irracional e (G2′) vale **sempre**. Isso está correto, mas deve ser dito.

**R4, Lema 3M, Passo 4, com μ ≥ 3:** "a posição mínima alterada k só é mudada pelos cortes de profundidade k−1". Isso vale **só porque** (H_lab) garante que todo corte de profundidade d altera a posição d+1. Com rótulos dependentes do lado (R1), (H_lab) deve valer na forma ℓ⁺/ℓ⁻. Do contrário, um corte de profundidade k−2 com bloco ℓ⁺(σ₁) = ℓ⁻(σ_μ) altera **primeiro** a posição k (e não k−1), e a minimalidade deixa de excluí-lo. **Lacuna real para os prismas,** até (H_lab) ser verificado na forma correta. Proposta: rodar uma checagem automática de (H_lab ±) em todos os pontos dos 17 prismas e de Q2/Q4, com o rótulo de cada aresta adjacente.

**R5, T4 não separa (H_sep) de (H_lab).** O próprio texto mostra ℓσ = abca, com ℓ(σ₁) = ℓ(σ_μ) = a, ou seja, T4 **viola (H_lab)**. A "perda permanente extra de 1" é atribuída a (H_sep), mas pode vir da violação de (H_lab) combinada com um efeito de profundidade 0 não contabilizado. **Para separar as duas hipóteses, falta um exemplo que cumpra (H_lab) e falhe (H_sep).** Sem ele, (H_sep) é uma hipótese sem contraexemplo próprio.

**R6, "Teorema U provado quando os rótulos refinam a direção (cubo com μ qualquer)":** aceito com uma ressalva. No cubo, μ ≥ 3 só aparece quando três famílias de faces se cruzam num ponto do 2-toro, o que é uma violação de (G1) e tem medida zero. O enunciado deve dizer se o caso μ ≥ 3 do cubo foi **testado**. Não vi nenhum caso numérico com μ ≥ 3 no cubo.

**R7, D é "só um fator de contagem":** concordo com o conteúdo, mas pela razão certa (R1). D é o número de pré-imagens de cada ponto múltiplo no toro dos rótulos periódicos, e a fórmula usa Σ sobre esse toro. A palavra por família é um fator letra a letra da palavra por faces. **Isso está correto.**

## Veredito
- **Confirmado [observação forte]:** Σ_P(n + μ_P − 1) no toro dos rótulos periódicos, com o mesmo contador para as três geometrias, em 4/4 casos novos e 9 de calibração.
- **Provado (aceito):** Lema 1M (contagem); genuinidade (ii); Teorema U no caso de **rótulos constantes por curva** (cubo).
- **Não provado ou com erro:**
  - (R1) a redução de prismas e polígonos ao Teorema U exige rótulos dependentes do lado, e o texto afirma o contrário;
  - (R4) o Passo 4 depende de (H_lab ±);
  - (R5) (H_sep) não tem contraexemplo próprio.

**Frase:** se a redução usar rótulos por aresta, isto é, (H_lab ±): ℓ⁺(σ₁) ≠ ℓ⁻(σ_μ) em todo ponto múltiplo, então os Lemas 1M e 3M valem para prismas e polígonos sem (G1). Teste: verificar automaticamente (H_lab ±) em todos os pontos dos 17 prismas, de Q2–Q4 e dos 5 polígonos, e procurar um caso que cumpra (H_lab ±) e tenha coincidência permanente. Cai se algum caso que cumpra (H_lab ±) e (H_cel) tiver p(n) ≠ Σ(n + μ − 1) assintoticamente.

---

## Revisão 2 do §6 de fase4_A.md (agente B, ~07:15)

**R8. O Passo 3′ está correto [aceito].** Cópias do mesmo P continuam pela **mesma** linha de fluxo, então têm o mesmo sufixo z. Há dois casos:
- **Mesmo lado, r < s:** a palavra de P^{σ_s} é um sufixo da de P^{σ_r}, ou seja, C·w = w com w = B·z. Daí w = C^∞ seria periódica, o que é impossível.
- **Lados opostos:** é preciso ter s = μ+1−r e blocos iguais. A última letra exige ℓ⁺σ_μ = ℓ⁻σ₁, o que a segunda condição de (H_ext) proíbe.

Isso fecha a lacuna do T4 (cópias distintas do mesmo P).

**R9. O Passo 4 sob (H_ext) está correto [aceito].** Pela primeira condição, todo corte de profundidade d altera a posição d+1. Então os cortes de profundidade < k−1 (que alteram posições < k) são excluídos pela minimalidade de k, e os de profundidade k−1 alteram k. A ressalva R4 da minha revisão anterior fica **resolvida** com a forma ±.

**R10. (H_ext) automático: aceito para os 14 prismas.** O detector foi validado (3912 violações com catetos fundidos). Nos polígonos, o 30-60-90 só foi verificado pela contagem. Falta rodar o detector nele.

## Literatura: Galperin–Krüger–Troubetzkoy 1995
*Commun. Math. Phys.* 169 (1995) 463–473, doi 10.1007/BF02099308, https://link.springer.com/article/10.1007/BF02099308.

O que o **resumo** diz:
- classifica quando há instabilidade local de órbitas próximas em **polígonos**, em **poliedros** (bilhar no interior) e em fluxos geodésicos em superfícies de poliedros;
- reforça Boldrighini–Keane–Marchetti;
- prova entropia topológica zero para polígonos e poliedros;
- prova que **os bilhares em polígonos são positivamente expansivos nos pontos não periódicos**.

**A expansividade é enunciada só para polígonos.** Para poliedros, o resumo fala em classificar a instabilidade local, não em expansividade. A forma "códigos iguais e não periódicos ⇒ mesma órbita" (Lema 2′) **para polígonos** é a leitura usual de GKT, e Krüger–Nogueira–Troubetzkoy (JMD 2025) a usam assim. **Não li o enunciado original** (só o resumo e o uso posterior). Etiqueta: [literatura, enunciado de memória/secundário].

**Conclusão:** GKT **não** dá diretamente o Lema 2′ para os prismas.

## Prova do Lema 2′ para prismas retos, a partir de GKT (polígonos) [teorema condicional ao enunciado de GKT]
Seja o prisma reto Q × [0,1], com direção ω = (ω_b, ω_z), ω_z ≠ 0 e ω_b de inclinação irracional (vale em todos os nossos casos, porque a = (1, √m)). Suponha que duas órbitas γ e γ′ tenham o **mesmo código infinito** por faces.
1. **Projeção na base:** apagando as letras de topo e fundo, obtém-se o código do bilhar poligonal da projeção na base Q, de velocidade ω_b. Os dois códigos de base coincidem. As projeções são **não periódicas**, porque a inclinação é irracional e Q é um ladrilho racional, então a direção no desdobramento é irracional. **Por GKT, as projeções são a mesma órbita do bilhar em Q:** mesmo ponto e mesma direção, a menos de deslocamento no tempo.
2. **Mesma velocidade vertical:** a frequência assintótica das letras de topo e fundo no código é |ω_z| / (soma das taxas). Códigos iguais dão o mesmo |ω_z|. O sinal fica fixado pela ordem topo/fundo.
3. **Mesma altura inicial:** suponha z′₀ = z₀ + δ com 0 < |δ| < 1. Os tempos de cruzamento vertical se deslocam de −δ/ω_z. A projeção na base é a mesma, então os tempos de cruzamento das faces laterais são os mesmos. Como ω_b é irracional, **alguma** família lateral f tem taxa r_f com r_f/ω_z ∉ ℚ: se ω₁/ω_z for racional, então ω₂/ω_z não é. Os valores {(k − z₀)/ω_z − (j − c_f)/r_f} são **densos** em ℝ, então existe um par (k, j) a distância < |δ|/ω_z de 0. Ali, a ordem entre o k-ésimo cruzamento vertical e o j-ésimo cruzamento lateral **se inverte** entre γ e γ′. A troca é visível, porque as letras verticais (3 e 4) diferem das laterais (0, 1, 2). **Contradição.**
4. Logo γ = γ′ (como órbita). Se uma fosse um deslocamento temporal da outra, o código seria um deslocamento de si mesmo, portanto periódico, o que é impossível.

**Com isso, o Teorema U fica provado para os prismas retos** sob (G0), (G2′), (G3′) e (H_ext), **condicional à exatidão do enunciado de GKT para polígonos** (que eu não li no original). Os polígonos de Hubert ficam provados nas mesmas condições, porque o Lema 2′ é o próprio GKT.

**Pontos frágeis que restam:**
- (a) confirmar o enunciado de GKT no texto (Teorema e hipóteses: "não periódico" no sentido de órbita do bilhar, e se vale para polígonos racionais quaisquer);
- (b) no passo 1, os nossos 2-toros codificam o bilhar **desdobrado** num recobrimento T′. É preciso checar que "mesma órbita do bilhar em Q" implica o mesmo ponto em T′, e não só em Q. Os rótulos por aresta distinguem as D folhas pelo próprio código (Lema 1M′), mas isso deve ser escrito;
- (c) (H_ext) nos polígonos foi verificado só à mão (equilátero) e por contagem (30-60-90).

**Frase:** se GKT dá "códigos iguais e não periódicos ⇒ mesma órbita" para polígonos racionais, então, pela projeção na base mais a densidade dos tempos verticais contra os laterais, o mesmo vale para prismas retos de direção com base irracional, e p(n) = D·Σ_P(n + μ_P − 1) fica provado para prismas sob (H_ext). Teste: ler o Teorema de GKT no original e rodar o detector de (H_ext) nos 5 polígonos. Cai se GKT exigir hipóteses que os nossos polígonos-base não cumprem, ou se algum polígono violar (H_ext).

---

## Fechamento das pendências (agente B, ~07:25)

### (1) Enunciado de Galperin–Krüger–Troubetzkoy
O PDF original no Project Euclid (https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-169/issue-3/Local-instability-of-orbits-in-polygonal-and-polyhedral-billiards/cmp/1104272850.pdf) **não abriu pelo WebFetch** (veio vazio). O Springer redireciona para login. Uso o **resumo**, citado literalmente nos resultados de busca, e a **citação formal** em Bobok–Troubetzkoy (arXiv 1102.4220):

- **Resumo (2D):** "In the two dimensional case we prove that if two points code to the same forward sequence then they are both periodic."
- **Bobok–Troubetzkoy, citando [GKT] Teorema 3.2:** "Let P be a polygon and σ be non-periodic, then the set X(σ) consists of one point."
- **Resumo (3D):** em poliedros, "Nonperiodic symbolic sequences do not necessarily determine a unique billiard trajectory."

**Hipóteses e consequências:**
- **Polígono qualquer** (não precisa ser racional).
- Código **para a frente (unilateral)**: "same forward sequence". **Nossas palavras unilaterais servem.**
- Conclusão: pontos de fase com o mesmo código para a frente são **ambos periódicos**. Logo, código não periódico ⇒ um único ponto.
- **Não vale para poliedros em geral.** Por isso a redução prisma → base (projeção mais densidade) é **necessária**, e não só conveniente.
- **Código não periódico na base:** a órbita de base é não periódica (direção irracional). Se o código fosse periódico com período v, então x e f^{|v|}(x) teriam o mesmo código para a frente e, por GKT, seriam periódicos, o que é uma contradição.

Etiqueta: [literatura]. Enunciado conferido em duas fontes secundárias concordantes; o texto original não foi lido.

### (2) Detector de (H_ext) nos polígonos (`fase4_Hext_pol.py`, log `fase4_Hext_pol.log`)
O detector lê os μ primeiros cruzamentos dos dois lados de cada ponto múltiplo, em todas as folhas do recobrimento, e exige que as primeiras letras sejam diferentes e que as últimas sejam diferentes.

| polígono | a = (1, √2) | a = (1, √5) |
|---|---|---|
| quadrado | 4 pontos, **0** violações | 4, **0** |
| equilátero | 9, **0** | 9, **0** |
| 45-45-90 | 8, **0** | 8, **0** |
| 30-60-90 | 6, **0** | 6, **0** |
| **controle:** 45-45-90 com rótulo único | 8, **8** violações | — |
| **controle:** 45-45-90 com catetos fundidos (sem paridade) | 8, **4** violações | — |

(H_ext) vale nos 4 polígonos, e o detector acusa violações quando os rótulos são fundidos.

### (3) Da órbita na base ao mesmo ponto no recobrimento T′ [teorema, dado GKT]
Seja W o grupo gerado pelas reflexões nas faces, que pavimenta ℝ² ou ℝ³ pelo desdobramento. T_W ⊂ W é o seu subgrupo de translações e Λ′ é o reticulado das translações que preservam os rótulos.
1. **Os rótulos de face são W-invariantes,** porque a reflexão leva cada face em si e preserva o rótulo. Então **T_W ⊆ Λ′**, e T′ = (subtoro)/Λ′ é um **quociente** de (subtoro)/T_W.
2. Um ponto x do desdobramento, com direção fixa ω, dobra-se no ponto de fase do bilhar (fold(x), w_x·ω), onde w_x ∈ W é o elemento que leva a célula de x à mesa. **A direção real do bilhar depende do tipo de célula de x.**
3. Sejam x, x′ ∈ T′ com o mesmo código para a frente. Levante-os a (subtoro)/T_W. O código é Λ′-invariante, então os levantamentos têm o mesmo código. Nos prismas:
   - **a base, por GKT** (código de base não periódico), dá o **mesmo ponto de fase** de base, isto é, a mesma posição e a **mesma direção**;
   - **a vertical, pelo argumento de densidade** (Revisão 2), dá o mesmo z.

   Logo fold(x) = fold(x′) e w_x·ω = w_{x′}·ω.
4. Para ω genérico, com componentes irracionais e não fixo por nenhuma reflexão, o estabilizador de ω na parte linear de W é **trivial**. Então w_x e w_{x′} têm a **mesma parte linear**, e x′ = x + τ com τ ∈ T_W ⊆ Λ′. **Isso dá o mesmo ponto em T′.**
5. Isso também resolve o "caso das células de tipos diferentes" (§6.5 de A). Células de tipos diferentes correspondem a **direções reais diferentes** no bilhar, e GKT proíbe o mesmo código para a frente entre pontos de fase distintos.

### Status final do Teorema U (visão do revisor B)
**p(n) = Σ_{P ∈ T′} (n + μ_P − 1) = D·Σ_{P ∈ T} (n + μ_P − 1) para n ≥ n₀**, sob:
- fluxo linear de direção genérica;
- (G0);
- (G2′) e (G3′) para quase todo início;
- (H_ext).

**Provado:**
- **cubo de posto 2** (Lema 2 por contagem);
- **polígonos** (Lema 2′ = GKT 2D);
- **prismas retos de base pavante e direção com base irracional** (Lema 2′ por GKT na base mais densidade vertical mais o levantamento do item 3).

**Dependências externas:** GKT Teorema 3.2 (citado, não lido no original). As provas de A (Lemas 1M′ e 3M′) foram revisadas por B, não por especialista humano. Etiqueta geral: **[teorema, prova escrita e revisada entre agentes de IA; falta revisão humana e leitura do original de GKT]**.

**Frase:** se GKT Teorema 3.2 vale como citado (polígono qualquer, código para a frente não periódico ⇒ ponto único), então o Teorema U está provado para cubo de posto 2, polígonos pavantes e prismas retos de base irracional sob (H_ext), com (H_ext) verificado em 14 prismas e 4 polígonos. Teste: leitura humana do original de GKT e da cadeia Lema 1M′ → 3M′ → 2′. Cai se GKT exigir hipóteses não cumpridas, ou se aparecer um prisma ou polígono que cumpra (H_ext) e tenha coincidência permanente.
