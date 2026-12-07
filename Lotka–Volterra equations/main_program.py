#!/usr/bin/env python3


"""
Главная программа курсовой работы: Модель Лотки-Вольтерра.
Вариант № 15.

Запуск:
    python main.py                  — все сценарии
    python main.py --scenario 0     — конкретный сценарий
    python main.py --interactive    — ввод параметров вручную
    python main.py --no-show        — только сохранить, не показывать на экране
"""

import argparse

from validator import validate_parameters, get_default_params, ValidationError
from solver import (solve_lotka_volterra, find_equilibrium_points, analyze_stability)
from visualizer import (plot_population_dynamics, plot_phase_portrait,
                         plot_multiple_scenarios, check_matplotlib)
from example_scenarios import get_all_scenarios, get_scenario_by_name
 


def print_params(params):
    """
    Выводит параметры модели в компактном формате.

    Args:
        params: Словарь с параметрами модели.
    """
    print("НАЧАЛЬНЫЕ УСЛОВИЯ:")
    print("  α=%.2f, β=%.2f, δ=%.3f, γ=%.2f" % (
        params['alpha'], params['beta'], params['delta'], params['gamma']
    ))
    print("  x₀=%.1f, y₀=%.1f, t_max=%.1f, dt=%.3f" % (
        params['x0'], params['y0'], params['t_max'], params['dt']
    ))
 

def print_analysis(params, x, y):
    """
    Выводит точки равновесия.

    Args:
        params: Словарь с параметрами модели.
        x: Список значений популяции жертв.
        y: Список значений популяции хищников.
    """
    equilibria = find_equilibrium_points(
        params['alpha'], params['beta'], params['delta'], params['gamma']
    )

    print("ТОЧКИ РАВНОВЕСИЯ:")

    for i, eq in enumerate(equilibria, 1):
        x_eq, y_eq = eq
        print("  %d. (%.4f, %.4f)" % (i, x_eq, y_eq))

  

def run_single_scenario(scenario, output_dir, index=0, show_on_screen=True):
    """
    Запуск одного сценария: решение, анализ, графики на экран.

    Args:
        scenario: Словарь с параметрами сценария.
        output_dir: Директория для сохранения графиков.
        index: Индекс сценария для именования файлов.
        show_on_screen: Если True, графики выводятся на экран.

    Returns:
        Tuple или None: Кортеж (name, t, x, y) при успехе, None при ошибке валидации.
    """
    name = scenario.get('name', 'Scenario_%d' % index)
    params = scenario['params']

  
    print("-" * 60)
    print("СЦЕНАРИЙ:", name)
    print("Описание:", scenario.get('description', 'N/A'))
   

    try:
        validated_params = validate_parameters(params)
    except ValidationError as e:
        print("[ОШИБКА ВАЛИДАЦИИ]", e)
        return None

    print_params(validated_params)

   
    print("[РЕШЕНИЕ СИСТЕМЫ ОДУ...]")
    t, x, y = solve_lotka_volterra(
        alpha=validated_params['alpha'],
        beta=validated_params['beta'],
        delta=validated_params['delta'],
        gamma=validated_params['gamma'],
        x0=validated_params['x0'],
        y0=validated_params['y0'],
        t_max=validated_params['t_max'],
        dt=validated_params['dt']
    )
    print("Получено %d точек интегрирования." % len(t))

    print_analysis(validated_params, x, y)

    safe_name = "".join(c if c.isalnum() or c in ('_', '-') else '_' for c in name)
    dynamics_path = output_dir + "/dynamics_" + safe_name + ".png"
    phase_path = output_dir + "/phase_" + safe_name + ".png"

    equilibria = find_equilibrium_points(
        validated_params['alpha'], validated_params['beta'],
        validated_params['delta'], validated_params['gamma']
    )

    plot_population_dynamics(
        t, x, y,
        title="Динамика популяций: " + name,
        save_path=dynamics_path,
        show_plot=show_on_screen
    )

    plot_phase_portrait(
        x, y,
        equilibrium_points=equilibria,
        title="Фазовый портрет: " + name,
        save_path=phase_path,
        show_plot=show_on_screen
    )

    return (name, t, x, y)


def run_all_scenarios(output_dir, show_on_screen=True):
    """
    Запуск всех предопределённых сценариев.

    Args:
        output_dir: Директория для сохранения графиков.
        show_on_screen: Если True, графики выводятся на экран.
    """
    scenarios = get_all_scenarios()

    print("Запуск %d сценариев..." % len(scenarios))
  

    results = []
    for i, scenario in enumerate(scenarios):
        result = run_single_scenario(scenario, output_dir, index=i,
                                      show_on_screen=show_on_screen)
        if result:
            results.append(result)

    if results:
        comparison_path = output_dir + "/comparison_all_scenarios.png"
        plot_multiple_scenarios(results, save_path=comparison_path, show_plot=True)
        print()
        print("Сравнительный график сохранён:", comparison_path)


