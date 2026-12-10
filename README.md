🏥 Sistema de Gerenciamento de Pacientes – Clínica Vida+

📌 Sobre o Projeto

O Sistema Clínica Vida+ é uma aplicação desenvolvida em Python com o objetivo de facilitar o gerenciamento e a organização de informações de pacientes de uma clínica.

O projeto utiliza conceitos fundamentais de programação, como funções, listas, dicionários, estruturas condicionais, estruturas de repetição e tratamento de exceções.

A aplicação funciona por meio de um menu interativo no terminal, permitindo realizar operações de cadastro, consulta, pesquisa e visualização de estatísticas dos pacientes.

O sistema foi desenvolvido com foco na aplicação prática dos conhecimentos de lógica de programação e desenvolvimento com Python.

🎯 Objetivos

Desenvolver uma aplicação funcional para gerenciamento de pacientes.

Implementar operações de cadastro e consulta de informações.

Aplicar validações para garantir a integridade dos dados informados.

Utilizar estruturas de dados para organizar os registros.

Desenvolver funcionalidades para análise e apresentação de estatísticas.

Praticar a modularização do código por meio de funções.

⚙️ Funcionalidades

O sistema disponibiliza cinco opções principais:

1. Cadastro de pacientes

Permite cadastrar novos pacientes informando:

Nome completo;

Idade;

Telefone para contato.

O sistema realiza validações para impedir o cadastro de campos vazios e garantir que a idade seja um número inteiro entre 0 e 130 anos.

2. Estatísticas da clínica

Apresenta informações gerais sobre os pacientes cadastrados:

Quantidade total de pacientes;

Média de idade dos pacientes;

Identificação do paciente mais novo;

Identificação do paciente mais velho.

As informações são calculadas automaticamente com base nos registros existentes.

3. Busca de pacientes

Permite pesquisar pacientes utilizando o nome completo ou apenas parte dele.

A pesquisa não diferencia letras maiúsculas de minúsculas, facilitando a localização dos registros.

O resultado apresenta:

Nome do paciente;

Idade;

Telefone.

4. Listagem de pacientes

Exibe todos os pacientes cadastrados em formato tabular, organizando as informações em colunas para facilitar a visualização.

5. Encerramento do sistema

Permite finalizar a aplicação de maneira controlada por meio da opção de saída do menu principal.

🛠️ Tecnologias utilizadas

Tecnologia

Aplicação

Python 3

Linguagem de programação

Listas

Armazenamento dos pacientes

Dicionários

Organização dos dados individuais

Funções

Modularização do sistema

Estruturas condicionais

Controle das operações

Estruturas de repetição

Navegação e validação

Tratamento de exceções

Tratamento de entradas inválidas

Bibliotecas externas: Nenhuma. O projeto utiliza exclusivamente recursos nativos do Python.

📂 Estrutura do projeto

Clinica-Projeto-Integra-o-Inova-o-Anhanguera/
│
├── PROJETO PLATAFORMA CLINICA.py
│
└── README.md

💻 Como executar o projeto

Pré-requisitos

Python versão 3.9 ou superior instalado.

Terminal, Prompt de Comando ou ambiente de desenvolvimento Python.

1. Clonar o repositório

git clone URL_DO_SEU_REPOSITORIO

2. Acessar a pasta do projeto

cd PROJETO-PLATAFORMA-CLINICA

3. Executar a aplicação

python "PROJETO PLATAFORMA CLINICA.py"

Após a execução, o menu principal será apresentado no terminal.

🖥️ Exemplo de utilização

O sistema apresenta o seguinte menu:

=== SISTEMA CLÍNICA VIDA+ ===

1. Cadastrar paciente
2. Ver estatísticas
3. Buscar paciente
4. Listar todos os pacientes
5. Sair

Escolha uma opção:

O usuário pode selecionar a operação desejada digitando o número correspondente.

🧩 Organização do código

O projeto foi dividido em funções específicas, facilitando a manutenção, compreensão e reutilização do código.

Função

Responsabilidade

ler_texto_nao_vazio()

Valida entradas textuais

ler_idade_valida()

Valida a idade informada

cadastrar_paciente()

Realiza o cadastro de pacientes

exibir_estatisticas()

Calcula e apresenta estatísticas

buscar_paciente()

Pesquisa pacientes pelo nome

listar_pacientes()

Exibe todos os registros

menu()

Controla a navegação do sistema

📊 Estruturas de dados utilizadas

Os registros dos pacientes são armazenados em uma lista Python.

Cada paciente é representado por um dicionário contendo três informações:

{
    "nome": "João da Silva",
    "idade": 35,
    "telefone": "11999999999"
}

Essa estrutura permite organizar os dados de maneira simples e facilita a realização das operações de cadastro, pesquisa e listagem.

🔐 Validação e tratamento de erros

O sistema implementa mecanismos de validação para melhorar a confiabilidade das informações:

Impede o cadastro de campos textuais vazios.

Aceita somente idades em formato inteiro.

Limita a idade ao intervalo entre 0 e 130 anos.

Trata entradas numéricas inválidas por meio de try/except.

Impede pesquisas com termos vazios.

Informa quando não existem pacientes cadastrados.

Trata opções inválidas no menu principal.

⚠️ Limitações atuais

Esta versão possui finalidade educacional e demonstra conceitos fundamentais de desenvolvimento em Python.

Algumas limitações importantes:

Os dados são armazenados somente em memória.

Os registros são perdidos quando o programa é encerrado.

Não existe integração com banco de dados.

Não possui autenticação de usuários.

Não possui interface gráfica ou aplicação web.

Não implementa controle de acesso ou criptografia de informações.

Importante: Esta versão é um protótipo acadêmico e não deve ser utilizada para armazenar dados reais de pacientes ou informações médicas sensíveis em ambiente de produção.

🚀 Possíveis melhorias futuras

O projeto pode evoluir com a implementação de novas funcionalidades:

Integração com banco de dados SQLite ou PostgreSQL.

Persistência dos registros entre execuções.

Atualização e exclusão de pacientes.

Cadastro de consultas e agendamentos.

Histórico de atendimentos.

Interface gráfica utilizando Tkinter.

Desenvolvimento de uma API utilizando FastAPI.

Sistema de autenticação e controle de usuários.

Relatórios gerenciais e indicadores da clínica.

👨‍💻 Considerações finais

O desenvolvimento do Sistema Clínica Vida+ possibilitou aplicar conceitos importantes da linguagem Python em uma situação prática de gerenciamento de informações.

A construção das funcionalidades contribuiu para o desenvolvimento de habilidades relacionadas à lógica de programação, organização de dados, modularização, validação de informações e resolução de problemas.

O projeto representa uma base inicial para o desenvolvimento de sistemas de gerenciamento mais completos e escaláveis.

Projeto: Sistema de Gerenciamento de Pacientes – Clínica Vida+
Linguagem: Python
Categoria: Desenvolvimento de Sistemas
Finalidade: Projeto acadêmico / educacional
