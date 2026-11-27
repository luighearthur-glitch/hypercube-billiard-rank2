# Complexidade de palavras de bilhar no hipercubo com fecho de órbita bidimensional — versão 2 da prova

*27/11/2026. Reescrita da seção de prova de `nota_bilhar.md`. Este texto foi escrito por uma IA (sessão explicadora) a partir da nota original (escrita por outra IA) e das revisões de três IAs externas. **Nenhuma linha foi revisada por um matemático humano.** O que está marcado como [padrão] é fato conhecido da teoria de fluxos lineares e de codificações, citado sem prova. O que está marcado como [aqui] é demonstrado neste texto. O que não consegui fechar está marcado como [aberto].*

## 0. Resumo em linguagem comum

Uma bola anda em linha reta dentro de uma caixa de d dimensões com faces opostas coladas, e a cada parede atravessada anotamos a letra da parede. Quando as velocidades da bola obedecem a relações inteiras de modo que a trajetória preenche só uma superfície de 2 dimensões (um toro, uma "rosquinha"), afirmamos que o número de trechos distintos de tamanho n no texto anotado é exatamente

  p(n) = K·(n+1)  para n grande,

em que K é o **número de cantos**: pontos da rosquinha onde duas das curvas que representam as paredes se cruzam. K se calcula direto dos coeficientes das relações (norma ℓ¹ das coordenadas de Plücker). A prova tem três partes: (1) contar os pontos onde o texto de tamanho n "muda" ao deslizar o ponto de partida (são K(n+1), um para cada canto e cada profundidade); (2) mostrar que dois pontos de partida em linhas diferentes nunca produzem o mesmo texto infinito; (3) mostrar que, para n grande, dois pedaços vizinhos separados por pontos de mudança nunca voltam a ter o mesmo texto. A parte (3) é a que estava frágil, e é a que foi reescrita.

## 1. Enunciado

**Dados.** ω ∈ ℝ^d_{>0}, x₀ ∈ ℝ^d. A palavra u = u(ω, x₀) ∈ {1, …, d}^ℕ registra, em ordem de tempo, os índices i das famílias de hiperplanos {x_i ∈ ℤ} atravessados pela semirreta x₀ + ℝ₊ω. p(n) é o número de fatores de comprimento n de u.

**Notação.** V é o menor subespaço racional de ℝ^d que contém ω; supomos **dim V = 2**. B ∈ ℤ^{2×d} é uma base do reticulado saturado V ∩ ℤ^d; β_i ∈ ℤ² é a i-ésima coluna de B. Definimos

  **K := Σ_{1≤i<j≤d} |det(β_i, β_j)|.**

K não depende da base (é a norma ℓ¹ das coordenadas de Plücker de V ∩ ℤ^d). Para d = 3 e k ∈ ℤ³ primitivo com k·ω = 0, K = ‖k‖₁.

**Teorema.** Se x₀ satisfaz a condição (G) do §2, existe n₀ tal que p(n) = K·(n+1) para todo n ≥ n₀.

## 2. Redução ao toro e genericidade

**(R) Redução [padrão].** Escreva ω = Bᵀa, a ∈ ℝ². Como V é o menor subespaço racional contendo ω, a₂/a₁ ∉ ℚ. A aplicação s ↦ x₀ + Bᵀs (mod ℤ^d) é uma bijeção de T² = ℝ²/ℤ² sobre o fecho da órbita de x₀ em T^d, porque B é base de V ∩ ℤ^d. A dinâmica vira o fluxo linear φ_t(s) = s + t·a em T², que é **minimal** (toda órbita é densa) por ter inclinação irracional. A face {x_i ∈ ℤ} vira

  C_i = {s ∈ T² : β_i·s ≡ −x₀,i (mod 1)},

união de g_i = mdc(β_i) geodésicas fechadas paralelas, todas **transversais** ao fluxo, porque a taxa de cruzamento é β_i·a = ω_i > 0. A palavra u é a sequência de cortes do fluxo em relação a 𝒞 := ⊔ C_i.

**Convenção sobre 𝒞.** Tratamos 𝒞 como a **união disjunta** das suas circunferências. Um ponto P ∈ C_i ∩ C_j aparece duas vezes em 𝒞: como P^i (na circunferência de C_i) e como P^j (na de C_j). Chamamos P de **canto** e P^i, P^j de **cópias** de P.

