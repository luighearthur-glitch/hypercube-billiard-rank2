# P2: tentativa de prova do caso r = 2 (bilhar no hipercubo com fecho de órbita bidimensional)

Verificação numérica: `p2_lemas.py`, log `p2_lemas.log`, 14 direções, palavras de 4M símbolos, n ≤ 16.

## Enunciado

Sejam ω ∈ ℝ^d_{>0} e x₀ ∈ ℝ^d. Seja V o menor subespaço racional que contém ω, com dim V = 2. Seja L = V ∩ ℤ^d, com base B (matriz 2×d), e seja β_i ∈ ℤ² a i-ésima coluna de B. Defino

  **K = Σ_{i<j} |det(β_i, β_j)|**

(norma ℓ¹ das coordenadas de Plücker de L). A palavra do bilhar de x₀ na direção ω tem complexidade

  **p(n) = K·(n+1) para n ≥ n₀,**

sob uma condição de genericidade (G) sobre x₀, definida no passo 2.

---

## Passo 1. Redução a um fluxo linear em T² cortado por famílias de geodésicas fechadas [teorema; prova completa e elementar]

- **Coordenadas.** Escrevo ω = a₁b₁ + a₂b₂, onde b₁, b₂ são as linhas de B. Como V é o *menor* subespaço racional que contém ω, a razão a₂/a₁ é irracional. Os pontos da órbita são x₀ + Bᵀs, com s ∈ ℝ², e x₀ + Bᵀs ≡ x₀ + Bᵀs′ (mod ℤ^d) ⇔ Bᵀ(s − s′) ∈ ℤ^d ∩ V = L ⇔ s − s′ ∈ ℤ², porque B é base de L. Então o fecho da órbita é o 2-toro T² = ℝ²/ℤ², percorrido pelo fluxo linear s(t) = s₀ + t·a, que tem inclinação irracional (Kronecker).
- **Faces.** A face "x_i ∈ ℤ" corresponde a C_i = {s ∈ T² : β_i·s ≡ −x₀,i (mod 1)}. Isso é uma família de gcd(β_i) geodésicas fechadas paralelas, com β_i ≠ 0 porque ω_i = β_i·a > 0. O fluxo atravessa C_i com taxa β_i·a = ω_i, transversalmente.
- **Palavra.** A palavra do bilhar é a **sequência de cortes** do fluxo linear de direção a em T² em relação à união C = ∪_i C_i, com a letra i para C_i.

## Passo 2. Os "cantos" e a contagem K [teorema; prova completa]

- **Contagem de interseções.** Para i ≠ j com det(β_i, β_j) ≠ 0, o sistema β_i·s ≡ c_i, β_j·s ≡ c_j (mod 1) tem exatamente **|det(β_i, β_j)|** soluções em T². É o índice do subreticulado (β_i, β_j)ᵀℤ² em ℤ², um fato padrão. Se det = 0, as famílias são paralelas e, para x₀ genérico, disjuntas.
- **Conclusão: K = número total de cantos** (pontos de C_i ∩ C_j). Nos 14 casos, a fórmula ‖Plücker‖₁, dividida pelo mdc quando a base dada não é saturada, deu o K observado.
- **Saturação.** Se B gerar só um subreticulado de índice m de V ∩ ℤ^d, o toro ℝ²/ℤ² recobre o verdadeiro m vezes, e as contagens ficam multiplicadas por m. Por isso é preciso **dividir pelo mdc dos menores**. Exemplo: (1, √2, (1+√2)/2) dá menores (4, 2, −2) com mdc 2, logo K = 4, que é o observado.
- **Condição (G) sobre x₀:**
  - (G1) nenhum ponto pertence a três famílias;
  - (G2) não há dois cantos na mesma linha de fluxo, isto é, P − Q ∉ ℝa + ℤ²;
  - (G3) a órbita de x₀ não passa por canto.

  Cada violação é uma condição de codimensão ≥ 1 em x₀, então (G) vale para quase todo x₀. Isso explica o resultado do crítico (B_p2 §3.2): com o invariante c = k·m ≡ 0, dois cantos caem na mesma linha ou coincidem, e o resultado cai de 3(n+1) para 2(n+1).

