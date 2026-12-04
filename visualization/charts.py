import matplotlib.pyplot as plt


def comparison_chart(results: dict):
    names, costs = [], []
    for algorithm, comparison in results.items():
        for mode in ("fixed", "optimized"):
            item = comparison[mode]
            if item["success"]:
                names.append(f"{algorithm}\n{mode}")
                costs.append(item["cost"])
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(names, costs)
    ax.set_ylabel("Movimientos")
    ax.set_title("Comparación de costos de recorrido")
    ax.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    return fig
