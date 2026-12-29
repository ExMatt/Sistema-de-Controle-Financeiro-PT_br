#Importações
import getpass as gp
import bcrypt as bc

#Função Login
def login(usuarios: dict[str, bytes]) -> bool:
    print("\n|-----Login-----|\n")
    nome = input("Nome de usuário: ").strip()
    chave = nome.lower()
    senha = gp.getpass("\nSenha: ")

    senha_hash = usuarios.get(chave)
    if senha_hash is None or not bc.checkpw(senha.encode("utf-8"), senha_hash):
        print("\nNome de usuário ou senha inválidos.\n")
        return False

    print(f"\nLogin Realizado! Bem-vindo, {nome}.\n")
    return True