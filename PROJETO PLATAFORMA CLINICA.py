def ler_texto_nao_vazio(mensagem: str) -> str:
    """Solicita uma entrada textual garantindo que não esteja em branco."""
    while True:
        valor = input(mensagem).strip()
        if valor:
            return valor
        print("[ERRO] Este campo não pode ficar vazio. Tente novamente.")


def ler_idade_valida(mensagem: str) -> int:
    """Solicita e valida a idade do paciente (número inteiro entre 0 e 130)."""
    while True:
        entrada = input(mensagem).strip()
        try:
            idade = int(entrada)
            if 0 <= idade <= 130:
                return idade
            print("[ERRO] Informe uma idade válida entre 0 e 130 anos.")
        except ValueError:
            print("[ERRO] Entrada inválida! Digite apenas números inteiros para a idade.")


def cadastrar_paciente(pacientes: list) -> None:
    """Cadastra um paciente como dicionário dentro da lista principal."""
    print("\n--- CADASTRO DE PACIENTE ---")
    nome = ler_texto_nao_vazio("Nome do paciente: ")
    idade = ler_idade_valida("Idade: ")
    telefone = ler_texto_nao_vazio("Telefone: ")

    pacientes.append({
        "nome": nome,
        "idade": idade,
        "telefone": telefone
    })
    print(f"Paciente '{nome}' cadastrado com sucesso!")


def exibir_estatisticas(pacientes: list) -> None:
    """Calcula e exibe total de pacientes, idade média, mais novo e mais velho."""
    print("\n--- ESTATÍSTICAS DA CLÍNICA VIDA+ ---")
    if not pacientes:
        print("Não há pacientes cadastrados no sistema.")
        return

    total = len(pacientes)
    media = sum(p["idade"] for p in pacientes) / total
    mais_novo = min(pacientes, key=lambda p: p["idade"])
    mais_velho = max(pacientes, key=lambda p: p["idade"])

    print(f"Total de pacientes cadastrados : {total}")
    print(f"Idade média dos pacientes      : {media:.1f} anos")
    print(f"Paciente mais novo             : {mais_novo['nome']} ({mais_novo['idade']} anos)")
    print(f"Paciente mais velho            : {mais_velho['nome']} ({mais_velho['idade']} anos)")


def buscar_paciente(pacientes: list) -> None:
    """Busca pacientes pelo nome (parcial e sem distinção de maiúsculas/minúsculas)."""
    print("\n--- BUSCAR PACIENTE ---")
    if not pacientes:
        print("Não há pacientes cadastrados para consulta.")
        return

    termo = ler_texto_nao_vazio("Digite o nome (ou parte do nome) para buscar: ").casefold()
    encontrados = [p for p in pacientes if termo in p["nome"].casefold()]

    if encontrados:
        print(f"Foram encontrado(s) {len(encontrados)} registro(s):")
        for idx, p in enumerate(encontrados, start=1):
            print(f"  {idx}. Nome: {p['nome']} | Idade: {p['idade']} anos | Telefone: {p['telefone']}")
    else:
        print(f"Nenhum paciente encontrado com o termo '{termo}'.")


def listar_pacientes(pacientes: list) -> None:
    """Exibe todos os pacientes cadastrados de forma tabular e organizada."""
    print("\n--- PACIENTES CADASTRADOS ---")
    if not pacientes:
        print("Não há pacientes cadastrados.")
        return

    print(f"{'Nº':<4} | {'NOME DO PACIENTE':<28} | {'IDADE':<8} | {'TELEFONE':<18}")
    print("-" * 66)
    for idx, p in enumerate(pacientes, start=1):
        print(f"{idx:<4} | {p['nome']:<28} | {p['idade']:<8} | {p['telefone']:<18}")


def menu() -> None:
    """Loop contínuo de navegação do Sistema Clínica Vida+."""
    pacientes = []

    while True:
        print("\n=== SISTEMA CLÍNICA VIDA+ ===")
        print("1. Cadastrar paciente")
        print("2. Ver estatísticas")
        print("3. Buscar paciente")
        print("4. Listar todos os pacientes")
        print("5. Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_paciente(pacientes)
        elif opcao == "2":
            exibir_estatisticas(pacientes)
        elif opcao == "3":
            buscar_paciente(pacientes)
        elif opcao == "4":
            listar_pacientes(pacientes)
        elif opcao == "5":
            print("Sistema encerrado. Até logo!")
            break
        else:
            print("[ERRO] Opção inválida. Escolha uma opção de 1 a 5.")


if __name__ == "__main__":
    menu()