# Crítico (verificação independente), P1: p(n) do bilhar no cubo com direção parcialmente ressonante

Scripts:
- `bp1_contador.py`, `bp1b_relacoes.py`, `bp1c_ngrande.py`, com logs `bp1_*.log`. Cada um leva poucos segundos e usa < 150 MB. Rodei um por vez, antes de o P1 do proponente começar.
- `bp2_greene_preparado.py`: **preparado, não rodado**.

A tabela é `testes_status.md`, linhas C8 e C9.

## (a) Literatura: o que já existe

| Trabalho | O que prova | Hipótese sobre a direção θ ∈ ℝ³ (ou ℝ^d) |
|---|---|---|
| Arnoux, Mauduit, Shiokawa, Tamura, *Bull. SMF* 122 (1994) 1–12 | p(n) = n² + n + 1 no cubo | totalmente irracional, **mais uma condição extra**. A hipótese original tinha um erro, corrigido por Bédaride |
| Baryshnikov, *CMP* 174 (1995) 43–56 | fórmula fechada no hipercubo, de grau d−1 | totalmente irracional ("genérica") |
| Bédaride, *Regul. Chaotic Dyn.* 8 (2003) 97–104 (arXiv 1203.4350, **"Billiard complexity in rational polyhedra"**) | nova prova do caso AMST e extensão a alguns poliedros racionais | totalmente irracional. **Não trata o caso ressonante** |
| Bédaride, *Discrete Math.* 309 (2009) 2053–2066, "Directional complexity of the hypercubic billiard" (https://www.irisa.fr/JM06/Papers/Bedaride.pdf) | fórmula exata, ordem n^{d−1} | coordenadas ℚ-independentes mais uma condição sobre ternas de letras |
| Bédaride–Hubert, *Ann. Inst. Fourier* 57 (2007) 719–738 (arXiv 1109.6410) | complexidade **global**, de ordem n^{3d−3} | não é a complexidade direcional |
| Bédaride (ref. [9] de BBC) | **direções não minimais: p(n, θ) ≤ C·n** | posto < 3 |
| **Barro, Bédaride, Cassaigne, arXiv 2602.06408 (fev. 2026)**, "Language of a non-minimal billiard trajectory inside a cube" | para **θ₀ = (1/2, 1/φ, 1/φ²)**, de posto 2: complexidade de uma trajetória **linear**, dependendo só de y+z do ponto inicial, com **6 valores** possíveis. "Para quase todo m" na face X=0, **p(n) = 4n − 1**. Casos especiais: 2n+3 em m = (0, 1/2, 1/2) e 2n+8 em m = (0, 0, 2−φ). A língua da **direção** inteira é ~((4+φ)/6)·n². Teorema 4: posto 2 ⇒ p(n, m, θ) ≤ C·n. **Conjectura:** no hipercubo com d ≥ 4, p(n, m, θ) = Θ(n^{dim V_θ − 1}) | uma direção específica, "generalizável" para (r, 1/φ, 1/φ²) com r racional (detalhes deixados ao leitor) |

**Resposta a (a).**
- A **ordem** de crescimento no caso parcialmente ressonante é conhecida no cubo (linear, Bédaride) e **conjecturada** para d ≥ 4 (Θ(n^{posto−1}), BBC 2026). Isto é exatamente a "observação" do proponente em A_r9, e já está na literatura como conjectura.
- Uma **fórmula exata em geral** (constante dependente da relação inteira) **não existe** na literatura que encontrei. Só existe para uma direção específica (θ₀).
- A complexidade **depende do ponto inicial** (6 valores para θ₀). Portanto uma "fórmula de p(n)" só pode ser enunciada para início **genérico**, ou para a língua da direção inteira, que é quadrática mesmo com posto 2.

## (b) Contador independente: resultados

**Método** (diferente do a9_check):
- Desdobramento: a reta x(t) = m + tθ em ℝ³, com a letra i quando a coordenada i cruza um inteiro.
- Os tempos de cruzamento são progressões aritméticas, juntadas por argsort.
- p(n) é contado por códigos de base 3 até n = 16, ou por hash rolante duplo (uint64) até n = 60.
- Palavras de 4·10⁵ a 3·10⁶ símbolos.
- As quinas (cruzamentos simultâneos) são detectadas e contadas.

| Caso | p(n) obtido | Referência | Veredito |
|---|---|---|---|
| (1, √2, √3), posto 3 | 3, 7, 13, 21, …, 157 = n² + n + 1 | AMST | ✔ |
| **(1, √2, 2√2), início genérico (2 inícios + 3 aleatórios)** | **3n + 3** para n ≥ 3 (até n = 60: 183 = 3·60 + 3) | A_r9 do proponente | ✔ **confirma 3n+3** |
| (1, √2, 1+√2), genérico | 3n + 3 para n ≥ 4 | A_r9 | ✔ |
| (1, √2, 2√2), m = quina + ε | 2n + 3, mas com **113.296 cruzamentos quase simultâneos** | — | início degenerado, codificação mal definida. **Mostra a dependência do ponto inicial** |
| θ₀ de BBC, m = (0, 1/2, 1/2) | **2n + 3** para n ≥ 2 | BBC Prop. 3: 2n+3, n ≥ 2 | ✔ **exato** |
| θ₀ de BBC, m = (0, 0, 2−φ) | **2n + 8** para n ≥ 8 | BBC Prop. 2: 2n+8, n ≥ 8 | ✔ **exato** |
| **θ₀ de BBC, início genérico (3 pontos da face X=0)** | **4n + 4**, estável de n = 7 até n = 60 | BBC Teorema 2: **4n − 1** | ✘ **discrepância de 5** |

**Sobre a discrepância.** O meu contador reproduz **exatamente** os dois casos especiais de BBC, o que valida a codificação. No caso genérico obtenho 4n+4 de forma estável, e não 4n−1.

Erro de amostragem só poderia **reduzir** a contagem, não aumentá-la. Fatores espúrios por erro numérico não dariam uma constante estável igual em três inícios e em n = 7…60.

Hipóteses:
- (i) o meu "genérico" não é genérico no sentido deles (improvável: três pontos sorteados);
- (ii) a definição de ℒ_m difere (unilateral × bilateral, ou o uso da recodificação Φ);
- (iii) há um erro no enunciado do artigo.

Eu li o texto pela versão HTML, que dá literalmente "p(n,m,θ0)=4n−1 for every large enough integer n" e "ℒ′_m has complexity 4n+2, n ≥ 2". **Precisa de verificação humana no PDF.** Se o usuário quiser, um e-mail aos autores resolveria; isso é decisão dele.

### Conjectura empírica nova
Num cubo 3D com direção de posto 2, seja k ∈ ℤ³ a relação inteira primitiva (k·θ = 0). Para início genérico, conjecturo:

  **p(n) = ‖k‖₁ · (n + 1)   para n ≥ n₀.**

Teste (`bp1b_relacoes.py`): 9 direções × 3 inícios aleatórios, n até 16. **Todas exatas.**

| θ | k | ‖k‖₁ | p(n) observado (n = 11…16) |
|---|---|---|---|
| (1, √2, 2√2) | (0, 2, −1) | 3 | 36…51 = 3(n+1) |
| (1, √2, 1+√2) | (1, 1, −1) | 3 | 3(n+1) |
| (2, √2, 2+√2) | (1, 1, −1) | 3 | 3(n+1) |
| θ₀ = (1/2, 1/φ, 1/φ²) | (2, −1, −1) | 4 | 4(n+1) |
| (1, √2, 3√2) | (0, 3, −1) | 4 | 4(n+1) |
| (1, √2, 2+√2) | (2, 1, −1) | 4 | 4(n+1) |
| (1, √2, 1+2√2) | (1, 2, −1) | 4 | 4(n+1) |
| (1, √2, 3+√2) | (3, 1, −1) | 5 | 5(n+1) |
| (1, 2√2, 3√2) | (0, 3, −2) | 5 | 5(n+1) |

- **Etiqueta: [observação numérica, 27 casos], sem prova.**
- É compatível com a cota de Bédaride (≤ C·n) e com a ordem conjecturada por BBC (Θ(n^{posto−1})).
- **Contradiz** o 4n−1 de BBC para θ₀, se o enunciado deles estiver certo e a nossa codificação for a mesma.
- **O que a mudaria:** um único θ de posto 2 com início genérico fora de ‖k‖₁(n+1), ou a confirmação de que o 4n−1 de BBC está correto com a mesma codificação. Neste segundo caso, o erro seria meu e a conjectura teria de ser reformulada.
- **Interpretação possível (não provada):** o fecho da órbita é um 2-toro {k·x ≡ c}. Os planos coordenados o cortam em curvas, e a complexidade linear de uma translação de 2-toro codificada por essas curvas tem inclinação igual ao número de "componentes de corte", que aqui seria ‖k‖₁. A contagem ingênua de componentes por gcd **não** dá ‖k‖₁ (para k = (0, 2, −1) dá 4), então o mecanismo está em aberto.

**Próximos passos sugeridos (leves):**
1. Cruzar com a tabela do proponente (A_p1, que estava RODANDO quando escrevi). Basta comparar a constante nos casos em comum.
2. Testar as **direções de posto 2 em d = 4** e os casos **de posto 3 em d = 4**, onde a forma natural seria um polinômio de grau 2 com coeficientes dependentes do reticulado das relações. Uma generalização candidata: "volume" de um politopo ou soma de normas ℓ¹ de menores de Plücker do reticulado de relações. É **especulação**.
3. Checar no PDF de BBC a definição de ℒ_m e o "4n−1".

## (c) Prioridade 2: teste de Greene preparado (não rodado)

`bp2_greene_preparado.py` (compila; não executei):
- Mapa padrão com 2 harmônicos: y' = y − (k/2π)[sin 2πx + ε sin 4πx], x' = x + y'. Parâmetros ε ∈ {0; 0,1; 0,3}.
- Para cada ε, bissecção em k (20 passos). "Há círculo" é decidido por órbitas com **média de Birkhoff ponderada** de convergência rápida (peso exp(−1/(t(1−t))), comparação entre N e N/2), a partir da linha de simetria x = 0.
- No k_c encontrado, imprime os ω das órbitas regulares e suas **frações contínuas**, **sem restringir a nobres**.
- **Controle:** com ε = 0 deve sair k_c ≈ 0,9716 e ω com cauda de 1s (Greene).
- **Custo:** com ITER = 2·10⁴ e NORB = 50 (versão de medida), deve levar minutos e usar memória desprezível. Escalar só depois.
- **Ressalva:** o critério "erro < tol" é heurístico. Sander–Meiss usam a taxa de convergência em dígitos, e a bissecção pode errar perto de k_c. É uma versão de exploração, não um resultado.

## Resumo
- **(a)** A ordem é conhecida (linear em d = 3, Bédaride) e conjecturada em geral (Θ(n^{posto−1}), BBC 2026). Uma fórmula exata geral não aparece na literatura.
- **(b)** Confirmo o 3n+3 do proponente e os casos especiais de BBC. Encontrei uma **discrepância** com o caso genérico de BBC (4n+4 contra 4n−1) e uma **conjectura empírica** p(n) = ‖k‖₁(n+1), com 27 de 27 casos.
- **(c)** Greene está pronto para rodar.
