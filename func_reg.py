#Importação de Bibliotecas
import getpass as gp
import bcrypt as bc

#Banco de usuários
usuarios_dt: dict[str, bytes] = {}

#Função Registro
def registro (usuarios: dict[str, bytes]) -> None:
    print("\n|-----Registo-----|\n")
    nome = input("Nome de usuário: ").strip()
    chave = nome.lower()
    print("\nA senha pode não aparecer visualmente, mas está sendo gravada internamente")
    senha = gp.getpass("Senha: ")
    senha_2 = gp.getpass("Confirme a senha: ")

    if senha != senha_2:
        print("\nAs senhas não coincidem.\n")
        return
    
    if len(nome) < 3:
        print("\nO nome precisa ter pelo menos 3 caracteres.\n")
        return

    if len(senha) < 6:
        print("\nA senha precisa ter pelo menos 6 caracteres.\n")
        return

    if chave in usuarios:
        print("\nEsse nome de usuário já está em uso.\n")
        return

    senha_hash = bc.hashpw(senha.encode("utf-8"), bc.gensalt())
    usuarios[chave] = senha_hash
    print(f"\nUsuário {nome} registrado com sucesso\n")