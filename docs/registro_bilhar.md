# Registro: complexidade do bilhar no hipercubo com fecho de órbita bidimensional

**Status: REGISTRADO E PAUSADO em 27/11/2026, por decisão do usuário.**

Todo o conteúdo foi produzido numa sessão de debate assistida por IA, com proponente e crítico independentes, e não teve revisão humana especializada.

## 1. Enunciado

Seja ω ∈ ℝ^d_{>0} e seja x₀ ∈ ℝ^d. A palavra u(ω, x₀) registra, em ordem temporal, a família (letra i ∈ {1, …, d}) do hiperplano {x_i ∈ ℤ} atravessado pela semirreta x₀ + ℝ₊ω. Isso é o bilhar no cubo com faces opostas identificadas. p(n) é o número de fatores de comprimento n de u.

- V é o menor subespaço racional que contém ω. Suponho **dim V = 2** ("posto 2").
- B ∈ ℤ^{2×d} é uma base de V ∩ ℤ^d (reticulado **saturado**), e β_i é a i-ésima coluna de B.
- Defino **K := Σ_{i<j} |det(β_i, β_j)|**, a norma ℓ¹ das coordenadas de Plücker. Se uma base B′ não é saturada, K = Σ|menores de B′| / mdc(menores).
- Para d = 3 e k primitivo com k·ω = 0, isso dá K = ‖k‖₁.

**Afirmação.** Sob (G) abaixo, existe n₀ tal que **p(n) = K·(n+1) para todo n ≥ n₀**.

**(G), genericidade do início**, uma condição de medida total em x₀. No 2-toro T² = ℝ²/ℤ² que parametriza o fecho da órbita, as faces são famílias de geodésicas C_i = {β_i·s ≡ −x₀,i}. Exijo:
- (G1) nenhum ponto pertence a três famílias C_i;
- (G2) não há dois "cantos" (pontos de C_i ∩ C_j) na mesma linha de fluxo;
- (G3) a órbita de x₀ não passa por canto.

Em d = 3, o conjunto excluído é descrito pelo invariante c = k·x₀ mod 1. Exemplo: para k = (0, 2, −1) e c ≡ 0, mede-se p(n) = 2(n+1), e não 3(n+1).

**Hipóteses sobre os inversos 1/ω_i.**
- No posto 2 com (G), nenhuma condição adicional se mostrou necessária nos testes.
- No caso totalmente irracional, d = 4, há uma hipótese sobre os inversos. Pela reformulação de Vivion (via o crítico) de Bédaride, *Discrete Math.* 309 (2009), ela diz que os inversos são ℚ-independentes três a três. O texto original **não foi lido**.
- Uma quase-violação dessa hipótese produz células muito finas. Exemplo: (1, √2, √3, √5), com −1/√2 + 2/√3 − 1/√5 ≈ 4·10⁻⁴, tem célula de raio 1,02·10⁻⁴. Isso faz a contagem por amostragem errar (349 contra 358), mas o cálculo exato confirma a fórmula.

**Relação com a literatura.**
- Morse–Hedlund (d=2: p = n+1, K = 1).
- Bédaride, *TCS* 385 (2007), Teor. 3.1 e Cor. 3.5: para d = 3, posto 2, p(n) é linear e depende só do plano. **A constante não é dada.**
- Barro–Bédaride–Cassaigne, arXiv 2602.06408: dá a constante para θ₀ e diverge daqui (§5).
- **O valor K = ‖Plücker‖₁ para d qualquer parece novo.** Isso é "até onde lemos".

## 2. Casos verificados