**Cantos [aqui].** Para det(β_i, β_j) ≠ 0, o sistema β_i·s ≡ c_i, β_j·s ≡ c_j (mod 1) tem exatamente |det(β_i, β_j)| soluções em T², porque s ↦ (β_i·s, β_j·s) mod 1 é um recobrimento de T² sobre T² de grau |det|. Logo |C_i ∩ C_j| = |det(β_i, β_j)|, e o número total de cantos é K.

**(G) Genericidade de x₀.** Exigimos:
- (G0) se det(β_i, β_j) = 0 (famílias paralelas), então C_i ∩ C_j = ∅;
- (G1) nenhum ponto de T² pertence a três famílias;
- (G2) dois cantos distintos não estão na mesma linha de fluxo;
- (G3) a linha de fluxo de x₀ não passa por canto.

Cada condição exclui um conjunto de medida nula de x₀ (uma condição de codimensão ≥ 1 cada), logo (G) vale para quase todo x₀. Observação: em d = 3 o conjunto excluído por (G2) é descrito pelo invariante c = k·x₀ mod 1; em c ≡ 0 mede-se p(n) = 2(n+1) em vez de 3(n+1) para k = (0, 2, −1). Isto mostra que (G) não é supérflua.

**Mapa de retorno e medida transversal [padrão].** Seja T : 𝒞 → 𝒞 o mapa "próximo cruzamento". Ele está definido e é contínuo fora de um conjunto enumerável (os pontos cujo segmento de fluxo até o próximo cruzamento passa por um canto, e as cópias de cantos). Seja ν a **medida transversal** do fluxo em 𝒞: para um arco J de uma circunferência, ν(J) é o fluxo através de J (a medida de Lebesgue do conjunto das linhas de fluxo que atravessam J num intervalo de tempo unitário). O fluxo linear preserva área; portanto, se T^m é contínuo num arco aberto I, então T^m(I) é um arco e **ν(T^m(I)) = ν(I)**. Além disso, como o fluxo é minimal, a órbita de T de qualquer ponto é densa em 𝒞: ela visita toda circunferência infinitas vezes.

**Linguagem [padrão].** Para x ∈ 𝒞 fora dos pontos de descontinuidade, seja w_n(x) ∈ {1, …, d}^n a letra da circunferência de x seguida das letras dos n−1 cruzamentos seguintes. Por (G3), os cruzamentos da linha de x₀ nunca são pontos de descontinuidade (ver Lema 1), e pela minimalidade a órbita de x₀ visita todo arco aberto de 𝒞. Logo o conjunto dos fatores de comprimento n de u é exatamente {w_n(x) : x fora das descontinuidades}, e **p(n) é o número de palavras distintas que w_n assume.**

## 3. Lema 1: os pontos de corte e o que cada um altera

Fixe um canto P ∈ C_i ∩ C_j. Na linha de fluxo de P, os cruzamentos de 𝒞 são, em ordem de tempo,

  …, z₋₂, z₋₁, [P, onde C_i e C_j são cruzadas ao mesmo tempo], z₁, z₂, …

Chamamos z₋m(P) (m ≥ 1) de **ponto de profundidade m** do canto P, e as cópias P^i, P^j de **pontos de profundidade 0**. Por (G2) e (G3), pontos de cantos distintos são distintos e nenhum deles está na linha de x₀.

**Lema 1 [aqui].** Para n ≥ 2, w_n é localmente constante em 𝒞 fora do conjunto finito

  D_n := ⋃_P ( {P^i, P^j} ∪ {z₋m(P) : 1 ≤ m ≤ n−1} ),

que tem exatamente **K(n+1)** pontos. Mais precisamente, ao atravessar um ponto de D_n ao longo da sua circunferência, w_n muda assim:
- **(a) profundidade m ≥ 1:** as letras nas posições m+1 e m+2 trocam de lugar (de "i j" para "j i" ou o inverso); as demais posições não mudam. Se m = n−1, só a posição n muda. A **primeira posição alterada** é m+1.
- **(b) profundidade 0, cópia P^i:** de um lado a palavra é i j z₁ z₂ … z_{n−2}; do outro é i z₁ z₂ … z_{n−1}. É um **deslocamento** da cauda em uma posição, inserindo ou removendo a letra j na posição 2. A primeira posição alterada é a menor r ≥ 2 em que (j, z₁, z₂, …) e (z₁, z₂, z₃, …) diferem. (Para P^j, o mesmo com i e j trocados.)

