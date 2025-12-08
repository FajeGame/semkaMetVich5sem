import matplotlib.pyplot as plt
import numpy as np
from function import f

def plot_by_spline_type(X, F, all_data):

    num_n = len(all_data)
    
    # Страница 1: Линейные сплайны
    fig1, axs1 = plt.subplots(num_n, 2, figsize=(14, 4*num_n))
    fig1.suptitle("Линейные сплайны для различных n", fontsize=16)
    
    # Если только одно значение n, делаем axs1 двумерным
    if num_n == 1:
        axs1 = axs1.reshape(1, -1)
    
    for idx, data in enumerate(all_data):
        n = data['n']
        L = data['L']
        err_L = np.abs(F - L)
        
        # График функции и сплайна
        axs1[idx, 0].plot(X, F, 'k-', label="f(x)", linewidth=2)
        axs1[idx, 0].plot(X, L, label=f"Линейный сплайн", linewidth=1.5, alpha=0.8)
        axs1[idx, 0].plot(data['xs'], data['ys'], 'o', ms=4, alpha=0.7)
        axs1[idx, 0].set_title(f"n = {n}: f(x) и линейный сплайн")
        axs1[idx, 0].grid(True, alpha=0.3)
        axs1[idx, 0].legend()
        axs1[idx, 0].set_xlabel("x")
        axs1[idx, 0].set_ylabel("y")
        
        # График ошибки
        axs1[idx, 1].plot(X, err_L, linewidth=1.5)
        axs1[idx, 1].set_title(f"n = {n}: Ошибка (max = {err_L.max():.3e})")
        axs1[idx, 1].grid(True, alpha=0.3)
        axs1[idx, 1].set_xlabel("x")
        axs1[idx, 1].set_ylabel("|f(x) - S(x)|")
    
    plt.tight_layout()
    plt.show()
    
    # Страница 2: Параболические сплайны
    fig2, axs2 = plt.subplots(num_n, 2, figsize=(14, 4*num_n))
    fig2.suptitle("Параболические сплайны для различных n", fontsize=16)
    
    if num_n == 1:
        axs2 = axs2.reshape(1, -1)
    
    for idx, data in enumerate(all_data):
        n = data['n']
        Q = data['Q']
        err_Q = np.abs(F - Q)
        
        # График функции и сплайна
        axs2[idx, 0].plot(X, F, 'k-', label="f(x)", linewidth=2)
        axs2[idx, 0].plot(X, Q, label=f"Параболический сплайн", linewidth=1.5, alpha=0.8)
        axs2[idx, 0].plot(data['xs'], data['ys'], 'o', ms=4, alpha=0.7)
        axs2[idx, 0].set_title(f"n = {n}: f(x) и параболический сплайн")
        axs2[idx, 0].grid(True, alpha=0.3)
        axs2[idx, 0].legend()
        axs2[idx, 0].set_xlabel("x")
        axs2[idx, 0].set_ylabel("y")
        
        # График ошибки
        axs2[idx, 1].plot(X, err_Q, linewidth=1.5)
        axs2[idx, 1].set_title(f"n = {n}: Ошибка (max = {err_Q.max():.3e})")
        axs2[idx, 1].grid(True, alpha=0.3)
        axs2[idx, 1].set_xlabel("x")
        axs2[idx, 1].set_ylabel("|f(x) - S(x)|")
    
    plt.tight_layout()
    plt.show()
    
    # Страница 3: Кубические сплайны
    fig3, axs3 = plt.subplots(num_n, 2, figsize=(14, 4*num_n))
    fig3.suptitle("Кубические сплайны для различных n", fontsize=16)
    
    if num_n == 1:
        axs3 = axs3.reshape(1, -1)
    
    for idx, data in enumerate(all_data):
        n = data['n']
        C = data['C']
        err_C = np.abs(F - C)
        
        # График функции и сплайна
        axs3[idx, 0].plot(X, F, 'k-', label="f(x)", linewidth=2)
        axs3[idx, 0].plot(X, C, label=f"Кубический сплайн", linewidth=1.5, alpha=0.8)
        axs3[idx, 0].plot(data['xs'], data['ys'], 'o', ms=4, alpha=0.7)
        axs3[idx, 0].set_title(f"n = {n}: f(x) и кубический сплайн")
        axs3[idx, 0].grid(True, alpha=0.3)
        axs3[idx, 0].legend()
        axs3[idx, 0].set_xlabel("x")
        axs3[idx, 0].set_ylabel("y")
        
        # График ошибки
        axs3[idx, 1].plot(X, err_C, linewidth=1.5)
        axs3[idx, 1].set_title(f"n = {n}: Ошибка (max = {err_C.max():.3e})")
        axs3[idx, 1].grid(True, alpha=0.3)
        axs3[idx, 1].set_xlabel("x")
        axs3[idx, 1].set_ylabel("|f(x) - S(x)|")
    
    plt.tight_layout()
    plt.show()

