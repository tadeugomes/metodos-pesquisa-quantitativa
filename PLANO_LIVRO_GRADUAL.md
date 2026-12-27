# Plano: a disciplina como livro gradual, aula a aula

Métodos e Técnicas de Pesquisa Quantitativa, Administração/UFMA. Proposta de 26/12/2026, à espera de aprovação.

Aprovado, este plano substitui a sequência de aulas do `PLANO_REFORMULACAO.md` (versão 3). As decisões
daquele plano continuam valendo, salvo as que a seção 7 altera.

## 1. O problema

Os alunos têm muita dificuldade na estatística. O material atual é correto e detalhado, mas sobe degraus
altos demais. O que a leitura dos dezesseis decks mostrou:

| Achado | Onde | Efeito no aluno |
|---|---|---|
| **Ideias novas demais no mesmo dia** | Encontro 4: amplitude, desvio médio, variância, desvio padrão, CV, quartis, histograma, escore z e assimetria. Encontro 11: erros I e II, poder e cinco testes. Encontro 13: Pearson, Spearman, log, R², regressão simples, múltipla e logística | Não há tempo de firmar uma ideia antes da próxima |
| **Falta o degrau da probabilidade** | A curva normal só aparece como ressalva no encontro 4 e já é usada no 7. O valor-p, que é uma probabilidade, chega no 10 sem que o tema tenha tido aula | O valor-p vira regra decorada: "menor que 0,05, rejeita" |
| **Medidas fora de ordem** | Risco relativo e razão de chances no encontro 6; a razão de chances só é retomada no 13 | O aluno encontra o difícil antes da base |
| **A fórmula vem antes do exemplo** | Na estrutura de dez elementos, a notação é o 3º e o exemplo resolvido é o 5º | O símbolo chega antes do que ele representa |
| **O primeiro teste é um caso difícil** | Encontro 10: o teste não rejeita H0, embora a diferença exista (erro tipo II) | A exceção é ensinada junto com a regra |
| **O aluno lê, mas não mexe** | Nenhum dos dezesseis decks tem experimento interativo | A variação de amostra para amostra, que é movimento, é explicada por texto |
| **A mesma gasolina tem duas médias** | R$ 6,13 no encontro 4 (4.816 coletas) e R$ 5,97 do 6 em diante (236 postos). No encontro 4, a tabela chama coletas de "postos" e diz que cada linha é um posto em um mês, mas há até 5 coletas por posto no mesmo mês | O aluno atento conclui que errou |

## 2. O que trazer da disciplina de TIC

Na DECC0294, os decks viraram um livro em Quarto que também é a apresentação. Aqui entram:

- **Uma fonte, duas saídas:** cada capítulo é lido como livro e projetado como aula.
- **O percurso do capítulo:** caso, aposta, experimento, conceito, decisão de gestão e desafio.
- **Simuladores que o aluno manipula** no navegador, sem instalar nada.
- **Animações em Blender** para mostrar o mecanismo de um conceito, com os objetos e scripts já criados lá.
- **Uma atividade prática por capítulo**, com as linhas "Previ" e "Vi" e conferência automática.
- **O visual**, com cores de sentido fixo, e as regras de escrita: sem datas nem notas ao professor.

Uma diferença:

- **A prática continua no Colab.** A turma não programa e os notebooks já funcionam. O opencode somaria uma
  ferramenta nova à parte mais difícil da disciplina.

## 3. As regras da progressão

1. **No máximo três ideias novas de estatística por aula.** O resto é retomada e uso.
2. **Nada é usado antes de ser ensinado.** Cada capítulo abre dizendo de que ideia anterior precisa.
3. **Primeiro ver, depois nomear, por último a fórmula.**
4. **Primeiro a base pequena, depois a real.** Doze lojas de uma rede fictícia, que cabem inteiras na tela,
   acompanham o livro todo. Só depois a mesma ideia vai para ANP, CEMPRE ou CVM.
5. **Uma unidade de análise por base.** A gasolina é sempre o preço médio de cada um dos 236 postos.
6. **Cada aula começa recuperando a anterior,** com três perguntas curtas, e termina com três de "posso seguir?".
7. **O primeiro exemplo é sempre o caso claro.** A exceção vem depois, numa tela "Atenção".

