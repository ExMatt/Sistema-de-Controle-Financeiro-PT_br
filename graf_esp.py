import unicodedata
import matplotlib.pyplot as plt
import Cad_gasto
import Cad_renda


def _normalizar_chave(chave: str) -> str:
    sem_acento = unicodedata.normalize("NFKD", chave)
    sem_acento = "".join(ch for ch in sem_acento if not unicodedata.combining(ch))
    return sem_acento.strip().lower()


def _extrair_descricao(item: dict) -> str:
    candidatos = {"descricao", "desc", "nome", "titulo", "motivo", "categoria"}
    for chave, valor in item.items():
        if _normalizar_chave(str(chave)) in candidatos and valor is not None:
            texto = str(valor).strip()
            if texto:
                return texto
    return "Sem descrição"


def _extrair_valor(item: dict, chaves_extras: set[str] | None = None) -> float:
    candidatos = {"valor", "renda", "mensal", "quantia", "total"}
    if chaves_extras:
        candidatos |= {c for c in chaves_extras if _normalizar_chave(c) != "emprego"}

    for chave, valor in item.items():
        if _normalizar_chave(str(chave)) in candidatos and valor is not None:
            if isinstance(valor, (int, float)):
                return float(valor)
            limpo = str(valor).strip().replace("R$", "").replace(" ", "")
            if not limpo:
                continue
            if "," in limpo and "." in limpo:
                limpo = limpo.replace(".", "").replace(",", ".")
            else:
                limpo = limpo.replace(",", ".")
            try:
                return float(limpo)
            except ValueError:
                continue
    return 0.0


def graf_esp() -> None:
    rendas = Cad_renda.renda
    gastos = Cad_gasto.gastos

    if not rendas and not gastos:
        print("\nNenhuma renda ou gasto cadastrado")
        return

    labels: list[str] = []
    valores: list[float] = []
    cores: list[str] = []

    # Todas as rendas (profissão na base)
    for r in rendas:
        profissao = (
            str(r.get("Emprego") or r.get("Profissão") or r.get("Profissao") or "Sem profissão").strip()
            or "Sem profissão"
        )
        labels.append(profissao)
        valores.append(_extrair_valor(r))
        cores.append("#2ecc71")

    qtd_rendas = len(rendas)

    # Todos os gastos (descrição na base)
    print("DEBUG Cad_gasto:", Cad_gasto.__file__, Cad_gasto.gastos)
    for g in gastos:
        labels.append(_extrair_descricao(g))
        valores.append(_extrair_valor(g))
        cores.append("#e74c3c")

    fig, ax = plt.subplots(figsize=(max(8, len(labels) * 1.2), 5))
    posicoes = list(range(len(labels)))
    barras = ax.bar(posicoes, valores, color=cores)

    # Linha divisória rendas x gastos
    if qtd_rendas > 0 and len(gastos) > 0:
        ax.axvline(qtd_rendas - 0.5, color="#7f8c8d", linestyle="--", linewidth=1)

    ax.set_title("Rendas e Gastos")
    ax.set_ylabel("Valor (R$)")
    ax.set_xticks(posicoes)
    ax.set_xticklabels(labels, rotation=25, ha="right")
    ax.axhline(0, color="black", linewidth=0.8)

    for barra, valor in zip(barras, valores):
        ax.text(
            barra.get_x() + barra.get_width() / 2,
            valor,
            f"R$ {valor:.2f}",
            ha="center",
            va="bottom" if valor >= 0 else "top",
            fontsize=9,
        )

    legenda_handles = [
        plt.Rectangle((0, 0), 1, 1, color="#2ecc71", label="Renda"),
        plt.Rectangle((0, 0), 1, 1, color="#e74c3c", label="Gasto"),
    ]
    ax.legend(handles=legenda_handles, loc="best")

    plt.tight_layout()
    plt.show()