## Passo 3. Fatores especiais à direita ↔ cantos [lema; esboço com uma lacuna]

**Afirmação.** Para n ≥ n₁, o número de fatores especiais à direita de comprimento n é exatamente K, e cada um tem exatamente 2 extensões.

**Esboço.**
- Fixe um fator u de comprimento n e considere o conjunto dos trechos de trajetória cuja codificação começa por u.
- u é especial à direita ⇔ o próximo corte depois de u **não** é o mesmo para todos esses trechos. Pela continuidade do fluxo, isso só acontece se algum desses trechos termina num canto P ∈ C_i ∩ C_j. Os vizinhos de um lado cortam i antes de j, e os do outro lado cortam j antes de i. Por (G1), há exatamente 2 extensões.
- Cada canto P tem um "passado de comprimento n" bem definido, π_n(P), pela codificação da trajetória para trás a partir de P, que por (G2)–(G3) não atinge outro canto. Portanto π_n(P) é especial à direita.
- Inversamente, todo especial à direita é π_n(P) para algum canto P.
- Cantos distintos estão em trajetórias distintas (G2), e duas trajetórias distintas de um fluxo minimal acabam tendo codificações distintas. Logo existe n₁ tal que os K passados π_n(P) são **dois a dois distintos** para n ≥ n₁.

**Lacuna.** Falta provar com rigor que os conjuntos-cilindro são conexos (intervalos num transversal). Isso é o que garante que "não especial" implica "próxima letra constante". É padrão para codificações de isometrias por partições poligonais, mas não escrevi.

**Verificação numérica (14 de 14 casos):** para n ≥ n₀ − 1, o número de especiais à direita é **exatamente K** e o grau máximo é **2**. Antes disso aparecem especiais de **grau 3**: um trecho curto "vê" dois cantos de uma vez, e isso desaparece depois de n₁. Exemplos:
- (1, √2, 3+5√2) com K = 9: (número, grau) = …, (15, 3), (11, 3), (10, 3), (11, 2), (10, 2), (9, 2), (9, 2), …
- d = 4 com K = 7: …, (9, 3), (7, 2), (7, 2), …

## Passo 4. Do lema a p(n) [parte provada, parte faltando]

- **[provado, dado o passo 3]** Pela identidade de Cassaigne, s(n) := p(n+1) − p(n) = Σ_{u especial à direita} (grau(u) − 1). O passo 3 dá **s(n) = K para n ≥ n₁**, logo **p(n) = K·n + c₀ para n ≥ n₁**, com c₀ constante.
  - Verificado: s(n) = K a partir de n₀ − 1 em todos os 14 casos.
- **[falta] Termo constante c₀ = K.** O argumento dos especiais não fixa c₀. Esboço do caminho:
  - Para n ≥ n₁, contar diretamente as palavras como **células** do transversal cortado pelos pontos {pré-imagens dos cantos até a profundidade n}.
  - Cada canto contribui com n+1 pontos de corte, porque suas duas cópias, em C_i e em C_j, ficam em **posições consecutivas da mesma órbita** do retorno. No caso de Sturm (d=2, K=1), isso dá exatamente as n+1 células da partição de {0, −α, …, −nα}.
  - Isso daria K(n+1). Mas falta provar que células distintas dão palavras distintas para n ≥ n₁ (injetividade). Fiz a calibração pelo caso de Sturm.
  - **Numericamente, c₀ = K em todos os casos testados**: 14 aqui, cerca de 55 do crítico e cerca de 19 meus em P1.
- **Nível:** **[conjectura forte com prova parcial]**. Os passos 1 e 2 são teoremas, o passo 3 é um esboço com uma lacuna padrão, e o termo constante está aberto. **Não etiqueto como [teorema].**