### A escada de cada conceito

| Degrau | O que o aluno encontra | Exemplo: desvio padrão |
|---|---|---|
| 1. Caso | Uma pergunta de gestão | Duas turmas têm média 5. Aprenderam do mesmo jeito? |
| 2. Aposta | Ele prevê antes de ver | Qual turma tem notas mais espalhadas? |
| 3. Cena e simulador | Ele vê o mecanismo e depois mexe | Vê as notas se afastarem do centro; no simulador, afasta duas notas e a média fica |
| 4. Nome | Definição, com fonte | "Desvio padrão" é o nome do que ele acabou de ver |
| 5. Conta aberta | O número surge passo a passo na tela | Distâncias, quadrados, média, raiz: 2,96 e 0,56 |
| 6. Fórmula | A notação resume a conta já feita | Cada símbolo aponta para um passo |
| 7. Base real | A mesma ideia em dado oficial | O preço médio nos 236 postos |
| 8. Frase e decisão | O que dizer, o que não dizer e o que muda na gestão | Que turma precisa de atendimento individual? |
| 9. Atenção | O erro comum e o seu mecanismo | Comparar desvios de escalas diferentes |

A conta aberta é feita pela página. A regra de não calcular à mão continua.

## 4. A sequência, aula a aula

Cada aula responde a uma pergunta, e cada pergunta nasce da resposta anterior.

### Parte 1. Descrever o que se tem

| Aula | Pesquisa | Estatística (ideias novas) | Experimento | Ao sair, o aluno responde |
|---|---|---|---|---|
| **1** | O que é pesquisa quantitativa | Linha e coluna; contagem; porcentagem e seu denominador | Trocar o denominador e ver a porcentagem mudar | "30% de quê?" |
| **2** | Do conceito à variável | Tipos de variável; tabela de frequência; ponto percentual | Arrastar variáveis para o tipo certo e ver quais gráficos servem | "Que tabela esta variável permite?" |
| **3** | Problema e objetivos | Mediana; média; média ponderada (a moda entra como leitura da tabela da aula 2) | Puxar um valor extremo: a média anda, a mediana fica | "Qual das duas representa o grupo?" |
| **4** | Fontes e qualidade do dado | Distância até a média; desvio padrão; coeficiente de variação | Espalhar as notas sem mexer na média | "Os casos são parecidos entre si?" |
| **5** | Hipóteses e matriz de amarração | Histograma; quartis e boxplot; assimetria | Mudar as classes e ver a forma mudar | "Onde este caso está no conjunto?" |
| **6** | **AV1** na primeira metade; delineamentos na segunda | Nenhuma | Classificar pesquisas pelo desenho | "Este desenho autoriza falar em causa?" |

### Parte 2. Da amostra à população

| Aula | Pesquisa | Estatística (ideias novas) | Experimento | Ao sair, o aluno responde |
|---|---|---|---|---|
| **7** | Questionário, escala Likert e ética da coleta | Probabilidade como frequência; curva normal; escore z | Repetir um sorteio 10, 100 e 1.000 vezes | "Isto é comum ou raro?" |
| **8** | População, cadastro e as técnicas de sorteio | Parâmetro e estimativa; a estimativa muda a cada sorteio | Sortear postos no mapa e anotar cada média | "Por que duas amostras dão números diferentes?" |
| **9** | O plano de amostragem do projeto | Erro padrão; intervalo de confiança; tamanho da amostra | Cem amostras, cem intervalos: contar os que acertam | "Qual é a margem deste número?" |
| **10** | **AV2** na primeira metade; da pergunta à hipótese na segunda | Hipótese nula e alternativa | Embaralhar os grupos: e se fosse só acaso? | "O que eu veria se não houvesse diferença?" |

### Parte 3. Comparar, relacionar e comunicar

