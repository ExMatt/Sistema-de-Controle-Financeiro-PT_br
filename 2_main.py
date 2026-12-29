#Importações

import Cad_gasto
import Cad_renda
import grafico
import graf_esp

#Principal
def menu() -> None:
    while True:
        print("\n|-----Painel Financeiro-----|\n")
        print("\n1 - Cadastrar Renda")
        print("2 - Cadastrar Gastos")
        print("3 - Gráfico Simplificado")
        print("4 - Gráfico Espécifico")

        op = input("\nEscolha o número da opção: ").strip()

        if op == "1":
            Cad_renda.cad_renda()
        elif op == "2":
            Cad_gasto.cadastrar_gasto()
        elif op == "3":
            grafico.mostrar_grafico()
        elif op == "4":
            graf_esp.graf_esp()
        else:
            print("\nOpção inválida")