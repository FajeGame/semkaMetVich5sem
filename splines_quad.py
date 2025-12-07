import numpy as np

def quadratic_spline(x, xs, ys):
    """
    Параболический сплайн: на каждом интервале строится квадратичный полином
    по трём узлам.
    """
    i = np.searchsorted(xs, x) - 1
    i = np.clip(i, 0, len(xs) - 2)

    # Берём 3 точки
    if i + 2 < len(xs):
        idx = [i, i + 1, i + 2]
    else:
        idx = [i - 1, i, i + 1]

    x0, x1, x2 = xs[idx]
    y0, y1, y2 = ys[idx]

    # Решаем систему для коэффициентов a,b,c
    A = np.array([
        [x0*x0, x0, 1],
        [x1*x1, x1, 1],
        [x2*x2, x2, 1]
    ])
    a, b, c = np.linalg.solve(A, np.array([y0, y1, y2]))

    return a*x*x + b*x + c
