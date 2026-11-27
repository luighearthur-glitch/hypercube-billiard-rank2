# Complexidade de fluxos lineares em T² cortados por geodésicas rotuladas: o Teorema U

*27/11/2026. **Aviso:** texto gerado e revisado **só por agentes de IA** (proponente A e revisor B, em debate), **não revisado por um humano**. Depende do Teorema 3.2 de Galperin–Krüger–Troubetzkoy (1995), **conferido por citação** (Bobok–Troubetzkoy, arXiv 1102.4220, e o resumo do artigo), e não pela leitura do original.*

**Changelog v1.1 (27/11, depois da revisão independente do agente A em `revisao_teorema_U.md`):**
1. O Corolário 3 passa a exigir explicitamente que a base tenha inclinação irracional. Fica fora, por exemplo, ω = (1, 2, √2).
2. No Lema 2′(c), "0 < |δ| < 1" foi trocado por "δ ∉ 2ℤ", com dois casos: δ ≡ 1 mod 2 é visível na 1ª letra vertical; δ ≡ 0 mod 2 é o mesmo ponto de T′.
3. No §4.1, a correção é "A = BC ⇒ Cz = z".
4. O uso de GKT foi reescrito na forma de **cilindros encaixados que encolhem a um ponto**, para cobrir os códigos laterais. A não periodicidade passou a vir do Complemento do Lema 2 da v2, e não de um enunciado de GKT para σ periódico que não foi citado.
5. "ω genérico" foi trocado pela condição explícita (Stab) de estabilizador trivial.
6. A tabela do §5 foi corrigida por honestidade: B1 falhou o critério registrado no F2; C1–C3 aparecem separados; o A3 foi excluído.
7. No §6, "não há fórmula de n₀" foi substituído por "só uma cota em geral; fórmula empírica de 2 parâmetros validada na família B1".

Marcas: **[padrão]** = fato conhecido, citado sem prova; **[aqui]** = demonstrado neste texto; **[GKT]** = depende de GKT 1995; **[obs]** = verificação numérica; **[aberto]**.

## 0. Resumo
Um fluxo linear de inclinação irracional no toro T² é cortado por um número finito de geodésicas fechadas, e cada travessia é anotada com o rótulo da **aresta** atravessada. Sob hipóteses gerais de posição, o número de palavras distintas de comprimento n é

  **p(n) = Σ_P (n + μ_P − 1)  para n ≥ n₀,**

com a soma sobre os **pontos múltiplos** P do toro dos rótulos, onde μ_P é o número de curvas que passam por P. Em palavras: cada ponto de encontro paga **+1 por escala para sempre** e **μ_P − 1 uma única vez**. Isso unifica três casos:
- o cubo de posto 2, com K(n+1);
- os polígonos pavantes de Hubert (1995), por exemplo 3(n+2), 4(n+1), 4(n+2) e 6(n+2);
- os prismas retos com fecho 2D, com D·Σ_P(n + μ_P − 1).

## 1. Objeto abstrato
- **Fluxo:** φ_t(s) = s + t·a em ℝ², com a₂/a₁ ∉ ℚ.
- **Curvas:** famílias 𝒞_f = {s : β_f·s + c_f ∈ ℤ}, com β_f ∈ ℤ² ∖ {0}, todas transversais (β_f·a ≠ 0).
- **Rótulos por aresta:** uma função ℓ(f, k, s) ∈ 𝒜 (alfabeto finito) no ponto s da reta k da família f. Ela é **constante em cada aresta** (o segmento entre pontos múltiplos consecutivos da reta) e só muda nos pontos múltiplos. A palavra registra ℓ em cada travessia.
- **Toro dos rótulos T′:** seja Λ′ ⊂ ℤ² o reticulado das translações que preservam todo o arranjo rotulado. Então T′ = ℝ²/Λ′, e **D := [ℤ² : Λ′]** é o grau do recobrimento T′ → T = ℝ²/ℤ².
- **Pontos múltiplos:** P ∈ T′ por onde passam μ_P ≥ 2 curvas. Perto de P, as linhas de fluxo de um lado (+) cruzam as μ curvas na ordem σ = (σ₁, …, σ_μ), e as do outro lado (−) na ordem inversa. As arestas atravessadas têm rótulos ℓ⁺(σ_t) e ℓ⁻(σ_t).
- **Palavra:** u = u(s₀) ∈ 𝒜^ℕ é unilateral, e p(n) = #{fatores de comprimento n}.