## Passo 5. Por que n₀ cresce com os coeficientes [modelo heurístico, verificado]

- A relação inteira c·ω = 0 (em d = 3) implica que, em qualquer trecho, as contagens de letras N_i satisfazem |Σ c_i N_i| ≤ ‖c‖₁. Isso vale porque c·x(t) é constante ao longo do fluxo módulo o que cada corte acrescenta.
- Uma palavra de comprimento n ≪ ‖c‖₁ **não consegue "perceber" a restrição**: todas as combinações curtas de letras são realizáveis, como numa direção totalmente irracional. Enquanto isso, p(n) segue o polinômio genérico P_{d−1}(n).
- A restrição passa a cortar palavras quando P_{d−1}(n) ultrapassa K(n+1). **Previsão:** n₀ ≈ cruzamento de P_{d−1}(n) com K(n+1).

| caso (K) | 1 | 3 | 3 | 4 | 4 | 4 | 4 | 5 | 6 | 5 | 9 | 7 (d=4) | 9 (d=4) | 9 (d=4) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cruzamento | 1 | 3 | 3 | 4 | 4 | 4 | 4 | 5 | 6 | 5 | 9 | 3 | 4 | 4 |
| n₀ medido | 1 | 3 | 3 | 5 | 5 | 5 | 8 | 6 | 7 | 6 | 12 | 5 | 5 | 6 |

- Em todos os casos, n₀ ≥ cruzamento, com folga entre 0 e 4. A folga corresponde à fase em que ainda há especiais de grau 3 (passo 3).
- Como em d = 3 temos K = ‖c‖₁, isso dá **n₀ ≈ ‖c‖₁ − 1**.
- Essa é a forma combinatória do "quase-fechamento" do debate: **uma relação de altura h só é visível em palavras de comprimento ≳ h.**

## Passo 6. Consequência para a discrepância com Barro–Bédaride–Cassaigne

Para θ₀ = (1/2, 1/φ, 1/φ²), temos c = (2, −1, −1) e K = 4. Os passos 1 a 4 preveem **4n + c₀** com início genérico, e numericamente c₀ = 4. Isso concorda com o contador do crítico (4n+4) e **não** com o 4n − 1 do artigo.
- O passo 4 ("s(n) = K") já basta para mostrar que a inclinação é 4, como nas duas fórmulas.
- **A divergência está só no termo constante**, que é exatamente a parte que eu não provei. Isso localiza o ponto a conferir no artigo: a contagem de células, ou a convenção de ℒ_m contra ℒ′_m.

## Passo 7 (rodada seguinte). O termo constante por contagem direta de cortes

Teste: `p2_celulas.py`, log `p2_celulas.log`.

**Não é preciso usar Euler em T².** Basta uma contagem unidimensional sobre as curvas-face.

### 7.1 Formulação
- Toda palavra de comprimento n do bilhar é w_n(x) para algum x ∈ C = ∪C_i: a letra da curva onde x está, seguida das n−1 próximas.
- O fluxo é minimal, então os pontos de cruzamento de uma órbita genérica são densos em C. Por isso p(n) = #{w_n(x) : x ∈ C ∖ (conjunto enumerável)}.

### 7.2 Lema dos cortes [teorema, dada a condição (G); prova completa]
**Enunciado.** w_n é localmente constante em C fora de um conjunto finito D_n, e **|D_n| = K(n+1)** para n ≥ 2.

**Prova.**
- A ordem dos cruzamentos só muda quando a trajetória passa por um canto. Fora disso, os instantes de cruzamento variam continuamente e não se cruzam.
- Fixe um canto P ∈ C_i ∩ C_j. Na trajetória de P, a sequência de cruzamentos é …, z₋₂, z₋₁, [P em C_i, P em C_j], z₁, ….
- Um ponto x dessa trajetória é descontinuidade de w_n se e só se o par (i, j) do canto cai, ao menos em parte, dentro da janela de posições 0 … n−1. Isso acontece:
  - **para x = P visto em C_i:** os dois lados veem "i j…" contra "i …";
  - **para x = P visto em C_j:** os dois lados veem "j i…" contra "j …";
  - **para x = z₋m com 1 ≤ m ≤ n−1:** na posição m, um lado tem i e o outro tem j.
