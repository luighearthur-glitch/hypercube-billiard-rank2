# Crítico (verificação), P3: literatura decisiva, checagem cruzada e a anomalia

Scripts: `bp3_cruzado.py` e `bp3b_quase.py`, com logs. Rodei um por vez, depois do P2 do proponente, com ≥ 2,5 GB livres e < 500 MB de uso. A tabela está em `testes_status.md`, linhas C11 e C12.

Para ler os PDFs que o WebFetch não decodificava, extraí o texto do PDF que a própria ferramenta guardou no cache, com zlib e só na memória. Não gravei nada na pasta do projeto.

## (1) Literatura

**Bédaride, "Classification of rotations on the torus T²", *TCS* 385 (2007) 214–225, arXiv 1205.5093.**

- A introdução promete "obtain the complexity of a billiard word in the non-totally irrational cases".
- **Teorema 3.1** (p. 8–9 do preprint). Seja α = ω₂/ω₁ e β = ω₃/ω₁:
  1. α, β racionais ⇒ p(n) = C para n ≥ n₀;
  2. α irracional e β racional ⇒ **p(n) ≤ Cn**;
  3. α, β irracionais com 1, α, β ℚ-dependentes ⇒ **p(n) ≤ Cn**;
  4. 1, α, β independentes e 1/α, 1/β, 1 dependentes ⇒ p(n) ~ Cn², com C dado no Corolário 3.6;
  5. **n² + n + 1 em todos os outros casos.**
- **Corolário 3.5:** "two directions in the same plane have the same complexity", isto é, se aω₁ + bω₂ + cω₃ = 0 para ambas, então p(n, ω) = p(n, θ).
- **Proposição 4.4** (p. 12). A prova reduz o caso a um fluxo linear num polígono de lados opostos paralelos e aplica Hubert (Lema 2.25). Conclui "the complexity only depends on the polygon. Hence it only depends on a, b, c". **Não dá a constante.**

**Conclusão:**
- A forma "depende só da relação inteira" e o crescimento linear **estão provados** (Bédaride 2007).
- **A constante explícita ‖k‖₁ (e, em d = 4, o ℓ¹ de Plücker) não aparece** no enunciado nem na prova que li. A nossa fórmula é **compatível** com o Corolário 3.5 (‖k‖₁ só depende do plano) e o **refina**, dando o valor de C.
- O arXiv 1203.4350 (RCD 2003) e o *Discrete Math.* 2009 tratam o caso totalmente irracional. O 2009 está restituído em Vivion como Prop. 2: fórmula de Baryshnikov Σₖ k!·C(n,k)·C(d−1,k), sob a hipótese (|) **"para quaisquer três letras i, j, k, os números θᵢ⁻¹, θⱼ⁻¹, θₖ⁻¹ são ℚ-independentes"**.
- Barro–Bédaride–Cassaigne 2026 continuam o único trabalho com constante explícita, e só para θ₀. O 4n − 1 deles diverge da nossa medida, 4n + 4 (B_p2).

**Ressalva:** a observação de Bédaride de que a complexidade "não depende do ponto inicial" (Lema 2.25, sobre polígonos) é para início genérico. No cubo, os inícios especiais (o subtoro c ≡ 0) dão outro valor: medimos 2(n+1) em vez de 3(n+1), e BBC acham 6 valores.

## (2) Checagem cruzada 472 × 470, em (1, √2, √3, √2+√3)

- **Mesmo m** = X0 do proponente (0,1234567891; 0,2718281828; 0,3141592653; 0,5772156649). O gerador dele (cópia fiel de `word()` do p1_bilhar.py) e o meu produzem **palavras idênticas** nos primeiros 300 mil símbolos.
- **p(10, 11, 12) = 332, 398, 470** no meu contador com 4M e com 8M símbolos, e a ocorrência mínima dobra (9 → 17), o que indica convergência.
- **Ninguém errou:** a diferença é o **ponto inicial**.

  | m | p(10, 11, 12) | ocorrência mínima |
  |---|---|---|
  | X0 | 332, 398, 470 | 9 → 17 |
  | (0,71; 0,13; 0,52; 0,38) | 331, 396, 467 | 1, ou seja, subamostrado |
  | (0,05; 0,91; 0,44; 0,27) | 326, 390, 460 | 117 |
  | o m aleatório do B_p2 | 472 | — |

