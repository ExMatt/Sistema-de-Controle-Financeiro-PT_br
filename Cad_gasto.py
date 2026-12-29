#Var
gastos: list[dict] = []

def cadastrar_gasto() -> None:
    while True:   
        Desc = input("\nDescrição de gasto (Deixe em branco para parar): ").strip()
        if not Desc:
                break
        
        valor = input("Valor (R$): ").strip()
        valor = valor.replace(",",".")
        valor = float(valor)

        gastos.append({"Descrição": Desc, "Valor": valor})
        print("Gasto Salvo!")