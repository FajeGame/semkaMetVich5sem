import numpy as np

def cubic_spline_build(xs, ys):
    """
    Строим натуральный кубический сплайн.
    Возвращаем массив M — вторые производные.
    """
    n = len(xs)
    h = np.diff(xs)

    A = np.zeros((n, n))
    rhs = np.zeros(n)

    A[0, 0] = 1
    A[-1, -1] = 1

    for i in range(1, n - 1):
        A[i, i - 1] = h[i - 1]
        A[i, i]     = 2 * (h[i - 1] + h[i])
        A[i, i + 1] = h[i]
        rhs[i] = 6 * ((ys[i+1] - ys[i]) / h[i] - (ys[i] - ys[i-1]) / h[i-1])

    M = np.linalg.solve(A, rhs)
    return M


def cubic_spline_eval(x, xs, ys, M):
    """
    Вычисление значения кубического сплайна в точке x.
    """
    i = np.searchsorted(xs, x) - 1
    i = np.clip(i, 0, len(xs) - 2)

    h = xs[i+1] - xs[i]
    t = (x - xs[i]) / h

    a = (M[i+1] - M[i]) / (6*h)
    b = M[i] / 2
    c = (ys[i+1] - ys[i]) / h - (2*h*M[i] + h*M[i+1]) / 6

    return ys[i] + t*(c*h + t*(b*h*h + t*a*h*h*h))
