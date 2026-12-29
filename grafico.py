#Importações
import matplotlib.pyplot as plt
from Cad_gasto import gastos
from Cad_renda import renda

def mostrar_grafico() -> None:
    total_rendas = sum(r["Valor"] for r in renda)
    total_gastos = sum(g["Valor"] for g in gastos)
    total = total_rendas - total_gastos

    categorias = ["Rendas", "Gastos","Saldo"]
    valores =[total_rendas, total_gastos, total]
    cores = ["#2eec71","#e74c3c","#3498db"]

    fig, ax = plt.subplots()
    barras = ax.bar(categorias, valores, color=cores)

    ax.set_title("Renda Vs Gastos")
    ax.set_ylabel("Valor (R$)")
    ax.axhline(0, color = "black", linewidth = 0.8)

    for barra, valor in zip(barras, valores):
        ax.text(
            barra.get_x() + barra.get_width() / 2,
            valor,
            f"R$ {valor:.2f}",
            ha = "center",
            va = "bottom" if valor >= 0 else "top",
        )

    plt.tight_layout()
    plt.show()