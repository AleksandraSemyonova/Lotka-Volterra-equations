#!/usr/bin/env python3

"""
МОДУЛЬ 3: Визуализация результатов моделирования.
Строит графики динамики популяций и фазовые портреты.
Графики выводятся на экран (через plt.show()) и сохраняются в файл.
"""

from typing import List, Tuple, Optional
from lve.constants import (
    FIGSIZE_DYNAMICS, FIGSIZE_PHASE, FIGSIZE_COMPARISON_WIDTH,
    FIGSIZE_COMPARISON_HEIGHT, LINEWIDTH_DYNAMICS, LINEWIDTH_PHASE,
    LINEWIDTH_COMPARISON, FONTSIZE_LABELS, FONTSIZE_TITLE, FONTSIZE_LEGEND,
    FONTSIZE_ANNOTATION, FONTSIZE_COMPARISON_TITLE, FONTSIZE_COMPARISON_LEGEND,
    FONTSIZE_SUPTITLE, GRID_ALPHA, DPI, MARKER_SIZE_START_END,
    MARKER_SIZE_EQUILIBRIUM, ZORDER_TRAJECTORY, ZORDER_EQUILIBRIUM,
    MARGIN, MAX_COLS_COMPARISON, SUPTITLE_Y,
    ANNOTATION_OFFSET_X, ANNOTATION_OFFSET_Y_MAX, ANNOTATION_OFFSET_Y_MIN,
    COLOR_PREY, COLOR_PREDATOR, COLOR_TRAJECTORY,
    COLOR_START, COLOR_END, COLOR_EQUILIBRIUM,
    COLORS_PREY_COMPARISON, COLORS_PRED_COMPARISON
)

try:
    import matplotlib.pyplot as plt
    MATPLOTLIB_AVAILABLE = True
except ImportError:
    MATPLOTLIB_AVAILABLE = False


def check_matplotlib():
    """
    Проверяет наличие библиотеки matplotlib.

    Raises:
        ImportError: Если matplotlib не установлен.
    """
    if not MATPLOTLIB_AVAILABLE:
        raise ImportError(
            "Библиотека matplotlib не найдена.\n"
            "Для установки выполните: pip install matplotlib\n"
        )


def plot_population_dynamics(t, x, y,
                              title="Динамика популяций",
                              save_path=None,
                              show_plot=True):
    """
    Построение графика динамики популяций жертв и хищников во времени.

    Args:
        t: Список значений времени.
        x: Список значений популяции жертв.
        y: Список значений популяции хищников.
        title: Заголовок графика.
        save_path: Путь для сохранения изображения (если не None).
        show_plot: Если True, график выводится на экран.

    Raises:
        ImportError: Если matplotlib не установлен.
    """
    check_matplotlib()

    fig, ax = plt.subplots(figsize=FIGSIZE_DYNAMICS)

    ax.plot(t, x, label='Жертвы (prey)', color=COLOR_PREY, linewidth=LINEWIDTH_DYNAMICS)
    ax.plot(t, y, label='Хищники (predator)', color=COLOR_PREDATOR, linewidth=LINEWIDTH_DYNAMICS)

    ax.set_xlabel('Время (t)', fontsize=FONTSIZE_LABELS)
    ax.set_ylabel('Численность популяции', fontsize=FONTSIZE_LABELS)
    ax.set_title(title, fontsize=FONTSIZE_TITLE)
    ax.legend(loc='best', fontsize=FONTSIZE_LEGEND)
    ax.grid(True, linestyle='--', alpha=GRID_ALPHA)

    max_x_idx = max(range(len(x)), key=lambda i: x[i])
    max_y_idx = max(range(len(y)), key=lambda i: y[i])

    ax.annotate('Max prey: %.2f' % x[max_x_idx],
                xy=(t[max_x_idx], x[max_x_idx]),
                xytext=(ANNOTATION_OFFSET_X, ANNOTATION_OFFSET_Y_MAX),
                textcoords='offset points',
                fontsize=FONTSIZE_ANNOTATION, color=COLOR_PREY)
    ax.annotate('Max predator: %.2f' % y[max_y_idx],
                xy=(t[max_y_idx], y[max_y_idx]),
                xytext=(ANNOTATION_OFFSET_X, ANNOTATION_OFFSET_Y_MIN),
                textcoords='offset points',
                fontsize=FONTSIZE_ANNOTATION, color=COLOR_PREDATOR)

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=DPI, bbox_inches='tight')
        print("График динамики сохранён:", save_path)

    if show_plot:
        print("Вывод графика на экран...")
        plt.show()

    plt.close(fig)