| fonte | método | casos | resultado |
|---|---|---|---|
| Proponente, P1/P1b | contagem em palavras de 4M e 8M símbolos, n ≤ 16 | 19 (d = 2, 3, 4; K = 1, 3, 4, 5, 6, 7, 9), com **9 previsões registradas antes** | todos K(n+1) desde n₀ |
| Crítico, B_p1, B_p2 | contador independente, n até 60 | ~55 (d = 3; d = 4 com K = 6, 7, 7, 9, 9, 13) | todos K(n+1) assintoticamente |
| Proponente, P2 | fatores especiais à direita | 14 | exatamente K especiais de grau 2 para n ≥ n₀ − 1 |
| Proponente, P2c | pontos de corte nas curvas-face | 5 | cortes = K(n+1); coincidências e(n) ↓ 0 exatamente em n₀ |
| Proponente, P4 | **exato**: programa linear de Chebyshev nos politopos-cilindro, restritos ao subtoro | θ₀ (2 inícios), d = 4 de controle | θ₀: **4n+4** desde n = 5 e n = 8, até n = 15; 0 politopos ambíguos |
| Mediador | `meu_check_bbc.py`, independente, 1,5M símbolos | θ₀ | 24, 28, …, 64 para n = 5…15, ocorrência mínima 2656 |

**n₀ cresce com a altura da relação.** Por exemplo, (3, 5, −1) tem n₀ = 12, e (3, 2, −2) tem 20 < n₀ ≤ 30. Empiricamente, n₀ ≳ ponto de cruzamento entre P_{d−1}(n) e K(n+1), com folga de 0 a 4.

## 3. Prova: o que está provado e o que falta

1. **Redução a T² [elementar, completa].** ω = Bᵀa com a₂/a₁ ∉ ℚ. O fecho da órbita é T² com fluxo linear, e as faces são C_i.
2. **Número de cantos = K [completa].** |C_i ∩ C_j| = |det(β_i, β_j)|.
3. **Lema dos cortes [completo, dado (G)].** Cada canto gera n+1 descontinuidades de w_n: 2 nas suas cópias em C_i e C_j, e n−1 na trajetória para trás. Logo |D_n| = K(n+1) e p(n) ≤ K(n+1) para n grande.
4. **Lema de separação [escrito].** Duas codificações infinitas iguais implicam a mesma linha de fluxo. Argumento: o reticulado afim de pontos de aresta numa semifaixa e a troca de ordem de cruzamento.
5. **Injetividade eventual, Lema 3 [escrito].** Caso (a), x ≠ x′, sai por compacidade e separação. Caso (b), x = x′, sai pelo argumento da "posição mínima alterada" e da isometria transversal de T^k.

**Honestidade.** Os itens 4 e 5, o "passo 8", foram **escritos por IA e não revisados**. **O sublema mais frágil é o Lema 3(b).** Ele supõe que:
- cada corte altera só as posições m e m+1 (por G1);
- dois cortes que restauram a menor posição alterada têm necessariamente a mesma profundidade;
- T^k é contínuo e isométrico no subintervalo entre eles.

Qualquer falha numa dessas três suposições quebra a prova do termo constante.

**Não há cota explícita para n₀.** O posto 3 (d = 4) fica **em aberto**: o termo líder K·n² confere, mas o termo de ordem menor depende do início.

## 4. A discrepância 4n + 4 contra 4n − 1 (θ₀ = (1/2, 1/φ, 1/φ²))

**Convenção usada, a mesma do artigo, segundo a leitura do crítico (Def. 1 e 2 do HTML):**
- 3 letras: a para os planos X = n, b para Y = n, c para Z = n; faces opostas recebem a mesma letra;
- semirreta **unilateral** m + ℝ₊θ;
- ponto inicial m = (0; 0,1234567; 0,7777777) na face X = 0, genérico;
- p(n) = número de fatores de **comprimento n**.

Frequências medidas: a 0,3333, b 0,4120, c 0,2546.

**Relação inteira:** 2θ₁ − θ₂ − θ₃ = 0, logo k = (2, −1, −1) e K = 4.

**Resultados:**
- 4n + 4 de n = 7 a n = 60 por contagem (três inícios);
- **exato por programa linear** de n = 5 a n = 15;
- checagem independente do mediador.

