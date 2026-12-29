#Importações
import importlib
import func_reg
import func_log

main_mod = importlib.import_module("2_main")
#Painel de Inicialização
print("\n[Bem vindo ao Sistema de Controle Financeiro Pessoal!]\n")

print("\nPara começar, selecione uma das opções abaixo:\n")

print("[1 - Login]")
print("[2 - Registro]\n")

#Codigo de Escolhas
while True:
        escolha = input("\nDigite o número da sua Opção: ").strip()
        #Login
        if escolha == "1":
            if func_log.login(func_reg.usuarios_dt):
                main_mod.menu()
        #Registro
        elif escolha == "2":
            func_reg.registro(func_reg.usuarios_dt)
        else:
            print("\nOpção inválida\n")


