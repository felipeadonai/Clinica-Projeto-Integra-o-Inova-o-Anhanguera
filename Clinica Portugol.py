ALGORITMO "Controle_Fila_Atendimento_Clinica_Vida_Mais"
// Estrutura de Dados: Fila Estática (FIFO: First-In, First-Out)
// Objetivo: Inserir 3 pacientes (nome e CPF), atender o 1º e exibir os restantes.

TIPO
   Paciente = REGISTRO
      nome : CARACTERE
      cpf  : CARACTERE
   FIMREGISTRO

VAR
   fila : VETOR [1..10] DE Paciente
   inicio, fim, tamanho, i : INTEIRO
   pacienteAtual : Paciente

PROCEDIMENTO Enfileirar(p : Paciente)
INICIO
   SE (fim < 10) ENTAO
      fim <- fim + 1
      fila[fim] <- p
      tamanho <- tamanho + 1
      ESCREVAL("-> Paciente [", p.nome, " | CPF: ", p.cpf, "] inserido na posição ", tamanho, " da fila.")
   SENAO
      ESCREVAL("[ERRO] Fila de atendimento cheia!")
   FIMSE
FIMPROCEDIMENTO

FUNCAO Desenfileirar() : Paciente
VAR
   atendido : Paciente
INICIO
   SE (tamanho > 0) ENTAO
      atendido <- fila[inicio]
      inicio <- inicio + 1
      tamanho <- tamanho - 1
      RETORNE atendido
   SENAO
      ESCREVAL("[AVISO] Não há pacientes aguardando na fila.")
   FIMSE
FIMFUNCAO

PROCEDIMENTO ExibirFila()
VAR
   ordem, idx : INTEIRO
INICIO
   ESCREVAL("------------------------------------------------------------")
   SE (tamanho = 0) ENTAO
      ESCREVAL("Fila vazia: nenhum paciente aguardando.")
   SENAO
      ESCREVAL("PACIENTES NA FILA DE ESPERA (Total: ", tamanho, "):")
      ordem <- 1
      PARA idx DE inicio ATE fim FACA
         ESCREVAL("  ", ordem, "º -> Nome: ", fila[idx].nome, " | CPF: ", fila[idx].cpf)
         ordem <- ordem + 1
      FIMPARA
   FIMSE
   ESCREVAL("------------------------------------------------------------")
FIMPROCEDIMENTO

// ==================== BLOCO PRINCIPAL ====================
INICIO
   inicio <- 1
   fim <- 0
   tamanho <- 0

   ESCREVAL("=== RECEPÇÃO CLÍNICA VIDA+ : CONTROLE DE FILA (FIFO) ===")

   // 1. Inserir 3 pacientes na fila (nome e CPF)
   PARA i DE 1 ATE 3 FACA
      ESCREVAL("")
      ESCREVAL("Registro de chegada do ", i, "º paciente:")
      ESCREVA("  Nome: ")
      LEIA(pacienteAtual.nome)
      ESCREVA("  CPF: ")
      LEIA(pacienteAtual.cpf)
      Enfileirar(pacienteAtual)
   FIMPARA

   ESCREVAL("")
   ESCREVAL("Fila inicial completa:")
   ExibirFila()

   // 2. Remover o primeiro paciente da fila para atendimento
   ESCREVAL("")
   ESCREVAL(">>> Chamando o primeiro paciente para atendimento...")
   pacienteAtual <- Desenfileirar()
   ESCREVAL("PACIENTE EM ATENDIMENTO: ", pacienteAtual.nome, " (CPF: ", pacienteAtual.cpf, ")")

   // 3. Mostrar quem ainda está na fila após o primeiro atendimento
   ESCREVAL("")
   ESCREVAL("Pacientes que permanecem na fila:")
   ExibirFila()
FIMALGORITMO