| Aula | Pesquisa | Estatística (ideias novas) | Experimento | Ao sair, o aluno responde |
|---|---|---|---|---|
| **11** | Comparar dois grupos | Valor-p; nível de significância; teste t de duas amostras | Embaralhar mil vezes e localizar a diferença observada | "O acaso explicaria esta diferença?" |
| **12** | Comparar categorias e escolher o teste | Contagem esperada e qui-quadrado; erros tipo I e II; mapa de escolha | Mexer no limite de decisão e ver um erro virar o outro | "Que teste responde à minha pergunta?" |
| **13** | Associação não é causa | Correlação; reta de regressão; R² | Ajustar a reta à mão e ver o erro cair | "Quanto y muda quando x aumenta 1?" |
| **14** | **AV3**: relatório e apresentação | Nenhuma | — | "O que o meu dado autoriza dizer?" |
| **15** | **Prova final** | Nenhuma | — | — |

A aula inaugural continua como abertura do livro, reduzida ao projeto de pesquisa e ao mapa da disciplina.

### Cenas e simuladores

Os dois têm papéis diferentes e aparecem nesta ordem:

- **A cena em Blender mostra o mecanismo.** Dura de 10 a 12 segundos e entra quando a ideia pode ser vista como
  coisa física: peso, distância, queda, sorteio.
- **O simulador deixa testar.** Usa os mesmos objetos e cores da cena, com um ou dois controles, e responde à
  aposta que o aluno fez antes.

| Aula | Cena em Blender | Simulador no navegador |
|---|---|---|
| **1** | — | Trocar o denominador e ver a porcentagem mudar |
| **2** | Fichas de lojas caem em caixas, e as caixas viram a tabela de frequência | Levar cada variável ao seu tipo e ver que gráficos servem |
| **3** | A média como ponto de equilíbrio de uma gangorra; um peso distante a desloca | Puxar um valor extremo: a média anda, a mediana fica *(adapta o da TIC)* |
| **4** | Notas presas ao centro por elásticos; cada distância vira um quadrado, e o quadrado médio volta a ser um lado | Espalhar as notas sem mexer na média |
| **5** | Blocos se empilham em faixas e formam o histograma | Mudar o número de classes e a cauda, com o boxplot ao lado |
| **7** | Bolinhas caem por pinos e formam a curva normal (tabuleiro de Galton) | Repetir um sorteio 10, 100 e 1.000 vezes; mover o z e ver a área |
| **8** | Uma urna de postos: cada punhado sorteado dá uma média diferente | Sortear por técnica e comparar as estimativas *(adapta o da TIC)* |
| **9** | As médias dos punhados se empilham num monte mais estreito que o dos dados | Cem amostras, cem intervalos; mudar n e ver a largura |
| **10 e 11** | Cartas de dois grupos são embaralhadas e redistribuídas: a diferença que surge é só acaso | Embaralhar mil vezes e localizar a diferença observada: a fração além dela é o valor-p |
| **12** | — | Mover o limite de decisão e ver um erro virar o outro *(adapta o da TIC)*; mudar a tabela e ver o qui-quadrado |
| **13** | A reta presa aos pontos por molas procura a posição de menor tensão | Ajustar a reta e ver a soma dos quadrados cair |

São nove cenas. As aulas 1 e 12 ficam sem cena porque a ideia é comparação de números, que o simulador mostra
melhor. As aulas 6, 14 e 15 não têm estatística nova.

Regras para não confundir o aluno:

1. **Gráfico de dados é sempre 2D.** O 3D mostra objetos, nunca eixos com valores, porque a perspectiva
   distorce a comparação.
2. **A cena não inventa resultado.** As posições das bolinhas, punhados e cartas saem de um sorteio com semente,
   calculado pelo script.
3. **A analogia tem limite declarado.** Exemplo: nas molas da aula 13, só conta a distância vertical.
4. **Cor com sentido fixo:** azul é a população, âmbar é a amostra, coral é o acaso e verde é o valor verdadeiro.
   A cor vem sempre com rótulo.
5. **Todo simulador funciona** com mouse, toque e teclado, cabe na tela projetada e no celular, e tem um botão
   que volta aos dados do exemplo.
6. **Toda cena tem imagem fixa e explicação escrita** na mesma tela, para impressão e para quem não vê o vídeo.

## 5. O que muda de profundidade

A ementa cita estes temas, por isso nenhum some. Cada um recebe uma tela de reconhecimento na aula, com a
pergunta que responde e uma saída já interpretada, e um capítulo de **aprofundamento** no fim do livro. As
avaliações só cobram o núcleo. O aprofundamento é usado por quem precisar dele no projeto.