def interactive_mode(output_dir):
    """
    Интерактивный режим ввода параметров пользователем.

    Args:
        output_dir: Директория для сохранения графиков.
    """
    print("=== ИНТЕРАКТИВНЫЙ РЕЖИМ ===")
    print("Введите параметры модели.")
    print("В () указан допустимый диапазон, в [] — значение по умолчанию.")
    print("Нажмите Enter, чтобы оставить значение по умолчанию.")
   
    defaults = get_default_params()

    # Список параметров с описанием, диапазоном и значением по умолчанию
    param_info = [
        ('alpha', 'α (скорость роста жертв)', '> 0', defaults['alpha']),
        ('beta',  'β (скорость поедания жертв)', '> 0', defaults['beta']),
        ('delta', 'δ (эффективность хищничества)', '> 0', defaults['delta']),
        ('gamma', 'γ (смертность хищников)', '> 0', defaults['gamma']),
        ('x0',    'x₀ (начальная популяция жертв)', '>= 0', defaults['x0']),
        ('y0',    'y₀ (начальная популяция хищников)', '>= 0 (не оба нуля)', defaults['y0']),
        ('t_max', 't_max (время моделирования)', '> 0', defaults['t_max']),
        ('dt',    'dt (шаг интегрирования)', '> 0 и < t_max', defaults['dt']),
    ]

    user_params = {}
    for key, prompt, range_hint, default in param_info:
        raw = input("  %s (%s) [%s]: " % (prompt, range_hint, default)).strip()
        user_params[key] = default if raw == '' else raw

    scenario = {
        'name': 'Пользовательский сценарий',
        'description': 'Параметры, введённые пользователем.',
        'params': user_params
    }

    run_single_scenario(scenario, output_dir, index=99, show_on_screen=True)
    


parser = argparse.ArgumentParser(
    description="Курсовая работа: Модель Лотки-Вольтерра (Вариант №15)"
)
parser.add_argument('--scenario', '-s', type=int, default=None,
                    help='Индекс сценария (начиная с 0)')
parser.add_argument('--scenario-name', type=str, default=None,
                    help='Название сценария')
parser.add_argument('--list-scenarios', action='store_true',
                    help='Показать список сценариев')
parser.add_argument('--interactive', '-i', action='store_true',
                    help='Интерактивный режим')
parser.add_argument('--output', '-o', type=str, default='output',
                    help='Директория для графиков')
parser.add_argument('--no-show', action='store_true',
                    help='Не показывать графики на экране (только сохранить)')
parser.add_argument('--show-all', action='store_true',
                    help='Показывать все графики на экране (по умолчанию только финальный)')

args = parser.parse_args()

try:
    check_matplotlib()
except ImportError as e:
    print()
    print("[КРИТИЧЕСКАЯ ОШИБКА]", e)
    raise SystemExit(1)

output_dir = args.output
print("Директория для результатов:", output_dir)

show_on_screen = False

if args.list_scenarios:
    scenarios = get_all_scenarios()
    print("ДОСТУПНЫЕ СЦЕНАРИИ (%d шт.):" % len(scenarios))
    print("-" * 60)
    for i, sc in enumerate(scenarios):
        print("[%d] %s" % (i, sc['name']))
        print("%s" % sc['description'])
    raise SystemExit(0)

# Режим: интерактивный ввод
if args.interactive:
    interactive_mode(output_dir)
    print()
    print("Готово! Результаты в:", output_dir)
    raise SystemExit(0)

if args.scenario is not None:
    scenarios = get_all_scenarios()
    if 0 <= args.scenario < len(scenarios):
        scenario = scenarios[args.scenario]
        run_single_scenario(scenario, output_dir, index=args.scenario,
                             show_on_screen=show_on_screen)
    else:
        print("[ОШИБКА] Индекс %d вне диапазона [0, %d]" % (
            args.scenario, len(scenarios) - 1))
        raise SystemExit(1)
    raise SystemExit(0)

if args.scenario_name:
    try:
        scenario = get_scenario_by_name(args.scenario_name)
        run_single_scenario(scenario, output_dir, index=0,
                             show_on_screen=show_on_screen)
    except KeyError as e:
        print("[ОШИБКА]", e)
        raise SystemExit(1)
    raise SystemExit(0)

# Режим по умолчанию: запустить все сценарии
run_all_scenarios(output_dir, show_on_screen=show_on_screen)


print("МОДЕЛИРОВАНИЕ ЗАВЕРШЕНО!")
print("Все графики сохранены в:", output_dir)