*Prova.* Mova x ao longo da sua circunferência. A palavra w_n(x) lê a letra de x e depois as letras dos cruzamentos ao longo do segmento de fluxo de x até o seu (n−1)-ésimo cruzamento seguinte. Enquanto x desliza, esse segmento varre uma faixa do toro; a ordem dos cruzamentos só pode mudar quando o segmento passa por um ponto onde duas curvas se encontram, isto é, por um canto Q (não há pontos triplos, por (G1)). Se o canto Q é atravessado pelo segmento depois de exatamente m cruzamentos a partir de x (1 ≤ m ≤ n−1), então x = z₋m(Q), e a troca é a do item (a): à esquerda e à direita de z₋m(Q), a ordem em que C_i e C_j são cruzadas junto a Q se inverte, e tudo o mais fica igual. Se o canto é o próprio ponto x, isto é, x é uma cópia Q^i, então de um lado o cruzamento de C_j acontece logo **depois** de x (tempo positivo pequeno) e do outro lado logo **antes** (tempo negativo), e portanto fora da palavra: é o item (b). Cantos atravessados após o (n−1)-ésimo cruzamento não afetam w_n. Isto dá, por canto, 2 + (n−1) = n+1 pontos, todos distintos entre cantos por (G2), e nenhum na linha de x₀ por (G3). ∎

**Observação (por que a fórmula não vale para n pequeno).** Um ponto de profundidade m ≥ 1 é sempre uma descontinuidade genuína de w_n (a posição m+1 muda). Uma cópia P^i pode **não** ser descontinuidade genuína para n pequeno: se z₁ = z₂ = … = z_{n−1} = j, as duas palavras do item (b) coincidem. Isso acontece quando a linha de P atravessa várias curvas de C_j em sequência logo depois do canto, e produz parte dos platôs observados abaixo de n₀ (teste numérico `V2_teste.log`: a identidade K(n+1) − cortes genuínos = número de cópias não genuínas vale em todo n, mas há também coincidências entre arcos não vizinhos com todas as cópias já genuínas, por exemplo K = 9, n = 9…11; o Lema 3 não depende desta Observação). Para n grande isso é impossível, porque a linha de P cruza C_i com taxa ω_i > 0 e portanto a sequência z não pode ficar constante.

**Corolário [aqui].** As órbitas de T são densas; logo existe n_c tal que, para n ≥ n_c, toda circunferência de 𝒞 contém pelo menos um ponto de D_n (basta que, para cada circunferência, algum ponto de profundidade ≤ n−1 de algum canto caia nela). Para n ≥ n_c, 𝒞 ∖ D_n tem exatamente **K(n+1) arcos**, w_n é constante em cada arco, e portanto

  **p(n) ≤ K(n+1).**

Definimos e(n) := K(n+1) − p(n) ≥ 0, o número de **coincidências**: pares de arcos distintos com a mesma palavra, contados de modo que e(n) = #arcos − #palavras.

## 4. Lema 2: separação de linhas de fluxo

**Lema 2 [aqui].** Sejam x, x′ ∈ 𝒞 em linhas de fluxo **distintas**, com codificações futuras infinitas bem definidas (ou definidas por limites laterais, se forem pontos de descontinuidade). Então as codificações infinitas são diferentes.

*Prova.* Suponha codificações iguais. Levante as duas linhas a ℝ^d: raios y + tω e y′ + tω, t ≥ 0. Como ω_i > 0, em cada coordenada i os hiperplanos {x_i = n} são atravessados em ordem crescente de n, consecutivamente. Codificações iguais significam que a sequência de **famílias** atravessadas é a mesma. Escolha o vetor inteiro e com e_i = (índice do primeiro hiperplano da família i atravessado por y) − (idem para y′), e substitua y′ por y′ + e. Agora os dois raios atravessam os **mesmos** hiperplanos {x_i = n_i}, na mesma ordem.

Seja ε := y′ − y. Como as linhas no toro são distintas, ε ∉ ℝω. Logo existe um par (i, j) com

  Δ := det( (ε_i, ω_i), (ε_j, ω_j) ) ≠ 0.