- Os pontos depois do canto (z_m, m ≥ 1) não são descontinuidades.
- Total por canto: **2 + (n−1) = n+1**. Por (G2) e (G3), os pontos de cantos diferentes não coincidem. Logo |D_n| = K(n+1).

**Consequência.** Para n ≥ n_c, quando toda componente circular de C contém ao menos um ponto de D_n, o número de arcos é exatamente K(n+1). Daí **p(n) ≤ K(n+1)** [teorema].

### 7.3 Coincidências e(n) := K(n+1) − p(n) ≥ 0
- **[provado]** Se e(n₀) = 0 e s(n) = K para n ≥ n₀ (passo 3), então e(n) = 0 para todo n ≥ n₀, isto é, p(n) = K(n+1).
- **[falta, lema de propagação ou separação]**
  - (a) Provar que **e(n) chega a 0**. Isso equivale à injetividade de arco para palavra, ou seja, à conexidade dos cilindros.
  - Esboço: se e(n) ≥ 1 para todo n, a compacidade dá dois pontos distintos x ≠ x′ de C, possivelmente com limites laterais, que têm a mesma codificação futura infinita.
  - Codificações iguais implicam contagens de cruzamento N_i iguais em cada índice. Isso força β_i·(x′ − x) ≡ τ·ω_i para todo i, o que coloca x′ na mesma trajetória de x. Então a codificação seria periódica, o que é absurdo, porque s(n) = K ≥ 1 implica não periodicidade.
  - O caso delicado é x = x′ com arcos encolhendo de lados opostos. Não escrevi esse caso.
- **Verificação numérica:**

| caso | K | cortes = K(n+1) a partir de | e(n) | n₀ (e = 0) |
|---|---|---|---|---|
| Sturm (1, √2) | 1 | n = 3 | 0 | 3 (o contador de células com n=1–2 é degenerado) |
| (1, √2, 2√2) | 3 | n = 3 | 1, 0 | 3 |
| (1, √2, 1+3√2) | 5 | n = 4 | 5, 6, 4, 1, **0** | 6 |
| (1, √2, 3+5√2) | 9 | n = 9 | 13, 17, 19, 19, 16, 13, 7, 5, 3, 1, **0** | **12** |
| d=4, (1, √2, 1+√2, 1+2√2) | 7 | n = 3 | 6, 5, 3, **0** | 5 |

- O número de cortes é **exatamente K(n+1)**, e as palavras distintas coincidem com p(n) da palavra longa em todos os casos.
- **e(n) é não crescente e chega a 0 exatamente no n₀ medido em P1/P2.**

### 7.4 Leitura de n₀ (agora com mecanismo)
- Antes de n₀, arcos diferentes, quase sempre em **componentes circulares diferentes da mesma família de faces**, têm a mesma palavra. Isso dá e(n) > 0 e p(n) < K(n+1). As palavras curtas ainda não distinguem em qual dos círculos de C_i o ponto está.
- O número desses círculos e as distâncias entre eles crescem com os coeficientes: C_i tem gcd(β_i) componentes, e a separação entre eles exige percorrer cerca de ‖c‖₁ cruzamentos.
- Por isso n₀ cresce com a altura da relação.
- **[modelo verificado]**

### 7.5 Onde Barro–Bédaride–Cassaigne poderiam divergir (hipóteses, não afirmações)
Para θ₀ temos K = 4. A contagem acima dá 4(n+1), com 2 pontos por canto vindos das suas duas cópias (em C_i e em C_j) e mais n−1 pontos da trajetória para trás. O valor 4n − 1 equivale a K(n+1) − 5. Três candidatos:
- (i) contar só as palavras que **começam na face X = 0** (cortes só em C_a);
- (ii) contar cada canto com n pontos em vez de n+1, esquecendo uma das duas cópias, e depois ajustar a constante;
- (iii) tratar o transversal como um intervalo, e não como um círculo, ao contar células.

