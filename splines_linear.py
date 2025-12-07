import numpy as np

def linear_spline(x, xs, ys):
    """
    Линейный сплайн (кусково-линейная интерполяция).
    """
    i = np.searchsorted(xs, x) - 1
    i = np.clip(i, 0, len(xs) - 2)
    t = (x - xs[i]) / (xs[i+1] - xs[i])
    return ys[i] * (1 - t) + ys[i+1] * t
