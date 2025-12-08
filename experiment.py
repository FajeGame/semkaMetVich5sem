import numpy as np
from function import f
from splines_linear import linear_spline
from splines_quad import quadratic_spline
from splines_cubic import cubic_spline_build, cubic_spline_eval
from plotting import plot_all_for_n
from plotting_by_spline import plot_by_spline_type

def run_experiment(a=0, b=6, Ns=[5, 10, 25, 50, 100]):
    X = np.linspace(a, b, 2000)

    for n in Ns:
        print(f"\n===== n = {n} =====\n")

        xs = np.linspace(a, b, n)
        ys = f(xs)
        F = f(X)

        # Линейный
        L = np.array([linear_spline(x, xs, ys) for x in X])

        # Параболический
        Q = np.array([quadratic_spline(x, xs, ys) for x in X])

        # Кубический
        M = cubic_spline_build(xs, ys)
        C = np.array([cubic_spline_eval(x, xs, ys, M) for x in X])

        # Все графики на одном листе
        plot_all_for_n(X, F, L, Q, C, xs, ys, n)


def run_experiment_by_spline(a=0, b=6, Ns=[5, 10, 25, 50, 100]):
    """
    Запускает эксперимент и строит графики, сгруппированные по типам сплайнов.
    На каждой странице отображаются графики для всех значений n.
    """
    X = np.linspace(a, b, 2000)
    F = f(X)
    all_data = []

    for n in Ns:
        print(f"\n===== n = {n} =====\n")

        xs = np.linspace(a, b, n)
        ys = f(xs)

        # Линейный
        L = np.array([linear_spline(x, xs, ys) for x in X])

        # Параболический
        Q = np.array([quadratic_spline(x, xs, ys) for x in X])

        # Кубический
        M = cubic_spline_build(xs, ys)
        C = np.array([cubic_spline_eval(x, xs, ys, M) for x in X])

        # Сохраняем данные
        all_data.append({
            'n': n,
            'xs': xs,
            'ys': ys,
            'L': L,
            'Q': Q,
            'C': C
        })

    # Строим графики по типам сплайнов
    plot_by_spline_type(X, F, all_data)
