# Fase 4: proponente A. Teorema unificado (prova parcial, com lacuna identificada e contraexemplo)

Previsões dos lemas: `fase4_A_previsoes.md`, gravado às **06:56:08**, antes dos testes. Testes: `fase4_A_lemas.py` e `fase4_A_diag.py`. Ponto de partida: `nota_bilhar_v2.md` (lido, não editado).

## 1. Enunciado

**Dados.**
- **T²** = ℝ²/ℤ² com um fluxo linear de inclinação irracional.
- **𝒞:** uma família finita de geodésicas fechadas (curvas), todas transversais ao fluxo, cada uma com um **rótulo constante** ℓ(γ) ∈ 𝒜. Esse é o toro de recobrimento T′, onde os rótulos de face ficam constantes. Ver o §4 sobre D.
- **Ponto múltiplo:** um ponto P por onde passam μ_P ≥ 2 curvas.

Fluxos próximos de P cruzam as μ_P curvas na ordem σ_P = (σ₁, …, σ_μ), ordenadas pelo instante de cruzamento. Do outro lado de P a ordem é a inversa.

**Hipóteses.**
- **(G0)** Curvas paralelas são disjuntas.
- **(G2′)** Dois pontos múltiplos distintos não estão na mesma linha de fluxo.
- **(G3′)** A linha do ponto inicial não passa por ponto múltiplo.
- **(H_lab)**, que **substitui (G1)**: em todo ponto múltiplo, ℓ(σ₁) ≠ ℓ(σ_μ), isto é, a primeira e a última curva da ordem de cruzamento têm rótulos diferentes. Para μ = 2, isso só diz que as duas curvas têm rótulos distintos.
- **(H_sep):** linhas de fluxo distintas têm codificações infinitas distintas. Ver o §3. Esta hipótese só está provada em casos particulares.

**Teorema U.** Sob as hipóteses acima, existe n₀ tal que

  **p(n) = Σ_{P ∈ T′} (n + μ_P − 1)  para n ≥ n₀.**

**Casos particulares:**
- **cubo de posto 2:** todos os μ = 2, os rótulos são as famílias, e o número de pontos é K. Dá **K(n+1)**.
- **prismas:** **D·Σ_P(n + μ_P − 1)**, com a soma sobre os pontos do toro base (§4).
- **polígonos de Hubert:** por exemplo 3(n+2), 4(n+2), 6(n+2), nas contas do torneio 1.

## 2. Lema 1M (cortes com multiplicidade). [teorema, prova completa]

Fixe um ponto múltiplo P. Na linha de P, os cruzamentos são …, z₋₂, z₋₁, [bloco das μ curvas em P], z₁, ….

- **Profundidade m ≥ 1** (o ponto z₋m(P)): de um lado e do outro, o bloco das posições m+1, …, m+μ aparece como ℓσ e como ℓσ invertido. O resto da palavra não muda.
- **Profundidade 0:** há μ cópias P^{σ_r}, uma em cada curva que passa por P. Na cópia P^{σ_r}, um lado lê A·z = ℓσ_r ℓσ_{r+1} … ℓσ_μ · z, e o outro lê B·z = ℓσ_r ℓσ_{r−1} … ℓσ₁ · z.

**Contagem.** Para n ≥ 2, w_n é localmente constante fora de D_n, e |D_n| = Σ_P (μ_P + n − 1).

*Prova.* É a mesma da v2. A ordem só muda quando dois instantes de cruzamento se igualam (o segmento passa por P) ou quando um instante passa por zero (cópia). A janela conta cruzamentos, e por (G2′) e (G3′) os pontos são distintos. O que muda em relação à v2 é que agora o bloco tem μ letras e há μ cópias.

**Genuinidade [teorema].**
- (i) Um ponto de profundidade m é genuíno em n se e só se os prefixos de comprimento min(μ, n−m) de ℓσ e de ℓσ invertido diferem.
  - Sob (H_lab), a primeira letra já difere, então **todos** são genuínos.
  - Sem (H_lab): seja j* o primeiro índice t com ℓσ_t ≠ ℓσ_{μ+1−t}. Os pontos com m > n − j* não são genuínos, o que dá **j* − 1 a menos** por ponto. Se ℓσ for um palíndromo, nenhum ponto de profundidade é genuíno, e P só contribui com uma constante.
- (ii) As cópias. Para |A| ≠ |B|, a igualdade A·z = B·z força z a ser eventualmente periódica, o que (H_sep) exclui. Para |A| = |B|, ela exige A = B, o que (H_lab) exclui, porque a última letra de A é ℓσ_μ e a de B é ℓσ₁. Logo as cópias são genuínas para n ≥ n_g.

