algoritmo "matriz veloz"

var
   i, k: inteiro
   num: vetor[1..5] de inteiro
   mat: vetor[1..5, 1..5] de inteiro
   
inicio
   // Leitura do elementos do vetor
   para i de 1 ate 5 faca
      escreva("Digite o ", i, "° número: ")
      leia(num[i])
   fimpara
   
   // Preenchendo a matriz com a multiplicação
   para i de 1 ate 5 faca
      para k de 1 ate 5 faca
         mat[i, k] <- num[i] * k
      fimpara
   fimpara
   
   // Exigindo a matriz
   escreval()
   escreval("Matriz resultante:")
   para i de 1 ate 5 faca
      para k de 1 ate 5 faca
         escreva(mat[i, k]:4, " ") // Formatação para melhor visualização
      fimpara
      escreval() // Quebra de linha para separar as linhas da matriz
   fimpara
   
fimalgoritmo