O artigo prevê 4n − 1, que daria 31 em n = 8. Os casos especiais do mesmo artigo (2n + 3 e 2n + 8) saem exatos com o mesmo contador. Nenhuma convenção alternativa testada (só palavras iniciadas por a, cauda, n ± 1, projeção) dá 4n − 1.

**As 36 palavras de comprimento 8** (cada uma com ≥ 19 422 ocorrências em 2·10⁶ símbolos):

ababcbac abacbbac abbacbab abbacbac abcababc abcabacb abcabbac abcabcab abcbacba acbabcab acbacbab acbbacba babcabab babcabac babcabba babcabca babcbacb bacbabca bacbacba bacbbacb bbacbabc bbacbacb bcababcb bcabacbb bcabbacb bcabcabb bcbacbab cababcba cabacbba cabbacba cabcabba cbabcaba cbabcabb cbabcabc cbacbabc cbbacbab

## 5. Rascunho de e-mail

**RASCUNHO, NÃO ENVIAR. O usuário decide se, quando e a quem enviar.**

> Subject: Question about the complexity formula for θ₀ in arXiv:2602.06408
>
> Dear Professors Barro, Bédaride and Cassaigne,
>
> We have been reading your preprint "Language of a non-minimal billiard trajectory inside a cube" (arXiv:2602.06408) with great interest, and we would be grateful for a clarification, as we may well be misunderstanding a convention.
>
> For the direction θ₀ = (1/2, 1/φ, 1/φ²) and a generic starting point m = (0, y, z) on the face X = 0, we read the main theorem as giving p(n) = 4n − 1. Using three letters (opposite faces identified), the one-sided trajectory m + ℝ₊θ₀, and counting factors of length n, we instead obtain p(n) = 4n + 4. We get this (i) by counting factors in long trajectories (up to n = 60, several starting points), and (ii) by an exact computation that tests non-emptiness of each cylinder polytope by linear programming (n = 5 to 15). For example, at n = 8 we find 36 distinct factors, each occurring at least about 19 000 times in 2·10⁶ symbols; the list is attached. With the same code, we do reproduce your special cases 2n + 3 (m = (0, 1/2, 1/2)) and 2n + 8 (m = (0, 0, 2 − φ)).
>
> Could the difference come from a convention we have missed (for instance in the definition of ℒ_m or ℒ′_m, or in how the starting point is treated)? We would very much appreciate any indication.
>
> In case it is of interest, this computation came out of a broader (and so far only machine-checked) statement, which we would also be glad to hear your opinion on. Consider an irrational linear flow on a 2-torus cut by finitely many closed geodesics, with face labels per edge. Under a general-position hypothesis, plus a condition on the labels at each multiple point, we find p(n) = Σ_P (n + μ_P − 1) for large n, summed over the meeting points P of the labelled torus, where μ_P is the number of curves through P. For the cube with a 2-dimensional orbit closure this reduces to p(n) = K(n+1), with K the ℓ¹-norm of the Plücker coordinates of V ∩ ℤ^d. For θ₀, K = 4, which gives 4n + 4. For rational tiling polygons it recovers Hubert's directional complexities, e.g. 3(n+2) for the equilateral triangle and 6(n+2) for the 30-60-90 triangle. It also covers right prisms with a 2-dimensional orbit closure. The separation step relies on Galperin–Krüger–Troubetzkoy (1995). We are aware that, as non-specialists, we may have misunderstood something, and θ₀ is exactly where our statement and your theorem appear to disagree. A write-up and the scripts are available at https://github.com/luighearthur-glitch/hypercube-billiard-rank2.
>
> Thank you very much for your time.
>
> Best regards,
> [NOME]
> [CONTATO]

(Antes de enviar: o usuário ou a sessão explicadora preenche [NOME], [CONTATO] e https://github.com/luighearthur-glitch/hypercube-billiard-rank2, anexa a lista de palavras de n = 8 e confere o texto. Atualizado em 27/11 para refletir o Teorema U (teorema_U.md v1.1).)

---

O bilhar fica pausado a partir deste registro.