**Exemplos de realização [padrão / aqui]:**
- **Cubo de posto 2:** ω = Bᵀa ∈ ℝ^d, com B ∈ ℤ^{2×d} base de V ∩ ℤ^d. As famílias são β_i = coluna i de B, c_i = x₀,i, e o rótulo é i, constante. Λ′ = ℤ² e D = 1.
- **Prismas retos com base pavante** (equilátero ou 45-45-90) e fecho 2D: as famílias são as dos planos do desdobramento restritos ao fecho. Os rótulos são as faces reais, obtidos pela coloração dos vértices do ladrilhamento por reflexão (lado = cor ausente; catetos pela paridade; topo e fundo alternando).
- **Polígonos pavantes** (quadrado, equilátero, 45-45-90, 30-60-90): o arranjo do ladrilhamento por reflexão, com o lado de cada aresta como rótulo. No 30-60-90 há tipos de vértice (rede, centro, ponto médio), e o rótulo de uma aresta é o tipo ausente nas suas extremidades.

**Fato [aqui, verificado numericamente]:** nos prismas e polígonos, os rótulos **não** são constantes ao longo das retas. Por exemplo, no equilátero a reta u = 0 lê 1, 0, 2. Por isso é preciso usar ℓ⁺ e ℓ⁻.

## 2. Hipóteses
- **(G0)** Curvas paralelas, com β proporcionais, são disjuntas.
- **(G2′)** Dois pontos múltiplos distintos não estão na mesma linha de fluxo. Isso vale para **quase todo** x₀ (codimensão ≥ 1). Nos polígonos, onde os pontos são racionais e a inclinação é irracional, vale **sempre**.
- **(G3′)** A linha de s₀ não passa por ponto múltiplo.
- **(Stab)** Usada nos corolários 2 e 3. ω não é fixado por nenhum elemento não trivial da parte linear do grupo de reflexões W. Nos prismas isso significa duas coisas: a direção da base não está sobre um eixo de reflexão do ladrilhamento, e ω_z ≠ 0.
- **(H_ext)** Em todo ponto múltiplo P: **ℓ⁺(σ₁) ≠ ℓ⁻(σ_μ)** e **ℓ⁺(σ_μ) ≠ ℓ⁻(σ₁)**, isto é, as primeiras letras dos dois lados diferem e as últimas também. Essa hipótese substitui a condição "sem pontos triplos" (G1) da nota do cubo.

## 3. Teorema U
**Teorema U.** Suponha (G0), (G2′), (G3′), (H_ext) e o **Lema 2′** (§4.2). Então existe n₀ tal que, para todo n ≥ n₀,

  **p(n) = Σ_{P ∈ T′} (n + μ_P − 1) = D · Σ_{P ∈ T} (n + μ_P − 1).**

Os pontos múltiplos de T têm cada um D pré-imagens em T′, com o mesmo μ, porque a projeção é um difeomorfismo local que preserva as curvas.

**Corolários.** Todos sob (G0), (G2′), (G3′) e (H_ext).
1. **Cubo de posto 2 [aqui]:** p(n) = K(n+1), com K = Σ_{i<j}|det(β_i, β_j)| (a norma ℓ¹ de Plücker). O Lema 2′ é provado por contagem.
2. **Polígonos [aqui + GKT]:** os valores de Hubert são recuperados: quadrado 4(n+1), equilátero 3(n+2), 45-45-90 4(n+2), 30-60-90 6(n+2). Por exemplo, no 30-60-90 há, por célula da rede, 1 ponto com μ = 6, 2 com μ = 3 e 3 com μ = 2. Isso dá Σ = (n+5) + 2(n+2) + 3(n+1) = 6(n+2).
3. **Prismas retos [aqui + GKT]:** base pavante e direção ω = (ω_b, ω_z) com fecho 2D, **ω_b de inclinação irracional** e (Stab). **Ficam fora** as direções com base periódica e fecho 2D, como ω = (1, 2, √2): nesse caso GKT dá uma faixa de órbitas periódicas na base, e não um ponto. Vale p(n) = D·Σ_P(n + μ_P − 1).

## 4. Provas

### 4.1 Lema 1M (pontos de corte e o que alteram) [aqui]
Na linha de P, os cruzamentos são …, z₋₂, z₋₁, [o bloco das μ curvas em P], z₁, ….
- **Profundidade m ≥ 1** (o ponto z₋m(P)): de um lado e do outro, as posições m+1 … m+μ de w_n leem ℓ⁺σ e (ℓ⁻σ) invertido. O resto não muda.
- **Profundidade 0:** há μ cópias P^{σ_r}, uma em cada curva por P. Um lado lê ℓ⁺σ_r ℓ⁺σ_{r+1} … ℓ⁺σ_μ · z, e o outro lê ℓ⁻σ_r ℓ⁻σ_{r−1} … ℓ⁻σ₁ · z, onde z é a palavra que segue o bloco.