- **Nenhum m dá 3(n²+n+1) = 471.**

**Consequência:** no posto 3 em d = 4, p(n) **depende do ponto inicial**, pelo invariante c = k·m mod 1 do 3-subtoro, além do possível efeito de subamostragem. **A generalização K·P₂(n) do proponente não vale como fórmula exata para posto 3.** Só o termo líder ≈ ‖k‖₁·n² é compatível. Etiqueta: **[observação]**, com o posto 3 **em aberto**.

## (3) A anomalia (1, √2, √3, √5): 349/505 contra 358/529

**A hipótese (|) vale formalmente:** os inversos 1, √2/2, √3/3, √5/5 são ℚ-independentes três a três. Pela Prop. 2 (Bédaride 2009, via Vivion), o certo seria **358 e 529**.

**Mas há uma quase-violação de (|):**

  **−1/√2 + 2/√3 − 1/√5 = 0,0004** (busca com |kᵢ| ≤ 4)

Com uma relação entre inversos quase exata, algumas células da partição por fatores ficam com medida minúscula.

| Direção | p(6, 7, 8) | Baryshnikov | menor quase-relação entre inversos |
|---|---|---|---|
| (1, √2, √3, √5) | 229, **349**, 505 | 229, 358, 529 | **0,0004** |
| (1, ∛2, ∛3, ∛5) | 229, 356, 519 | | 0,0026 |
| (1, √2, √3, √5 + 0,05) | 229, 353, 516 | | 0,0029 |
| (1, √2, π, e) | 229, **358**, 527 | | 0,0045 |
| (1, √2, √3, √7) | 229, **358**, 527 | | 0,0084 |

- **A ocorrência mínima de um fator é 1**, mesmo com L = 12M, para (1, √2, √3, √5) em n = 7 e 8. Os fatores que faltam têm frequência ≪ 10⁻⁷. Por isso p(7) = 349 não muda entre 4M, 8M e 12M: a estabilidade entre L e 2L **não prova** convergência quando os fatores ausentes são tão raros.
- **Leitura [modelo, sustentado por 5 direções]:** o déficit cresce quando a quase-relação entre inversos fica menor. Isso não é contraexemplo a Baryshnikov/Bédaride. É **subamostragem induzida pela proximidade da exceção (|)**, a mesma aproximação diofantina da fase 1, agora nas razões dos inversos.
- **O que mudaria isto:** calcular de forma **exata** (geometria das células, não amostragem) os 358 fatores de comprimento 7 de (1, √2, √3, √5). Se só existirem 349, a hipótese (|) não basta e seria preciso uma condição quantitativa. Não fiz.
- **Lição de método para os dois contadores:** reportar sempre a **ocorrência mínima** dos fatores. A comparação L contra 2L não basta.

## Situação da conjectura depois do P3
- **Posto 2** (d = 3 e 4, início genérico): **p(n) = Pl₁(Λ)·(n+1)**. Cerca de 55 + 19 casos sem exceção. Na literatura, a forma qualitativa (linear, dependendo só da relação) é teorema de Bédaride 2007. A constante explícita é **nova**, até onde li, e conflita com o 4n − 1 de BBC para θ₀.
- **Posto 3** (d = 4): depende do início e/ou está subamostrado. Fórmula exata em aberto.
- **Hipótese adicional necessária:** no posto 2, deve-se excluir o análogo da condição (|) entre os inversos. Isso não foi testado sistematicamente.
