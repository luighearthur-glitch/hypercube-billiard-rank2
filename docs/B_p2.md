# Crítico (verificação), P2: convenção de BBC, a discrepância e a fórmula fora do domínio

Scripts: `bp2_testes.py` (54 s), `bp2b_palavras.py`, com os logs correspondentes. Rodei um por vez, **depois** que o P1 do proponente terminou (conferido com tasklist), com ≥ 2,5 GB livres. A tabela está em `testes_status.md`, linha C10.

## 1. Convenção de Barro–Bédaride–Cassaigne (arXiv 2602.06408, lida pela página HTML)

| Pergunta | Resposta no texto | O meu contador |
|---|---|---|
| Quantas letras? | **3**: "opposite faces are labeled by the same letter"; a para os planos X=n, b para Y=n, c para Z=n (Def. 1) | 3 letras, faces opostas identificadas ✔ |
| Palavra unilateral ou bilateral? | semirreta m + ℝ₊θ (Def. 1): **unilateral** | unilateral ✔ |
| Comprimento das palavras contadas | p(n) = card(ℒ_n), palavras de **comprimento n** (Def. 2) | comprimento n ✔ |
| Ponto inicial | m = (0, y, z) na face X = 0, "almost all" (medida não especificada; presumivelmente Lebesgue) | m na face X = 0 ✔ |
| Direção | θ₀ = (1/2, 1/φ, 1/φ²), não normalizada (soma 3/2) | idem ✔ (as frequências não dependem de escala) |
| Inconsistência no artigo | A introdução diz "a letra c tem frequência 1/3", mas com θ₀ é **a** que tem 1/3 (as seções 4.2 e 6.2.2 usam a) | medido: a = 0,3333, b = 0,4120, c = 0,2546 ✔, confere com θ₀ |

**Com a mesma convenção, a discrepância persiste.** Documentação:
- **Direção:** θ₀ = (1/2, 1/φ, 1/φ²). **Ponto inicial:** m = (0; 0,1234567; 0,7777777). Palavra de 2·10⁶ símbolos.
- **n = 8: 36 palavras distintas.** Cada uma ocorre **pelo menos 19.422 vezes**, então nenhuma é rara ou espúria. O artigo prevê **4·8 − 1 = 31**.
- As 36 palavras estão listadas em `bp2b_palavras.log`.
- **Estabilidade:** p(n) = 4n + 4 de n = 7 a n = 60, em três inícios na face X = 0 (B_p1).
- **Os casos especiais do mesmo artigo saem exatos no mesmo contador:** m = (0, 1/2, 1/2) dá 2n+3 (Prop. 3), e m = (0, 0, 2−φ) dá 2n+8 para n ≥ 8 (Prop. 2).
- **Hipóteses que restam:**
  - (i) erro no Teorema 2 ou na Prop. 1 (talvez troca entre ℒ_m e ℒ′_m, ou uma constante mal transcrita);
  - (ii) uma definição de ℒ_m que não está explícita no HTML. O ℒ′_m nunca é definido no texto.

  Não contatei os autores. Isso é decisão do usuário.

## 2. θ₀ e a fórmula candidata, explicitamente

θ₀ satisfaz **2θ₁ − θ₂ − θ₃ = 0**, porque 1/φ + 1/φ² = 1 = 2·(1/2). Então k = (2, −1, −1) e **‖k‖₁ = 4**. A fórmula candidata **prevê p(n) = 4(n+1) = 4n + 4**, que é **exatamente** o que o contador mede, e **não** o 4n − 1 de BBC. Se o enunciado de BBC estiver certo com esta convenção, a fórmula está errada. Se a medida estiver certa, o enunciado de BBC tem um erro.

## 3. A fórmula fora do domínio onde foi achada