*Prova.* A ordem dos cruzamentos de um segmento só muda quando dois instantes se igualam (o segmento passa por um ponto múltiplo) ou quando um instante passa por 0 (cópia). A janela conta cruzamentos. Por (G2′) e (G3′), esses pontos são distintos e não estão na linha de s₀. ∎

**Contagem:** w_n é localmente constante fora de D_n, e **|D_n| = Σ_P (μ_P + n − 1)**: μ cópias mais as profundidades 1, …, n−1.

**Genuinidade:**
- Pela 1ª condição de (H_ext), a posição m+1 sempre muda, de ℓ⁺σ₁ para ℓ⁻σ_μ. Então todo ponto de profundidade m ≤ n−1 é uma descontinuidade genuína de w_n.
- Para as cópias, se os dois lados de P^{σ_r} tivessem blocos de comprimentos diferentes, as palavras infinitas A·z e B·z coincidiriam desde o início. Então o bloco mais curto (digamos B) é prefixo do mais longo, A = B·C, e daí C·z = z, ou seja, z = C^∞ periódica. Isso é impossível, porque o código não é eventualmente periódico (§4.2(b)). Se os comprimentos são iguais, as últimas letras ℓ⁺σ_μ e ℓ⁻σ₁ diferem pela 2ª condição de (H_ext). Logo as cópias são genuínas para n ≥ n_g.

### 4.2 Lema 2′ (separação): códigos para a frente iguais ⇒ mesmo ponto de T′
**(a) Cubo [aqui, nota v2].** O rótulo é a família, então a contagem de cada família identifica qual hiperplano foi cruzado, e o argumento afim da v2 se aplica.

**(b) Polígonos [GKT].** Pelo Teorema 3.2 de GKT 1995, na forma citada em Bobok–Troubetzkoy: *"Let P be a polygon and σ be non-periodic, then the set X(σ) consists of one point."* Ou seja: num **polígono qualquer**, o conjunto dos pontos de fase com um dado código **para a frente** não periódico é um único ponto.

A forma usada aqui é a dos **cilindros encaixados**: os cilindros [σ₁…σ_n] encolhem a um ponto quando n → ∞. Essa é a expansividade positiva nos pontos não periódicos, que também está no resumo de GKT e foi usada assim por Krüger–Nogueira–Troubetzkoy (2025). Ela cobre também os **códigos laterais**, que são limites em pontos de D_∞ e aparecem no Passo 1 do Lema 3M′.

**Não periodicidade [aqui]:** pelo Complemento do Lema 2 da v2. O conjunto das palavras eventualmente periódicas é enumerável, e o contínuo de linhas de fluxo com códigos distintos contradiria isso. A versão aqui é mais direta: p(n) cresce sem limite pelo Lema 1M e pela genuinidade de profundidade, logo nenhuma linha tem código eventualmente periódico com p limitado. Isso dispensa um enunciado de GKT para σ periódico, que não foi citado. A passagem do ponto de fase para T′ segue o item (d).

**(c) Prismas retos [aqui + GKT].** Sejam γ e γ′ com o mesmo código.
1. Apagando as letras de topo e fundo, obtém-se o código de bilhar da projeção na base Q. Por (b), as projeções são o **mesmo ponto de fase** de Q.
2. A frequência das letras verticais é |ω_z|/(soma das taxas), então |ω_z| é o mesmo. O sinal fica fixado pela ordem topo/fundo.
3. Se z′₀ = z₀ + δ com **δ ∉ 2ℤ**. O período vertical do recobrimento dos rótulos é 2, porque topo e fundo alternam.
   - Se δ ≡ 0 mod 2, é o **mesmo ponto de T′** e não há o que provar.
   - Se δ ≡ 1 mod 2, a primeira letra vertical troca topo por fundo, e a diferença é **visível**.
   - Nos demais casos, alguma família lateral f tem r_f/ω_z ∉ ℚ. Escrevendo ω_z = c₁ω_u + c₂ω_v com base (1, α) e α ∉ ℚ: se c₂ ≠ 0, r_u/ω_z = 1/(c₁ + c₂α) ∉ ℚ; se c₂ = 0, r_v/ω_z = α/c₁ ∉ ℚ. Os números (k − z₀)/ω_z − (j − c_f)/r_f são densos em ℝ. Para algum par (k, j), a ordem entre o k-ésimo cruzamento vertical e o j-ésimo lateral **se inverte**. A troca é visível, porque as letras verticais diferem das laterais. Contradição. Logo γ = γ′.

