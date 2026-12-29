renda: list [dict] = []

def clean(texto: str) -> float:
    limpo = texto.strip().replace(" ","")
    if "," in limpo:
        limpo = limpo.replace(",",".")
    return float (limpo)

def cad_renda() -> None:
    print("\nDigite a soma de toda sua renda mensal:")

    while True:
        entrada = input("Valor: ")
        try:
            mensal = clean(entrada)
            if mensal <= 0:
                print("\nDigite um valor válido")
                continue
            break
        except ValueError:
            print("\nDigite um valor válido")
    while True:
        emprego = input("\nDigite sua profissão: ")
        if emprego:
            break
        print("\nDigite uma profissão válida")
    renda.append({
        "Emprego": emprego,
        "Valor":mensal
    })