Nenhuma dessas hipóteses foi conferida no texto do artigo. Fica para o crítico ou para os autores.

## O que falta para uma prova completa (atualizado)

1. ~~Termo constante~~: **reduzido** ao lema de que e(n) chega a 0, isto é, à injetividade ou conexidade dos cilindros. O lema dos cortes (|D_n| = K(n+1)) está **provado**.
2. O caso x = x′ do lema de separação.
3. Um limite explícito para n₀ em termos das alturas de B.

**Nível atual:**
- [teorema] passos 1 e 2, lema dos cortes, p(n) ≤ K(n+1);
- [teorema condicional] p(n) = K(n+1) para n ≥ n₀, **assumindo** que e(n) chega a 0;
- [verificado numericamente] que e(n) chega a 0, em todos os casos testados.

## Passo 8. Fechamentos desta rodada

- **Teste das convenções de BBC** (`p3_bbc.py`, log `p3_bbc.log`): **nenhuma convenção dá 4n − 1.**
  - Para n = 8…20 e dois inícios: p(n) = 4n + 4; fatores da cauda: 4n + 4; p(n−1) = 4n; p(n+1) = 4n + 8.
  - Palavras que começam ou terminam com a: ≈ 1,3n, irregular. Projeção sem a: n + 1.
  - As contagens (ii) "uma cópia por canto" e (iii) "intervalo em vez de círculo" dão 4n e 4n + c.
  - A hipótese de **erro no enunciado de BBC** fica mais forte.
- **Lema e(n) → 0: argumento fechado** (ver `nota_bilhar.md` §3, Lemas 2 e 3).
  - **Separação:** dois raios com o mesmo itinerário de hiperplanos e diferença ε ∉ ℝω. Existe um par i, j com det ≠ 0; o reticulado afim de pontos de aresta na semifaixa tem covolume finito, então algum ponto cai dentro dela, e a ordem de cruzamento se inverte. Contradição.
  - **Caso x = x′:** argumento da "posição mínima alterada". Dois cortes de mesma profundidade k dentro de um intervalo que encolhe são levados por T^k, de forma isométrica, a dois cantos distintos a distância menor que |G_n|. Contradição.
  - **Nível:** prova escrita, **não revisada por terceiros**. O ponto delicado é o Lema 3(b).
  - Com isso, o teorema p(n) = K(n+1) para n ≥ n₀, x₀ genérico e posto 2, fica **[teorema, prova completa ainda não revisada]**. Já não depende do passo 3, porque o Lema 1 e o Lema 3 bastam.
- **Anomalia (1, √2, √3, √5)** confirmada em 4 inícios (349/348, 505/503). Ver `nota_bilhar.md` §6.
- **Nota limpa** em `nota_bilhar.md`.

## Passo 9. Anomalia (1,√2,√3,√5): literatura e teste exato proposto