O resumo de GKT afirma que, **em poliedros**, códigos não periódicos **não** determinam a órbita em geral. Por isso a redução à base é necessária.

**(d) Levantamento para T′ [aqui].** Seja W o grupo das reflexões nas faces e T_W o seu subgrupo de translações.
- Os rótulos são W-invariantes, logo **T_W ⊆ Λ′**.
- Um ponto x do desdobramento dobra-se em (fold(x), w_x·ω).
- Mesmo código ⇒ (por (b) e (c)) mesmo ponto de fase ⇒ fold(x) = fold(x′) e w_x·ω = w_{x′}·ω.
- Por (Stab), o estabilizador de ω na parte linear de W é trivial. Então x′ − x ∈ T_W ⊆ Λ′, que é o mesmo ponto em T′.
- Isso também trata as células de tipos diferentes: tipos diferentes correspondem a direções reais diferentes, e GKT os separa.

### 4.3 Lema 3M′ (injetividade eventual) [aqui, dados os Lemas 1M e 2′]
Para n grande, intervalos de 𝒞 ∖ D_n distintos têm w_n distintas. Segue o esquema da v2 (Passos 1–8), com estas mudanças:
- **Passo 3 (uma cópia):** veja a genuinidade no §4.1.
- **Passo 3′ (cópias distintas do mesmo P) [aqui]:**
  - Do mesmo lado, com r < s, o bloco de P^{σ_s} é um sufixo do de P^{σ_r}, com o mesmo z. Isso daria C·w = w e w periódica, o que é impossível.
  - De lados opostos, é preciso ter s = μ+1−r e blocos iguais, e a última letra daria ℓ⁺σ_μ = ℓ⁻σ₁, o que (H_ext) proíbe.

  Isso trata o mecanismo do contraexemplo T4 (§6).
- **Passo 4:** seja k a posição mínima alterada. Pela 1ª condição de (H_ext), todo corte de profundidade d altera a posição d+1. Os de profundidade < k−1 são excluídos pela minimalidade, e os de profundidade k−1 alteram k. São necessários pelo menos dois para restaurá-la.
- **Passo 6:** as descontinuidades de T^{k−1} são as cópias e as profundidades d ∈ [k−μ, k−1]. A minimalidade e os cortes consecutivos as excluem do intervalo.
- **Passos 5, 7 e 8:** iguais aos da v2.

O Lema 2′ entra no Passo 8: duas codificações infinitas iguais vêm do mesmo ponto.

### 4.4 Conclusão
p(n) = |D_n| = Σ_P (n + μ_P − 1) para n ≥ n₀. Os pontos são somados em T′, isto é, D vezes em T. ∎

## 5. Evidência numérica [obs]
Três contadores independentes (dois do agente A e um do agente B). O contador único `fase4_contador.py` trata cubo, prisma e polígono com o mesmo código. Há um algoritmo exato por cortes (`F5_regra.py`), e a ocorrência mínima dos fatores é sempre reportada.

| conjunto | casos | resultado | registrado antes? |
|---|---|---|---|
| Cubo de posto 2, d = 3 e 4 | ~80 (‖k‖₁ e Pl₁ até 13) | K(n+1) sem exceção assintótica; programa linear exato em θ₀ | 9 previsões do A; o restante é exploratório |
| θ₀ = (1/2, 1/φ, 1/φ²) | 1 | **4n+4**, contra 4n−1 em arXiv 2602.06408 | conferido por 3 contadores e LP |
| Prismas F1 (codificação por família) | A1, A2, B1, B2 | Σ_P(n + μ − 1) | sim (F1_previsoes). **O A3 (início especial) foi excluído:** dependia da regra de desempate |
| Prismas F2 (faces reais) | A1, A2, B1, B2 | **3/4 pelo critério registrado** (n = 12–14). **B1 falhou** (12n+10) e só foi recuperado em F3 ao estender até n = 26 (n₀ = 17), o que é um **ajuste do critério feito depois** | sim (F2), com a ressalva |
| Prismas F3 | C1, C2, C3 | D·Σ (n₀ = 12, 6, 14); H_sinc refutada | sim (F3) |
| Prismas F5 (regra dos cortes) | L1–L4 | perfil p(n) inteiro, n₀ = 23, 10, 7, 11 | sim, 06:34:20 |
| Prismas F6 sorteados | S1–S6 | 6/6, com 129 valores | sim (semente, 06:40:20) |
| Contador único, fase 4 | cubo Q1 5n+5; prisma RT Q2 12n+16; 30-60-90 Q3 6(n+2); prisma com início sorteado Q4 36n+44 | 4/4 | sim, 06:59:17 |
| Polígonos (calibração) | quadrado, equilátero, 45-45-90, 30-60-90 | valores de Hubert | não (calibração) |
| (H_ext) automático | 14 prismas, 4 polígonos × 2 direções | 0 violações; controles fundidos acusam 3912, 8 e 4 | — |