def plot_phase_portrait(x, y,
                         equilibrium_points=None,
                         title="Фазовый портрет",
                         save_path=None,
                         show_plot=True):
    """
    Построение фазового портрета (траектория на плоскости x-y).

    Args:
        x: Список значений популяции жертв.
        y: Список значений популяции хищников.
        equilibrium_points: Список точек равновесия для отображения.
        title: Заголовок графика.
        save_path: Путь для сохранения изображения.
        show_plot: Если True, график выводится на экран.

    Raises:
        ImportError: Если matplotlib не установлен.
    """
    check_matplotlib()

    fig, ax = plt.subplots(figsize=FIGSIZE_PHASE)

    ax.plot(x, y, color=COLOR_TRAJECTORY, linewidth=LINEWIDTH_PHASE, label='Траектория')
    ax.scatter([x[0]], [y[0]], color=COLOR_START, s=MARKER_SIZE_START_END, zorder=ZORDER_TRAJECTORY,
               label='Начало (%.1f, %.1f)' % (x[0], y[0]), edgecolors='black')
    ax.scatter([x[-1]], [y[-1]], color=COLOR_END, s=MARKER_SIZE_START_END, zorder=ZORDER_TRAJECTORY,
               label='Конец (%.1f, %.1f)' % (x[-1], y[-1]), edgecolors='black')

    if equilibrium_points:
        for eq_x, eq_y in equilibrium_points:
            if eq_x == 0 and eq_y == 0:
                continue
            ax.scatter([eq_x], [eq_y], color=COLOR_EQUILIBRIUM, s=MARKER_SIZE_EQUILIBRIUM, marker='*',
                       zorder=ZORDER_EQUILIBRIUM, label='Равновесие (%.2f, %.2f)' % (eq_x, eq_y))

    ax.set_xlabel('Популяция жертв (x)', fontsize=FONTSIZE_LABELS)
    ax.set_ylabel('Популяция хищников (y)', fontsize=FONTSIZE_LABELS)
    ax.set_title(title, fontsize=FONTSIZE_TITLE)
    ax.legend(loc='best', fontsize=FONTSIZE_LEGEND)
    ax.grid(True, linestyle='--', alpha=GRID_ALPHA)

    all_vals = x + y
    if all_vals:
        margin = max(all_vals) * MARGIN
        ax.set_xlim(min(all_vals) - margin, max(all_vals) + margin)
        ax.set_ylim(min(all_vals) - margin, max(all_vals) + margin)

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=DPI, bbox_inches='tight')
        print("Фазовый портрет сохранён:", save_path)

    if show_plot:
        print("Вывод графика на экран...")
        plt.show()

    plt.close(fig)


def plot_multiple_cases(results,
                             save_path=None,
                             show_plot=True):
    """
    Построение сравнительного графика нескольких сценариев.

    Args:
        results: Список кортежей (название, t, x, y) для каждого сценария.
        save_path: Путь для сохранения изображения.
        show_plot: Если True, график выводится на экран.

    Raises:
        ImportError: Если matplotlib не установлен.
    """
    check_matplotlib()

    n = len(results)
    if n == 0:
        return

    cols = min(n, MAX_COLS_COMPARISON)
    rows = (n + cols - 1) // cols

    fig, axes = plt.subplots(rows, cols, figsize=(FIGSIZE_COMPARISON_WIDTH * cols, FIGSIZE_COMPARISON_HEIGHT * rows))

    if rows == 1 and cols == 1:
        axes_flat = [axes]
    elif rows == 1:
        axes_flat = list(axes)
    elif cols == 1:
        axes_flat = list(axes)
    else:
        axes_flat = axes.flatten()

    for idx, (name, t, x, y) in enumerate(results):
        ax = axes_flat[idx]
        ax.plot(t, x, label='Жертвы', color=COLORS_PREY_COMPARISON[idx % len(COLORS_PREY_COMPARISON)], linewidth=LINEWIDTH_COMPARISON)
        ax.plot(t, y, label='Хищники', color=COLORS_PRED_COMPARISON[idx % len(COLORS_PRED_COMPARISON)], linewidth=LINEWIDTH_COMPARISON)
        ax.set_title(name, fontsize=FONTSIZE_COMPARISON_TITLE)
        ax.set_xlabel('t')
        ax.set_ylabel('Популяция')
        ax.legend(fontsize=FONTSIZE_COMPARISON_LEGEND)
        ax.grid(True, linestyle='--', alpha=GRID_ALPHA)

    for idx in range(n, len(axes_flat)):
        axes_flat[idx].set_visible(False)

    plt.suptitle('Сравнение сценариев модели Лотки-Вольтерра', fontsize=FONTSIZE_SUPTITLE, y=SUPTITLE_Y)
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=DPI, bbox_inches='tight')
        print("Сравнительный график сохранён:", save_path)

    if show_plot:
        print("Вывод графика на экран...")
        plt.show()

    plt.close(fig)

if __name__ == '__main__':
    from lve.solver import solve_lotka_volterra
    
    t, x, y = solve_lotka_volterra(1.0, 0.1, 0.075, 1.5, 10.0, 5.0, 50.0, 0.01)
    plot_population_dynamics(t, x, y, title="Тест динамики", show_plot=True)
    plot_phase_portrait(x, y, title="Тест фазового портрета", show_plot=True)