**Verificação numérica** (previsões registradas antes; 1,5M símbolos; n ≤ 20):

| caso | ℓσ | previsto | medido |
|---|---|---|---|
| T1 | abc | n+2 | n+2 ✓ |
| T2 | a a c (j* = 1) | n+2 | n+2 ✓ |
| T3 | **a b a (palíndromo)** | limitado | **p(n) = 2 constante** ✓ |
| T5 | 4 rótulos distintos | 2n+4 | 2n+4 ✓ |
| T4 | a b c a (j* = 2) | 2n+3 | **cortes genuínos = 2n+3 ✓ (Lema 1M), mas palavras = 2n+2** |

Em T4 há uma coincidência permanente, que vem de (H_sep) falhar (§3).

## 3. Lema 3M (injetividade eventual) e a lacuna (H_sep)

**[teorema, condicional a (H_sep)]** Os Passos 1–8 da v2 valem com três trocas:
- **Passo 3:** um corte de profundidade 0 cuja cópia caísse em J_n infinitas vezes levaria a A·z = B·z. Isso está excluído pelo §2(ii).
- **Passo 4:** um ponto de profundidade m altera um bloco que começa na posição m+1, e **sempre** altera a posição m+1, por (H_lab). Então a posição mínima alterada, k, só é mudada pelos cortes de profundidade k−1, e cada um deles a muda. Pelo menos dois desses cortes são necessários para restaurá-la.
- **Passo 6:** as descontinuidades de T^{k−1} são as cópias e as profundidades d com k−μ ≤ d ≤ k−1. A minimalidade de k e a escolha de cortes consecutivos excluem todas elas do intervalo I.
- **Passo 7:** o limite de T^{k−1} em d é o primeiro elemento do bloco, uma cópia de P. **Igual ao da v2.**

**Onde (G1) era usada na v2 e como foi substituída:**
- (a) a contagem de 2 cópias, que agora são μ;
- (b) "cada corte muda as posições m+1 e m+2", que agora é um bloco de μ, e só se precisa da posição m+1, garantida por (H_lab);
- (c) os limites laterais diferentes nas cópias, agora pelo §2(ii).

**A lacuna: o Lema 2 com rótulos.**
- O Lema 2 da v2 identifica qual hiperplano foi cruzado pela **contagem da sua família**. Isso funciona quando cada rótulo pertence a uma única direção: no cubo, o Lema 2 vale e o Teorema U está **provado**.
- Com rótulos compartilhados entre direções (prismas, polígonos, T4), a contagem não identifica a curva.
- **T4 mostra que (H_sep) não é automática.** Lá, u e u−v têm o mesmo rótulo; os cortes são 2n+3, mas as palavras são 2n+2. Há uma coincidência que nunca se desfaz.
- **Condição suficiente proposta (H_cel)** [conjectura]: cada célula do arranjo de curvas tem lados com rótulos dois a dois distintos.
  - Vale nos bilhares (os lados de um ladrilho são faces diferentes) e no cubo.
  - **Falha em T4**: há triângulos com lados u e u−v, ambos com rótulo a.
  - Sob (H_cel), o rótulo seguinte determina o lado de saída. Então a sequência de rótulos, junto com a célula inicial, determina as curvas levantadas, e o argumento afim do Lema 2 se aplica.
  - **[aberto]** Falta tratar dois raios que partem de células de **tipos** diferentes com a mesma sequência de rótulos.

## 4. O papel de D [teorema elementar]

- No toro base T, os rótulos de face variam ao longo de uma mesma família (prismas). No recobrimento T′ (o fecho 2D em ℝ³/Λ′), eles ficam constantes.
- A restrição do recobrimento ao fecho tem grau **D = [L : L ∩ Λ′]**. Cada ponto múltiplo de T tem D pré-imagens em T′, com o mesmo μ, porque a projeção é um difeomorfismo local que preserva as curvas.
- Logo Σ_{T′} = D·Σ_T. **D é só um fator de contagem.** A palavra de rótulos é a codificação em T′, e não "D cópias" de outra palavra.
- A palavra por família (F1) é um **fator** da palavra por faces: aplicar a cada rótulo a sua direção é uma aplicação letra a letra.

## 5. Status
- **Provado:**
  - Lema 1M (contagem e genuinidade);
  - Lema 3M dado (H_sep);
  - o papel de D;
  - **Teorema U quando os rótulos refinam a direção**, o que inclui o cubo de posto 2 com **pontos múltiplos de qualquer μ**, desde que valha (H_lab).