### 3.1 d = 3, posto 2, coeficientes maiores (início genérico)
| θ | k | ‖k‖₁ | p(n) − ‖k‖₁(n+1) em n = 10, 20, 30, 40 |
|---|---|---|---|
| (1, √2, 3+5√2) | (3, 5, −1) | 9 | −3, **0, 0, 0** |
| (1, √2, 1+4√2) | (1, 4, −1) | 6 | 0, 0, 0, 0 |
| (1, √2, 2+3√2) | (2, 3, −1) | 6 | 0, 0, 0, 0 |
| (1, 2√2, 5√2) | (0, 5, −2) | 7 | 0, 0, 0, 0 |
| (1, √2, 3/2+√2) | (3, 2, −2) | 7 | −21, −11, **0, 0** |
| (1, √2, 3−√2) | (3, −1, −1) | 5 | 0, 0, 0, 0 |
| (1, (1+√2)/2, √2) | (1, −2, 1) | 4 | 0, 0, 0, 0 |
| (2, 3, 5√3) | (3, −2, 0) | 5 | −2, **0, 0, 0** |

Mais os 27 casos de B_p1, mais os 13 casos de posto 2 do log do proponente (p1_bilhar.log), que todos batem com ‖k‖₁(n+1) em n = 12, exceto (3, 5, −1), que só estabiliza depois. **Total: ~48 casos e nenhuma exceção assintótica.**

**O n₀ cresce com os coeficientes.** Com (3, 2, −2), a fórmula só vale a partir de 20 < n₀ ≤ 30. Isto é consistente com um regime transitório até que as palavras "vejam" o reticulado de relações.

### 3.2 Inícios especiais, em (1, √2, 2√2) com k = (0, 2, −1)
O invariante do 2-toro em que a órbita vive é c = k·m mod 1 = 2y − z mod 1.
- **c ≡ 0** (4 inícios, inclusive um sem quinas, m = (0,3; 0,5; 10⁻⁷)): **p(n) = 2(n+1)**.
- c = 0,5 e os genéricos: 3(n+1).

**A complexidade depende do toro-translação**, como no Teorema 2 de BBC ("depends only on y+z", que para θ₀ é c = 2·0 − y − z). A fórmula ‖k‖₁(n+1) é para **c genérico**.

### 3.3 d = 4, posto 2 (duas relações): o que substitui ‖k‖₁?
**Candidato testado:** Pl₁ := Σ |menores 2×2| da matriz 2×4 cujas linhas são uma base das relações inteiras, ou seja, a norma ℓ¹ das **coordenadas de Plücker** do reticulado de relações. Em d = 3 e posto 2, os "menores 1×1" de k dão exatamente ‖k‖₁: é a mesma fórmula.

| θ | base das relações | Pl₁ | p(n) em n = 10, 20, 30, 40 | p − Pl₁(n+1) |
|---|---|---|---|---|
| (1, √2, 2, 2√2) | (2,0,−1,0), (0,2,0,−1) | 9 | 99, 189, 279, 369 | 0, 0, 0, 0 |
| (1, √2, 1+√2, 3) | (1,1,−1,0), (3,0,0,−1) | 9 | 99, 189, 279, 369 | 0, 0, 0, 0 |
| (1, √2, 1+√2, 2+√2) | (1,1,−1,0), (2,1,0,−1) | 7 | 77, 147, 217, 287 | 0, 0, 0, 0 |
| (1, √2, 3, 1+2√2) | (3,0,−1,0), (1,2,0,−1) | **13** | 143, 273, 403, 533 | 0, 0, 0, 0 |
| (1, √2, 2√2, 3√2) | (0,2,−1,0), (0,3,0,−1) | 6 | 66, 126, 186, 246 | 0, 0, 0, 0 |
| (1, √2, 1+√2, 1+2√2) | (1,1,−1,0), (1,2,0,−1) | 7 | 77, 147, 217, 287 | 0, 0, 0, 0 |

**6 de 6 exatos.** O "volume" certo é a norma ℓ¹ das coordenadas de Plücker. Equivalentemente, pela dualidade de Hodge, é a soma dos volumes das projeções do subtoro fecho da órbita sobre os planos coordenados. O ℓ¹ de Plücker é invariante pela escolha da base do reticulado, já que o determinante muda só por ±1, e **é** o volume do zonotopo projetado de forma adequada. Não provei isso, só observei.

Conferido também com **posto 1** (periódico). Na palavra de período v ∈ ℤ^d primitivo, p(n) satura em ‖v‖₁ (o número de cruzamentos por período): (1, 2, 3, 5) dá 11, (1, 2, 3) dá 6, (2, 3) dá 5, todos do log do proponente. Pela dualidade, isso é o ℓ¹ de Plücker do sub-reticulado de posto 1.

