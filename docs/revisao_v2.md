# Revisão de `nota_bilhar_v2.md` (agente A como revisor, 27/11 ~06:32)

Li o texto inteiro da v2, em modo só leitura, sem editar o original. Tentei derrubar o Lema 1 (completude) e os Passos 3, 4, 6 e 7 do Lema 3.

## Lema 1 (completude e descrição das descontinuidades)

**Veredito: correto. Não achei caso esquecido.**

- **Completude.** Os instantes dos cruzamentos são funções contínuas da posição de x. A sequência lida por w_n só muda de duas maneiras:
  - (i) dois instantes se igualam, o que exige um canto no segmento;
  - (ii) um instante passa por 0, o que significa que x é uma cópia.

  A janela é definida pela **contagem** de cruzamentos, e não pelo tempo, então não há um terceiro mecanismo. Famílias paralelas não se cruzam (G0), uma família não se cruza consigo mesma, e pontos triplos estão excluídos (G1).
- **Indexação.** Se x = z₋m(Q), então x ocupa a posição 1, os pontos z₋m+1 … z₋₁ ocupam as posições 2…m, e o par do canto ocupa as posições **m+1 e m+2**. A v2 está certa, e a v1 estava errada.
- **Genuinidade.**
  - Pontos de profundidade m ≥ 1 são **sempre** descontinuidades genuínas, porque trocam duas letras diferentes (i ≠ j).
  - As cópias podem não ser genuínas exatamente quando z₁ = … = z_{n−2} = j. A v2 está certa.
  - Isso não afeta a cota p(n) ≤ #arcos.
- **Distinção dos pontos.** Um ponto de profundidade m de P que fosse cópia de outro canto R poria P e R na mesma linha, o que (G2) proíbe. Então |D_n| = K(n+1) vale.

## Lema 3

- **Passo 1 (x = x′). Correto,** com uma ressalva de redação: a subsequência tem de fixar o **lado** de aproximação de uma vez por todas, por um argumento diagonal em m. O texto diz isso só implicitamente.
- **Passo 3 (sem cópias em J_n para n grande). Correto.**
  - Como são finitas cópias (2K), alguma aparece infinitas vezes.
  - J_n encolhe até x, e os extremos x_n e x′_n não são cortes, logo ficam de lados opostos da cópia.
  - Os limites laterais da codificação numa cópia são l l′ z₁ z₂ … e l z₁ z₂ …. Pela condição (G2), a trajetória do canto depois do par não passa por outros cantos, então os limites existem. A igualdade dos dois exige que z_k = l′ para todo k, o que contradiz ω_l > 0.
  - **Não achei falha.**
- **Passo 4 (posição mínima). Correto.**
  - Seja k − 1 a profundidade mínima. Os pontos de profundidade k − 2 não existem, por minimalidade. Os de profundidade ≥ k não tocam a posição k.
  - Cada corte de profundidade k − 1 troca i e j na posição k, com i ≠ j, e portanto **muda** a letra.
  - Para a letra voltar ao valor inicial são necessárias **pelo menos duas** mudanças.
  - Observação: entre dois cortes mínimos consecutivos pode haver vários cortes de profundidade maior. Isso não afeta o argumento.
- **Passo 6 (continuidade de T^{k−1} em I). Correto.** As descontinuidades de T^{k−1} são as cópias e os pontos de profundidade ≤ k − 1. O ponto de profundidade exatamente k − 1 também é descontinuidade, porque o k-ésimo elemento da janela salta entre as cópias P^i e P^j, que estão em circunferências diferentes. I exclui os três tipos. A preservação de ν é padrão: é o fluxo transversal de um fluxo linear que preserva área.
- **Passo 7 (extremos). Correto.** A partir de d = z₋(k−1)(P), o (k−1)-ésimo cruzamento seguinte está na posição k, que é o **primeiro** elemento do par do canto. Então o limite lateral de T^{k−1} em d é uma **cópia** de P, e não z₁(P). Isso resolve o ponto (iii) que a v2 pede para conferir.
- **Passo 8. Correto.** δ > 0 porque as cópias são finitas e cantos distintos são pontos distintos. Observação: T^{k−1}(I) é curto, então não dá a volta na circunferência, e o comprimento entre os extremos é ν(I).

## Pontos menores (sem efeito na conclusão)

1. **Complemento do Lema 2.** O argumento "complexidade limitada implica finitas palavras eventualmente periódicas" deve citar Morse–Hedlund ou Coven–Hedlund para a cota de pré-período e período.
2. **Existência de n_c.** A densidade das órbitas para trás dos cantos em cada circunferência vem da minimalidade do mapa de retorno. É padrão, mas merece uma linha de justificativa.
3. **Escopo.** A v2 trata o cubo, e o Lema 1 usa (G1), isto é, não há pontos triplos. Para os **prismas**, onde há pontos com μ ≥ 3, o Lema 1 precisa de uma versão com μ cópias e ordens σ e σ inversa, e o Passo 4 precisa tratar a troca de um bloco de μ letras. **Isso não está coberto pela v2.**

## Veredito

**Não consegui derrubar o Lema 1 nem os Passos 3, 4, 6 e 7.** A correção do furo da v1 (indexação m+1, m+2 e o tratamento separado das cópias) está feita de forma consistente. **A prova da v2 parece completa para o cubo de posto 2 sob (G).**

Isso é revisão por IA, **não substitui uma revisão humana**. As três verificações que a própria v2 pede ((i) completude, (ii) ν, (iii) extremos) passaram.

## Erro de índice encontrado na Observação do §3 da v2

Na v2 está escrito que uma cópia P^i é não genuína quando "z₁ = … = z_{n−2} = j". Comparando posição a posição as duas palavras do Lema 1(b):
- de um lado, i j z₁ … z_{n−2};
- do outro, i z₁ … z_{n−1}.

Elas coincidem se e só se **z₁ = z₂ = … = z_{n−1} = j**, ou seja, n − 1 letras e não n − 2. É um deslize de índice, **sem efeito** na prova: o Passo 3 usa a forma infinita, que está correta.

## Previsão registrada ANTES do teste V2 (06:32:32, relógio do PC)

**Teste:** `V2_teste.py`, a rodar depois do F5. Defino N_ng(n) como o número de cópias de canto não genuínas no comprimento n, isto é, cópias P^l cuja linha satisfaz z₁ = … = z_{n−1} = l′. Calculo e(n) = #cortes − #palavras pelo método de amostragem nas circunferências, o mesmo de `p2_celulas.py`.

- **H1 (forte):** e(n) = N_ng(n) para todo n ≥ 3.
- **H2 (fraca):** e(n) ≥ N_ng(n), e as duas se anulam a partir de n₀.
- **H3 (pedida pela sessão explicadora):** para n ≥ n₀ não há coincidências de nenhum tipo.

**Casos (cubo d = 3, direções já contadas):** (1, √2, 2√2) com K = 3; (1, √2, 1+3√2) com K = 5; (1, √2, 3+5√2) com K = 9. O B1 dos prismas **fica de fora**, porque tem um ponto com μ = 4 e (G1) falha. Lá a v2 não se aplica.

**Queda:**
- H1 cai se e(n) ≠ N_ng(n) em algum n ≥ 3 de algum caso. Nesse caso há coincidências de outro tipo, entre arcos não vizinhos.
- H2 cai se e(n) < N_ng(n).
