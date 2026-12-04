import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap


def draw_warehouse(warehouse, path=None, title="Recorrido del agente", state=None):
    fig, ax = plt.subplots(figsize=(7, 6))
    matrix = [[0 for _ in range(warehouse.cols)] for _ in range(warehouse.rows)]
    for r, c in warehouse.obstacles:
        matrix[r][c] = 1

    cmap = ListedColormap(["#F2F5F9", "#424B57"])
    ax.imshow(matrix, cmap=cmap, vmin=0, vmax=1)

    if path:
        xs = [p[1] for p in path]
        ys = [p[0] for p in path]
        ax.plot(xs, ys, color="#16865B", linewidth=2.8, marker="o",
                markersize=4, label="Ruta")

    dr, dc = warehouse.depot
    ax.scatter(dc, dr, s=220, marker="s", color="#16865B",
               edgecolors="white", linewidths=1.2, label="Despacho", zorder=5)
    ax.text(dc, dr, "D", color="white", ha="center", va="center",
            fontweight="bold", zorder=6)

    for name, (r, c) in warehouse.products.items():
        ax.scatter(c, r, s=210, marker="o", color="#9AA3AF" if state is not None and name not in state.pending_products else "#2878C8",
                   edgecolors="white", linewidths=1.2, zorder=5)
        ax.text(c, r, name, color="white", ha="center", va="center",
                fontsize=8, fontweight="bold", zorder=6)

    if state is not None:
        r, c = state.position
        ax.scatter(c, r, s=350, marker="o", facecolors="none", edgecolors="#E6A23C",
                   linewidths=3, label="Agente", zorder=8)

    ax.set_xticks(range(warehouse.cols))
    ax.set_yticks(range(warehouse.rows))
    ax.set_xticklabels([str(i) for i in range(warehouse.cols)])
    ax.set_yticklabels([str(i) for i in range(warehouse.rows)])
    ax.set_xticks([x - 0.5 for x in range(1, warehouse.cols)], minor=True)
    ax.set_yticks([y - 0.5 for y in range(1, warehouse.rows)], minor=True)
    ax.grid(which="minor", color="#AAB4C0", linewidth=0.8)
    ax.tick_params(length=0)
    ax.set_xlim(-0.5, warehouse.cols - 0.5)
    ax.set_ylim(warehouse.rows - 0.5, -0.5)
    ax.set_title(title, pad=12, fontweight="bold")
    ax.set_xlabel("Columna")
    ax.set_ylabel("Fila")
    ax.legend(loc="upper left", bbox_to_anchor=(1.02, 1))
    fig.tight_layout()
    return fig