### 3.4 d = 4, posto 3 (uma relação): parcialmente
| θ | k | ‖k‖₁ | p − ‖k‖₁(n² + n + 1), n = 8, 10, 12, 14 |
|---|---|---|---|
| (1, √2, √3, 2) | (2, 0, 0, −1) | 3 | 0, 0, 0, 0 |
| (1, √2, √3, √2+√3) | (0, 1, 1, −1) | 3 | +1, +1, +1, +2 |
| (1, √2, √3, 1+√2) | (1, 1, 0, −1) | 3 | −1, −1, −2, −2 |
| (1, √2, √3, 3+√2) | (3, 1, 0, −1) | 5 | −3, 0, 0, 0 |
| (1, √2, √3, 2√2+√3) | (0, 2, 1, −1) | 4 | −1, −3, −7, −11 |

- O termo líder **‖k‖₁·n²** é compatível com tudo.
- As ordens menores **não** fecham com ‖k‖₁(n² + n + 1): há desvios de ±1 a ±2, e −11 crescente num caso.
- Os desvios negativos crescentes são a assinatura de **subamostragem** (3·10⁶ símbolos para ~800 fatores de comprimento 14). Os positivos, como +1 e +2 em (0, 1, 1, −1), **não** são subamostragem: a fórmula do termo de ordem menor é outra.
- O proponente obteve 470 = 3n² + 3n + 2 em n = 12, com 4M e 8M símbolos, para o mesmo θ. Eu obtive 3·157 + 1 = 472.
  - **Atenção:** essa é uma discrepância de 2 **entre os nossos contadores**. Uma possível causa é o ponto inicial (c genérico ou especial). Precisa de checagem cruzada com o mesmo m.
- **Etiqueta:** INCONCLUSIVO para posto 3 em d = 4.
- Hipótese natural: p(n) = Σ_J |Pl_J| · (complexidade de Baryshnikov da projeção J) mais correções de interseção. Não testei.

**Ressalva já conhecida na literatura (log do proponente):** mesmo no posto **pleno** (d = 3, posto 3), direções com relações racionais entre **inversos** 1/θ_i dão p < n² + n + 1 (por exemplo 135 em vez de 157). É a "hipótese mais restritiva que a minimalidade" de Bédaride. Então **o posto sozinho não basta**. A fórmula de Plücker deve precisar de uma hipótese análoga, nenhuma relação entre os inversos, que **não** verifiquei sistematicamente nos casos de posto 2.

## 4. Enunciado da conjectura atualizada

**[observação numérica, ~55 casos]** Para θ ∈ ℝ^d_{>0} com posto r, seja Λ ⊂ ℤ^d o reticulado das relações inteiras (posto d − r). Para início genérico (o invariante c do subtoro genérico) e θ "sem relações degeneradas entre inversos":
- r = 1: p(n) = Pl₁(Λ) para n grande (periódico, com Pl₁ = ‖v‖₁);
- **r = 2: p(n) = Pl₁(Λ)·(n + 1) para n ≥ n₀(θ).** Verificado em d = 3 (~48 casos) e d = 4 (6 casos);
- r = 3 em d = 4: termo líder Pl₁(Λ)·n² compatível, ordens menores em aberto.

- **Relação com a literatura:** é compatível com a cota de Bédaride (≤ C·n) e com a ordem conjecturada por BBC (Θ(n^{r−1})). Dá a **constante explícita** que BBC não dão em geral, e **contradiz** o 4n − 1 de BBC para θ₀.
- **O que a mudaria:** um θ de posto 2 com início genérico e sem degenerescência de inversos fora de Pl₁(n+1), ou a confirmação de que o 4n − 1 de BBC está certo sob a mesma convenção.

**Próximos passos leves:**
1. Checagem cruzada dos dois contadores no mesmo θ e no mesmo m (d = 4, r = 3).
2. Casos de posto 2 **com relações entre inversos**.
3. d = 5, posto 2, para ver se Pl₁ continua valendo.