**Literatura (o que consegui ler).**
- O enunciado original de Bédaride, *Discrete Math.* 309 (2009), não está no arXiv. A versão de conferência e os slides (irisa.fr) respondem 403. O PDF de Baryshnikov, *CMP* 174 (1995), é digitalizado, sem texto extraível.
- O seminário de Grenoble (numdam TSG 2006–07) não pôde ser decodificado com as ferramentas deste PC.
- O que se pode afirmar com fonte:
  - **BBC 2026** ([arXiv 2602.06408](https://arxiv.org/html/2602.06408)) diz: "There was a mistake in the first paper in the hypothesis on the direction" (sobre AMST) e que a hipótese correta é "more restrictive than being minimal". Diz também que, para θ minimal que falha essa hipótese, p(n,θ) ~ C_θ n² com 0 < C_θ < 1.
  - **Bédaride–Berthé–Julien 2025** ([arXiv 2502.18211](https://arxiv.org/html/2502.18211)) não reenuncia a fórmula. Só cita [AMST94, Bar95, Bé03, Bed09].
  - A reformulação (|) ("inversos três a três ℚ-independentes") vem do crítico, via Vivion. Não consegui confirmar o texto exato de Bed09.
- **Conclusão da literatura: inconclusiva** sobre a hipótese exata.

**Teste exato proposto e já escrito** (`p4_cilindros_exatos.py`): ele **não gera palavra longa**.
- Cada palavra w de comprimento n é um politopo de pontos iniciais na face da primeira letra, definido por desigualdades lineares (ordem dos instantes de cruzamento).
- w existe com medida > 0 ⇔ o raio de Chebyshev do politopo é > 0. Isso é um programa linear com scipy/HiGHS.
- O script também reporta o **menor raio**, que é a medida da célula mais fina. Isso responde diretamente à hipótese de subamostragem.
- Validado em (1, √2, √3), d = 3: dá 3, 7, 13, como deve. Custo estimado em d = 4 até n = 8: menos de 3000 programas lineares pequenos, menos de 10 s e menos de 50 MB.
- **Ainda NÃO rodado em d = 4**, aguardando o PC ficar livre.

**Previsão registrada antes de rodar (27/11/2026):**
- p_exato(7) = **358** e p_exato(8) = **529**, isto é, Baryshnikov vale.
- Menor raio de Chebyshev em n = 7–8 da ordem de **10⁻⁵ a 10⁻⁴**, ligado à quase-relação −1/√2 + 2/√3 − 1/√5 ≈ 0,0004.
- Se isso se confirmar: **subamostragem perto de uma exceção** (explicação do crítico). Não há contraexemplo.
- **Refutação:** p_exato(7) = 349. Nesse caso a hipótese (|) não bastaria, ou seria um contraexemplo.

### Resultado do teste exato (p4b_exato.py, log p4b_exato.log)

**Método:** p(n) por programa linear sobre os politopos-cilindro, restritos ao subtoro da órbita quando há relação inteira. Não envolve amostragem.

**Nenhum politopo ambíguo:** 0 com raio entre 0 e 10⁻⁹. Todos os raios positivos são ≥ 10⁻⁴.

| direção | p_exato(n) | raio mínimo | leitura |
|---|---|---|---|
| (1, √2, √3, √5) | 13, 34, 73, 136, 229, **358, 529** (n = 2…8) | **1,02·10⁻⁴** em n = 7–8 | **Baryshnikov vale.** Os 349 e 505 eram **subamostragem**: a célula mais fina tem raio ~10⁻⁴ num 3-toro, o que dá frequência ~10⁻⁸ a 10⁻⁷. A previsão registrada (358/529, raio 10⁻⁵–10⁻⁴) foi **confirmada**. Não é contraexemplo |
| (1, √2, π, e) | 358, 529 | 2·10⁻³ | controle genérico |
| (1, √2, √3, √2+√3), restrita a k·x ≡ c(X0) | 13, 33, 63, 93, 129, 170, 218 | 1,1·10⁻³ | **idêntica** à contagem da palavra longa com início X0 |
| **θ₀ de BBC**, início (0; 0,1234567; 0,7777777) | 7, 12, 18, **24, 28, 32, 36, …, 64** (n = 2…15) | ≥ 3,8·10⁻³ | **4n + 4 desde n = 5** |
| θ₀, início (0; 0,3141592; 0,2718281) | 6, 9, 14, 19, 25, 31, **36, 40, …, 64** | 8,7·10⁻³ | **4n + 4 desde n = 8** |

**Conclusão:** o cálculo exato, independente de amostragem, dá **p(n) = 4n + 4** para θ₀ com início genérico, e não 4n − 1. É a verificação mais forte disponível de que o enunciado de BBC (Teor. 2) tem uma inconsistência, ou usa uma convenção que não está no texto.