- **Não provado:** (H_sep) quando os rótulos são compartilhados entre direções, que é o caso dos prismas e dos polígonos. Lá o Teorema U se apoia em 17 casos de prisma e na literatura (Hubert 1995 para os polígonos).
- **Necessidade das hipóteses, mostrada por contraexemplos:**
  - sem (H_lab), T3 tem p limitado e T4 perde j* − 1 na constante;
  - sem (H_sep), T4 perde mais 1 de forma permanente.
- **Novo em relação à v2:** a hipótese (H_lab), a correção j* − 1 (com o palíndromo matando o crescimento), e o exemplo T4, que separa o Lema 1M (cortes) do Lema 3M (palavras).

**Frase:** se o fluxo irracional em T² é cortado por curvas rotuladas com ℓ(σ₁) ≠ ℓ(σ_μ) em todo ponto múltiplo e se linhas distintas têm codificações distintas, então p(n) = Σ_P(n + μ_P − 1) para n grande; teste: provar (H_sep) a partir de (H_cel) e conferir T4 (que falha nas duas) e os prismas (que satisfazem as duas); cai se aparecer um caso que cumpra (H_lab) e (H_cel) com coincidência permanente.

---

## 6. Revisão (depois de fase4_B.md e do diagnóstico de T4)

### 6.1 Mecanismo exato de T4
`fase4_A_T4.py`, com n = 18. Descontando os pares que são o mesmo arco cortado pela parametrização periódica, o único par **genuíno** de arcos com a mesma palavra fica **um na curva u e outro na curva u−v**, ambas com rótulo a.

A explicação: no ponto μ = 4, com σ = (u, u+v, v, u−v), considere as duas cópias dos extremos.
- A cópia P^{u}, do lado em que u é cruzada por **último**, lê "a · z".
- A cópia P^{u−v}, do lado em que u−v é cruzada por último, também lê "a · z".

São **cópias distintas do mesmo ponto múltiplo** (em circunferências diferentes) com codificação lateral idêntica.
- **Isso é uma falha de (H_lab), e não de (H_sep):** ℓσ₁ = ℓσ_μ = a.
- O déficit total de 2 em T4 se decompõe em (j* − 1) = 1 de profundidade mais 1 de coincidência entre cópias. Isso **retifica o §2**: T4 não é contraexemplo para (H_sep). O agente B está certo.
- O caso que a v2 e o §3 não tratavam é o de **cópias diferentes do mesmo P**. Para μ = 2 com rótulos distintos ele é impossível (as primeiras letras diferem). Com μ ≥ 3 ele é excluído pela hipótese abaixo.

### 6.2 Rótulos por aresta (correção do enunciado, acatando B)
Nos prismas e polígonos, o rótulo é por **aresta** e muda nos pontos múltiplos. Em P, as trajetórias do lado ⁺ cruzam σ₁, …, σ_μ lendo ℓ⁺(σ_t). As do lado ⁻ cruzam σ_μ, …, σ₁ lendo ℓ⁻(σ_t).

**Hipótese (H_ext)**, que substitui (G1) e (H_lab):
- **ℓ⁺(σ₁) ≠ ℓ⁻(σ_μ)**, e
- **ℓ⁺(σ_μ) ≠ ℓ⁻(σ₁)**.

Para rótulos constantes por curva, as duas condições se reduzem a ℓσ₁ ≠ ℓσ_μ.

**Lema 1M′ [teorema, prova completa].** É o Lema 1M com ℓ⁺ e ℓ⁻:
- um ponto de profundidade m lê ℓ⁺σ de um lado e ℓ⁻σ invertido do outro, nas posições m+1 … m+μ;
- a cópia P^{σ_r} lê ℓ⁺σ_r … ℓ⁺σ_μ · z de um lado e ℓ⁻σ_r … ℓ⁻σ₁ · z do outro.

Sob a **primeira** condição, todo ponto de profundidade é genuíno, porque a posição m+1 sempre muda.

**Lema 3M′ [teorema, dado o Lema 2′]:**
- **Passo 3 (uma cópia):** os dois lados de P^{σ_r} têm blocos de comprimentos μ−r+1 e r. Se os comprimentos diferem, a igualdade forçaria z eventualmente periódica, o que é impossível. Se são iguais, os blocos terminam em ℓ⁺σ_μ e ℓ⁻σ₁, que diferem pela **segunda** condição.
- **Passo 3′ (cópias diferentes do mesmo P, o caso novo):**
  - Do mesmo lado, os blocos têm comprimentos diferentes, e vale o argumento de periodicidade.
  - De lados opostos, (P^{σ_r})⁺ contra (P^{σ_s})⁻, a igualdade exige s = μ+1−r e blocos iguais. A última letra dá ℓ⁺σ_μ = ℓ⁻σ₁, o que a **segunda** condição proíbe.
  - Com isso, para n grande, J_n não contém cópias de nenhum tipo.