Considere a família de raios r_θ(t) = y + θε + tω, θ ∈ [0, 1]. O instante em que r_θ atravessa {x_i = n} é t_i(θ, n) = (n − y_i − θε_i)/ω_i; analogamente t_j(θ, n′). O conjunto dos (θ, t) tais que r_θ(t) ∈ {x_i ∈ ℤ} ∩ {x_j ∈ ℤ} é um reticulado afim do plano (θ, t) de covolume 1/|Δ|. A faixa (0, 1) × (t₁, ∞) tem área infinita e, portanto, contém pontos desse reticulado com t arbitrariamente grande; escolha um, (θ*, t*), com t* grande o bastante para que ambos os raios θ = 0 e θ = 1 atravessem os hiperplanos {x_i = n_i*} e {x_j = n_j*} correspondentes. Em θ = θ*, esses dois hiperplanos são atravessados **ao mesmo tempo**. A função θ ↦ t_i(θ, n_i*) − t_j(θ, n_j*) é afim, com inclinação −Δ/(ω_i ω_j) ≠ 0, e se anula em θ* ∈ (0, 1). Portanto tem sinais opostos em θ = 0 e θ = 1: os raios y e y′ atravessam esses dois hiperplanos em ordens **opostas**. Isso contradiz "mesmos hiperplanos, mesma ordem". ∎

**Complemento (mesma linha) [aqui].** Se x′ está na linha de fluxo de x, digamos x′ = T^j x com j ≥ 1, e as codificações infinitas coincidem, então a codificação de x é periódica de período j. Mostramos que isso é impossível. Toda linha genérica tem órbita densa, logo o seu conjunto de fatores é todo L(u), e p(n) ≤ j para todo n. Uma palavra infinita com p(n) ≤ M para todo n é eventualmente periódica, com pré-período e período limitados por M (Morse–Hedlund 1938; Coven–Hedlund 1973), e há **finitas** palavras assim sobre um alfabeto finito. Mas, pelo Lema 2, linhas distintas têm codificações distintas, e há incontáveis linhas. Contradição. Portanto codificações infinitas iguais implicam **o mesmo ponto** de 𝒞 (ou limites laterais no mesmo ponto).

## 5. Lema 3: injetividade eventual (a parte reescrita)

**Lema 3 [aqui].** Existe n_e tal que e(n) = 0 para todo n ≥ n_e. Isto é, para n ≥ n_e arcos distintos de 𝒞 ∖ D_n têm palavras distintas.

*Prova.* Suponha, por contradição, que e(n) ≥ 1 para infinitos n. Para cada um desses n, escolha arcos A_n ≠ A′_n com w_n(A_n) = w_n(A′_n), e pontos x_n ∈ A_n, x′_n ∈ A′_n (não são pontos de corte). Por compacidade de 𝒞, passe a uma subsequência com x_n → x e x′_n → x′.

**Passo 1: x = x′.** Fixe m. Para n ≥ m, D_m ⊂ D_n, logo todo arco de nível n está dentro de um arco de nível m, e w_m(A_n) é um prefixo de w_n(A_n). Como D_m é finito, para n grande x_n fica num arco de nível m que tem x como extremo ou interior. Fixe o lado de aproximação de uma vez para todos os m: para cada m só há dois lados possíveis, e um argumento diagonal (ou a escolha de uma subsequência em que x_n fica sempre do mesmo lado de x) dá um lado comum. Logo w_m(x_n) = w_m(x^{±}), o limite lateral de w_m em x do lado de aproximação. O mesmo vale para x′. Como w_n(A_n) = w_n(A′_n), seus prefixos de comprimento m coincidem: w_m(x^{±}) = w_m(x′^{±}) para todo m. As codificações infinitas laterais de x e x′ coincidem. Pelo Lema 2 e pelo seu complemento, x = x′ (e a convergência é para o mesmo ponto, talvez de lados diferentes). Em particular, para n grande, x_n e x′_n estão na **mesma circunferência**.

**Passo 2: o intervalo J_n.** Seja J_n o menor intervalo fechado da circunferência com extremos x_n e x′_n. Então ν(J_n) → 0. Como x_n e x′_n estão em arcos distintos de nível n, J_n contém pelo menos um ponto de D_n. Numeremos os pontos de D_n ∩ J_n em ordem: d₁ < d₂ < … < d_r (r ≥ 1). Ao percorrer J_n de x_n a x′_n, a palavra w_n sofre r alterações sucessivas, uma por ponto d_s, descritas pelo Lema 1, e no fim **volta ao valor inicial**, porque w_n(x_n) = w_n(x′_n).