| Tema | Reconhecimento | Aprofundamento |
|---|---|---|
| t pareado, t de uma amostra, ANOVA e testes de postos | Aula 12, no mapa de escolha | "Outros testes" |
| Regressão múltipla e logística, escala log, Spearman | Aula 13, ao fim | "Outros modelos", ligado ao caso de People Analytics |
| Coorte, caso-controle, risco relativo, razão de chances | Aula 6, no mapa de delineamentos | "Outros delineamentos" |
| Alfa de Cronbach e correção para população finita | Aulas 7 e 9 | "Medir e sortear com mais precisão" |

## 6. A prática

- Um notebook por aula, reaproveitando os atuais, com três ou quatro testes de "Previ" e "Vi".
- A previsão é feita no livro, antes de abrir o notebook, que continua pré-executado e com `conferir`.
- O projeto individual recebe uma peça por aula, com a ideia ensinada naquele dia.
- As três avaliações mantêm formato e peso. AV1 e AV2 passam a ocupar meia aula, com questões reduzidas.

## 7. Decisões anteriores que este plano altera

| Decisão da versão 3 | Hoje | Proposta |
|---|---|---|
| 5. Regressão logística no Módulo IV | Ensinada inteira no encontro 13 | Reconhecimento na aula 13 e aprofundamento |
| 7. Encontro 4 com 120 minutos de estatística | Dispersão e forma no mesmo dia | Duas aulas, 4 e 5 |
| 9. Pesos da AV2: 40, 35 e 25% | Nove questões no encontro 9 | Mesmos pesos, menos questões, na aula 10 |
| 10. Intervalo com n = 30 no encontro 10 | Retomada e teste no mesmo dia | Mesmo n, na aula 9 |
| Calendário | AV1 no encontro 5 e AV2 no 9 | AV1 na aula 6 e AV2 na 10 |

O programa em Word precisa acompanhar: cronograma, datas das avaliações e o objetivo (vii), que hoje pede
executar regressão logística.

## 8. Caminhos considerados

| Caminho | A favor | Contra |
|---|---|---|
| **A. Livro em Quarto com a sequência nova** (recomendado) | Resolve a ordem e a forma, e reaproveita a estrutura, os objetos 3D e três simuladores da TIC | Reescreve todos os capítulos e produz nove cenas |
| B. Manter os decks e só redistribuir os assuntos | Menos trabalho | Continua sem experimentos, e a fórmula segue antes do exemplo |
| C. Livro em Quarto com a sequência atual | Visual novo com o conteúdo pronto | Mantém os saltos que geram a dificuldade |

## 9. Ordem de execução

O trabalho corre num ramo separado. Os endereços atuais dos slides e notebooks continuam no ar até a troca.

1. **Base:** trazer da TIC o tema, a geração do livro e as conferências; criar a base das doze lojas.
2. **Piloto: capítulo 4, dispersão,** com a cena em Blender, o simulador, o notebook e a atividade. Ele parte da sequência das duas
   turmas, já revisada pelo professor. **Parada para revisão antes dos outros capítulos.**
3. **Parte 1:** capítulos 1, 2, 3, 5 e 6, com a AV1.
4. **Parte 2:** capítulos 7 a 10, com a AV2. O 7 (acaso e curva normal) é quase todo novo.
5. **Parte 3:** capítulos 11 a 14, com a AV3 e a prova final.
6. **Aprofundamentos, README e programa em Word.**
7. **Troca:** guardar o material atual numa tag do git e publicar o livro.

## 10. Como saber se ficou didático

Cada capítulo só é dado como pronto quando:

- apresenta no máximo três ideias novas e não usa termo que ainda não foi ensinado (conferência automática por
  uma lista de termos e do capítulo em que cada um nasce);
- todo número do texto bate com o notebook;
- cabe na tela projetada e no celular;
- a cena e o simulador mostram os mesmos números do texto.

O piloto passa ainda por um teste com dois ou três alunos: eles leem sozinhos e respondem às três perguntas
de "posso seguir?". Se travarem no mesmo ponto, o degrau está alto e o padrão muda antes de seguir.
