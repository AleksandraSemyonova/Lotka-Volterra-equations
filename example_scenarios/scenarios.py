#!/usr/bin/env python3


"""
МОДУЛЬ 4: Набор предопределённых сценариев для модели Лотки-Вольтерра.
"""

from typing import Dict, List, Any


SCENARIOS = [
    {
        'name': 'Равновесие',
        'description': (
            'Начальные условия точно в точке равновесия (x0 = gamma/delta, '
            'y0 = alpha/beta). Популяции не меняются — система в покое.'
        ),
        'params': {
            'alpha': 1.0, 'beta': 0.1, 'delta': 0.075, 'gamma': 1.5,
            'x0': 20.0, 'y0': 10.0, 't_max': 50.0, 'dt': 0.01
        },
        'expected_behavior': 'Прямые горизонтальные линии — популяции постоянны.'
    },
    {
        'name': 'Эффективные хищники',
        'description': (
            'Высокая эффективность превращения жертв в хищников (delta=0.15). '
            'Хищники быстро размножаются и сильно подавляют жертв.'
        ),
        'params': {
            'alpha': 1.0, 'beta': 0.2, 'delta': 0.15, 'gamma': 1.0,
            'x0': 10.0, 'y0': 5.0, 't_max': 50.0, 'dt': 0.01
        },
        'expected_behavior': 'Быстрые колебания с резкими пиками хищников.'
    },
    {
        'name': 'Эффективные жертвы',
        'description': (
            'Высокая скорость роста жертв (alpha=2.0) и низкая смертность хищников. '
            'Жертвы доминируют, хищники не успевают их контролировать.'
        ),
        'params': {
            'alpha': 2.0, 'beta': 0.05, 'delta': 0.05, 'gamma': 0.5,
            'x0': 10.0, 'y0': 5.0, 't_max': 50.0, 'dt': 0.01
        },
        'expected_behavior': 'Жертвы значительно превосходят хищников по численности.'
    }
]


def get_scenario_by_name(name):
    """
    Поиск сценария по имени.

    Args:
        name: Название сценария.

    Returns:
        Dict[str, Any]: Словарь с данными сценария.

    Raises:
        KeyError: Если сценарий с таким именем не найден.
    """
    for scenario in SCENARIOS:
        if scenario['name'].lower() == name.lower():
            return scenario
    available = ', '.join(s['name'] for s in SCENARIOS)
    raise KeyError("Сценарий '%s' не найден. Доступные: %s" % (name, available))


def list_scenarios():
    """
    Возвращает список названий всех доступных сценариев.

    Returns:
        List[str]: Список строк с названиями сценариев.
    """
    return [scenario['name'] for scenario in SCENARIOS]


def get_all_scenarios():
    """
    Возвращает копию списка всех сценариев.

    Returns:
        List[Dict[str, Any]]: Список словарей с данными сценариев.
    """
    return [dict(scenario) for scenario in SCENARIOS]