**Passo 3: para n grande, J_n não contém cópias de cantos.** As cópias são 2K pontos fixos. Se alguma cópia R^l pertencesse a J_n para infinitos n, então, como ν(J_n) → 0 e J_n ∋ x_n → x, teríamos R^l = x, com x_n e x′_n em lados opostos de x. Pelo Passo 1, as codificações laterais de x pelos dois lados coincidiriam. Mas, pelo Lema 1(b), as codificações laterais em R^l são l l′ z₁ z₂ … e l z₁ z₂ z₃ … (l′ a outra letra do canto R). A igualdade força z₁ = l′, z₂ = z₁ = l′, …, isto é, z_k = l′ para todo k ≥ 1: a linha de R nunca mais cruzaria a família C_l, o que contradiz a taxa de cruzamento ω_l > 0. Logo existe N₁ tal que, para n ≥ N₁, todos os pontos de D_n ∩ J_n têm profundidade ≥ 1.

**Passo 4: a posição mínima alterada.** Para n ≥ N₁, cada d_s tem profundidade m_s ≥ 1 e, pelo Lema 1(a), altera **exatamente** as posições m_s + 1 e m_s + 2 (ou só m_s + 1, se m_s = n−1). Seja

  k := 1 + min_s m_s

a menor posição alterada por algum d_s. Os pontos d_s que alteram a posição k são exatamente os de profundidade k−1 (os de profundidade k−2 também alterariam a posição k, mas alterariam antes a posição k−1 < k, contra a minimalidade; os de profundidade ≥ k não tocam a posição k). Chame-os de **cortes mínimos**. Ao percorrer J_n, a letra na posição k só muda nos cortes mínimos, e em cada um deles muda (troca entre as duas letras do canto correspondente). Como a letra na posição k no fim de J_n é igual à do início, o número de cortes mínimos é **pelo menos 2**. Tome dois cortes mínimos consecutivos, d < d′, e seja I o intervalo aberto entre eles. Então I ⊂ J_n, logo ν(I) ≤ ν(J_n).

**Passo 5: os cortes mínimos vêm de cantos distintos.** Cada canto tem exatamente um ponto de profundidade k−1. Como d ≠ d′ têm ambos profundidade k−1, eles são z_{−(k−1)}(P) e z_{−(k−1)}(Q) com P ≠ Q cantos **distintos** (por (G2), cantos distintos têm linhas distintas, e um mesmo canto só produz um ponto por profundidade).

**Passo 6: T^{k−1} é contínuo em I.** Os pontos de descontinuidade de T^{k−1} numa circunferência são os pontos cujo segmento de fluxo até o (k−1)-ésimo cruzamento seguinte passa por um canto, ou que são cópias de cantos: isto é, pontos de profundidade 0 ≤ m ≤ k−2 e, no extremo, de profundidade k−1 (onde o (k−1)-ésimo cruzamento é o próprio canto). Em I não há cópias (Passo 3), não há profundidades ≤ k−2 (minimalidade de k), e não há profundidade k−1 (d e d′ são consecutivos entre os cortes mínimos). Logo T^{k−1} é contínuo em I, e pela propriedade da medida transversal, T^{k−1}(I) é um arco de uma única circunferência com ν(T^{k−1}(I)) = ν(I).

**Passo 7: os extremos do arco imagem.** Por continuidade e por ser ν-isometria, T^{k−1} estende-se ao fecho de I. O (k−1)-ésimo cruzamento a partir de d = z_{−(k−1)}(P) é o canto P; o limite de T^{k−1} em d pelo lado de I é portanto uma das cópias P^i ou P^j. Do mesmo modo o limite em d′ é uma cópia de Q. Assim T^{k−1}(I) é um arco de uma circunferência cujos extremos são uma cópia de P e uma cópia de Q, com P ≠ Q, e cujo comprimento transversal é ν(I) ≤ ν(J_n) → 0.

**Passo 8: contradição.** As cópias de cantos são finitas (2K pontos). Cópias de cantos **distintos** são pontos distintos de 𝒞 (os cantos são pontos distintos do toro). Seja δ > 0 a menor ν-distância, ao longo de uma circunferência, entre duas cópias de cantos distintos que estejam na mesma circunferência. O Passo 7 produz, para todo n ≥ N₁ grande, duas dessas cópias a ν-distância ≤ ν(J_n) < δ. Contradição. ∎