- **Passo 4:** a posição mínima k só é alterada pelos cortes de profundidade k−1, e cada um deles a altera (de ℓ⁺σ₁ para ℓ⁻σ_μ), pela **primeira** condição. São necessários pelo menos dois. Os Passos 5–8 ficam iguais, com o Passo 6 já ajustado para blocos de μ (§3).

### 6.3 Verificação automática de (H_ext) (`fase4_A_Hext.py`, 17 s)
O programa lê os rótulos de aresta das μ travessias de cada lado de cada ponto múltiplo, em todas as folhas do recobrimento, pela simulação local.
- **14 prismas** (A1, A2, B1, B2, C1, C2, C3, L1–L4, S1, S3, S6; μ ∈ {2, 3, 4}): **0 violações**, entre 2940 e 8952 pontos ou folhas por caso.
- **Controle do detector:** em B1 com os dois catetos com o mesmo rótulo, aparecem **3912 violações**. O detector funciona.
- Para os polígonos de Hubert (equilátero e 45-45-90), a conta à mão no vértice com a = (1, √2) dá ℓ⁺ = (1, 2, 1) e ℓ⁻ = (2, 1, 2) no equilátero. As duas condições valem. Ver também o 30-60-90 = 6(n+2) medido por B.

### 6.4 (G2′) e μ ≥ 3 no cubo
- **(G2′) e (G3′) valem para quase todo x₀** (codimensão ≥ 1). Acato a observação de B.
- **No cubo com início genérico só há μ = 2**, porque o 2-toro não encontra genericamente as arestas de codimensão 3. Pontos com μ ≥ 3 no cubo exigem um início **especial**, que viola a genericidade usual. O teorema os cobre se (G2′), (G3′) e (H_ext) valerem. **Não testei** isso; fica como teste pendente.

### 6.5 Lema 2′ (separação com rótulos por aresta): o que resta
- **Provado** quando os rótulos refinam a direção, como no cubo: é o argumento de contagem da v2.
- **Para os bilhares** (prismas e polígonos): Galperin, Krüger e Troubetzkoy, *CMP* 169 (1995) 463–473 ([Springer](https://link.springer.com/article/10.1007/BF02099308)), provam a expansividade dos bilhares poligonais nos pontos não periódicos. Na forma usual, duas órbitas distintas com o mesmo código são paralelas e periódicas.
  - Nossas órbitas são **não periódicas** (fecho 2D irracional), o que daria o Lema 2′ para os **polígonos**.
  - Para **poliedros** o artigo trata da instabilidade local, mas **não conferi** o enunciado exato. **[literatura, enunciado a confirmar]**
- **Argumento próprio [aberto]:** sob (H_cel), a sequência de rótulos e a célula inicial determinam a sequência de curvas levantadas, e a faixa entre os dois raios contém um ponto de aresta (covolume finito), onde a ordem se inverte. Falta o caso de dois raios que partem de células de tipos diferentes e têm a mesma sequência de rótulos.

### 6.6 Teorema final (enunciado atual)
Hipóteses: fluxo linear irracional em T²; curvas fechadas transversais com rótulos por aresta, que só mudam nos pontos múltiplos; (G0); (G2′) e (G3′) para quase todo x₀; **(H_ext)**; e **o Lema 2′**.

Então **p(n) = Σ_{P ∈ T′}(n + μ_P − 1) = D·Σ_{P ∈ T}(n + μ_P − 1) para n ≥ n₀.**

- **Provado por completo** para rótulos que refinam a direção (cubo de posto 2).
- **Condicional ao Lema 2′** para prismas e polígonos. Ele é sustentado por GKT 1995 nos polígonos e verificado empiricamente em 17 prismas mais 4 casos do contador único de B.

**Frase:** se as arestas que se encontram em cada ponto múltiplo cumprem ℓ⁺(σ₁) ≠ ℓ⁻(σ_μ) e ℓ⁺(σ_μ) ≠ ℓ⁻(σ₁), e se códigos iguais implicam a mesma órbita, então p(n) = D·Σ_P(n + μ_P − 1) para n ≥ n₀; teste: (H_ext) automático (0 violações em 14 prismas, detector validado) e o Lema 2′ via GKT ou (H_cel); cai se um caso que cumpra (H_ext) e tenha códigos separados apresentar coincidência permanente.