## 6. O que não vale ou não está provado
- **Sem (H_ext):**
  - **palíndromo** ℓσ (exemplo T3: aba): p(n) fica **limitado**;
  - **T4** (abca, j* = 2): perde j* − 1 = 1 na profundidade e mais 1 por coincidência permanente de duas cópias do mesmo P, que leem "a·z";
  - em geral, a constante cai.
- **Início não genérico:** na reta especial c ≡ 0 do cubo mede-se 2(n+1) em vez de 3(n+1). No prisma A3, o valor depende da regra de desempate.
- **Posto 3 (fecho 3D):** só o termo líder ≈ K·n² é compatível. A fórmula exata depende do início e fica em aberto.
- **n₀:** em geral há **só uma cota**, **n₀ ≤ 2N_F** com N_F = ⌈ν_tot/(V·δ_min)⌉, verificada em 34/34 casos e frouxa (fator de 2 a 21). A forma n₀ ≈ N_F foi refutada.
  - **Na família B1** há uma **fórmula empírica de 2 parâmetros**, n₀ = round(4,95 + 0,2025/δ_min) com δ_min = min(δ_geo, δ_dio). Ela foi registrada antes (fase4_n0c, 07:13:17) e **sobreviveu**: erros de 5, 0, 1, 2, 1 e 1, com um único caso fora de ±2, e o critério de queda era ≥ 2.
  - Destaque: a direção com fração contínua [1; 20, 1̄] tem n₀ = 113. O fechamento só se torna visível em n ≈ 110, por quase-coincidência diofantina. **[obs, calibrada em B1; sem prova]**
  - O algoritmo dos cortes calcula n₀ exatamente, caso a caso.
- **Poliedros gerais** (não prismas retos): o Lema 2′ não está provado, e GKT mostra que ele pode falhar.

## 7. Questões abertas
1. Ler o original de GKT 1995 (Teorema 3.2 e as hipóteses exatas sobre o "ponto de fase").
2. Fórmula fina para n₀ em termos da folga δ_min e da aritmética de a.
3. Posto 3: fórmula exata e dependência do início.
4. A discrepância com o 4n−1 publicado para θ₀ (Barro–Bédaride–Cassaigne): definição de ℒ_m ou erro.
5. Lema 2′ para poliedros com fecho 2D que não são prismas retos.
6. Revisão humana completa da cadeia 1M → 2′ → 3M′.

## 8. Referências
- M. Morse, G. A. Hedlund, *Amer. J. Math.* 60 (1938); 62 (1940).
- P. Arnoux, C. Mauduit, I. Shiokawa, J. Tamura, *Bull. SMF* 122 (1994) 1–12.
- Yu. Baryshnikov, *Comm. Math. Phys.* 174 (1995) 43–56.
- P. Hubert, *Bull. SMF* 123 (1995) (complexidade direcional em polígonos racionais).
- G. Galperin, T. Krüger, S. Troubetzkoy, *Comm. Math. Phys.* 169 (1995) 463–473, doi 10.1007/BF02099308. Teorema 3.2 citado via J. Bobok, S. Troubetzkoy, arXiv 1102.4220.
- J. Cassaigne, P. Hubert, S. Troubetzkoy, *Ann. Inst. Fourier* 52 (2002) 835–847.
- N. Bédaride, *Regul. Chaotic Dyn.* 8 (2003) 97–104 (arXiv 1203.4350); *TCS* 385 (2007) 214–225 (arXiv 1205.5093); *Discrete Math.* 309 (2009) 2053–2066.
- M. Barro, N. Bédaride, J. Cassaigne, arXiv 2602.06408 (2026).
- L. Vivion, "k-binomial complexity of hypercubic billiard words" (citada pela Prop. 2).
- Interno: `nota_bilhar_v2.md`; fase4_A.md e fase4_B.md; F1–F6; achados.md.