**Conclusão.** Para n ≥ n₀ := max(n_c, n_e), p(n) = #arcos = K(n+1). ∎

## 6. O que foi corrigido em relação à versão 1, e o que uma revisão humana deve olhar

1. **Lema 1.** A versão 1 dizia que cada ponto de corte "altera a posição m". O certo é: um ponto de profundidade m ≥ 1 **troca** as posições m+1 e m+2; uma cópia de canto **desloca** a cauda (insere ou remove uma letra na posição 2). As cópias podem não ser descontinuidades genuínas para n pequeno, o que explica parte dos platôs.
2. **Lema 3, caso das cópias.** A versão 1 afirmava que "os dois cortes que restauram a posição mínima têm a mesma profundidade" sem tratar as cópias, que alteram posições a partir de 2 e, portanto, competiam com os pontos de profundidade 1. Isso foi separado no **Passo 3**: para n grande, o intervalo J_n não contém cópias, por um argumento direto (igualdade das codificações laterais numa cópia forçaria a linha do canto a nunca mais cruzar uma família).
3. **Lema 3, restauração.** A frase "para as palavras coincidirem a letra na posição k precisa ser restaurada, logo há dois cortes" foi escrita como **Passo 4**, com a identificação explícita de quais pontos de corte alteram a posição k.
4. **Lema 3, continuidade de T^{k−1}.** O **Passo 6** lista explicitamente os três tipos de descontinuidade e por que nenhum está em I. Na versão 1 isso estava implícito.
5. **Lema 2, mesma linha.** O argumento "codificação periódica contradiz p(n) → ∞" foi substituído por um argumento de contagem (finitas palavras eventualmente periódicas com complexidade limitada contra incontáveis linhas distintas), porque a versão 1 não justificava p(n) → ∞.

**Pontos que um humano deve conferir primeiro:**
- (i) a completude do Lema 1: que **toda** descontinuidade de w_n é de um dos dois tipos listados (o argumento da faixa varrida é geométrico e está escrito, mas é o lugar clássico de esquecer um caso);
- (ii) o uso da medida transversal ν: que T^{k−1} contínuo num arco implica imagem conexa de mesma ν-medida (é padrão para fluxos lineares, mas vale uma linha de prova);
- (iii) no Passo 7, que o limite lateral de T^{k−1} em d é de fato uma cópia de P (e não, por exemplo, z₁(P)): isso depende de contar corretamente que d está exatamente k−1 cruzamentos antes de P, o que é a definição de profundidade.

**Escopo.** Esta prova cobre o **cubo** (famílias de hiperplanos coordenados) com fecho de órbita bidimensional, onde (G1) exclui pontos triplos. Ela **não** cobre os prismas com pontos múltiplos μ ≥ 3 estudados na frente F1–F3, onde (G1) falha por construção.

**Revisão (27/11, agente Crítico do debate, `revisao_v2.md`):** não conseguiu derrubar os Passos 3, 4, 6, 7 e 8 nem a completude do Lema 1 (a palavra só muda quando dois instantes de cruzamento se igualam ou quando um instante passa por zero). Três ressalvas menores foram incorporadas nesta versão (lado de aproximação no Passo 1, citação de Coven–Hedlund, índice da Observação). Continua sendo revisão de IA.

**[aberto]** Não há cota explícita para n₀ em função de B. Empiricamente n₀ ≈ ponto onde P_{d−1}(n) cruza K(n+1), com folga de 0 a 4, mais os platôs devidos às cópias (Observação do §3).

## 7. Consequências

- d = 2, K = 1: Morse–Hedlund (p = n+1).
- θ₀ = (1/2, 1/φ, 1/φ²): k = (2, −1, −1), K = 4, p(n) = **4n + 4**, em acordo com quatro implementações independentes de contagem e com o cálculo exato por programação linear, e em desacordo com o 4n − 1 de arXiv 2602.06408 (Teorema 2). Se a prova acima estiver certa, o enunciado do artigo, na convenção que lemos nele, está errado na constante.
- Mesotônico no Tonnetz de 5-limite: coma 81/80 = (−4, 4, −1), K = 9, p(n) = 9(n+1).
