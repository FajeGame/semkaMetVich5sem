import matplotlib.pyplot as plt
import numpy as np
from function import f

def plot_all_for_n(X, F, L, Q, C, xs, ys, n):
    fig, axs = plt.subplots(3, 2, figsize=(12, 14))
    fig.suptitle(f"Результаты интерполирования для n = {n}", fontsize=16)

    # ---- 1. Линейный сплайн ----
    axs[0, 0].plot(X, F, label="f(x)")
    axs[0, 0].plot(X, L, label="Линейный сплайн")
    axs[0, 0].plot(xs, ys, "o", ms=4)
    axs[0, 0].set_title("f(x) и линейный сплайн")
    axs[0, 0].grid(True)
    axs[0, 0].legend()

    # ---- 2. Ошибка линейного ----
    err_L = np.abs(F - L)
    axs[0, 1].plot(X, err_L)
    axs[0, 1].set_title(f"Ошибка линейного сплайна\nmax = {err_L.max():.3e}")
    axs[0, 1].grid(True)

    # ---- 3. Параболический ----
    axs[1, 0].plot(X, F, label="f(x)")
    axs[1, 0].plot(X, Q, label="Параболический сплайн")
    axs[1, 0].plot(xs, ys, "o", ms=4)
    axs[1, 0].set_title("f(x) и параболический сплайн")
    axs[1, 0].grid(True)
    axs[1, 0].legend()

    # ---- 4. Ошибка параболического ----
    err_Q = np.abs(F - Q)
    axs[1, 1].plot(X, err_Q)
    axs[1, 1].set_title(f"Ошибка параболического сплайна\nmax = {err_Q.max():.3e}")
    axs[1, 1].grid(True)

    # ---- 5. Кубический ----
    axs[2, 0].plot(X, F, label="f(x)")
    axs[2, 0].plot(X, C, label="Кубический сплайн")
    axs[2, 0].plot(xs, ys, "o", ms=4)
    axs[2, 0].set_title("f(x) и кубический сплайн")
    axs[2, 0].grid(True)
    axs[2, 0].legend()

    # ---- 6. Ошибка кубического ----
    err_C = np.abs(F - C)
    axs[2, 1].plot(X, err_C)
    axs[2, 1].set_title(f"Ошибка кубического сплайна\nmax = {err_C.max():.3e}")
    axs[2, 1].grid(True)

    plt.tight_layout()
    plt.show()
