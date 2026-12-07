<img width="1920" height="1200" alt="image" src="https://github.com/user-attachments/assets/ba1a6a9b-f4ed-4e1b-b6e3-d2c30c88c46f" /># Визуализация модели Лотки-Вольтерра

Описание

Курсовая работа по моделированию динамики популяций хищников и жертв.
Вариант № 15.

Система уравнений:
- dx/dt = α·x - β·x·y (жертвы)
- dy/dt = δ·x·y - γ·y (хищники)

Требования:

    python3

    matplotlib
    
## Настройка пути к примерам

Сценарии моделирования лежат в отдельной папке `example_scenarios`, которая находится **рядом** с папкой проекта (не внутри неё).

Структура папок должна быть такой:

    C:\MyPhytonProjects\
    ├── Lotka-Volterra equations\   ← папка проекта
    │   ├── main_program.py
    │   ├── validator.py
    │   ├── solver.py
    │   ├── visualizer.py
    │   └── run.sh
    └── example_scenarios\          ← отдельная папка с примерами
        ├── __init__.py
        └── scenarios.py

Чтобы Python нашёл папку `example_scenarios`, перед запуском нужно указать путь к ней через переменную окружения `PYTHONPATH`.

### Windows (PowerShell)

    $env:PYTHONPATH="C:\MyPhytonProjects"
    python main_program.py

### Windows (cmd)

    set PYTHONPATH=C:\MyPhytonProjects
    python main_program.py

### Linux / macOS

    export PYTHONPATH="$(dirname "$PWD")"
    python3 main_program.py

### Через run.sh (Linux/macOS)

Путь к примерам уже настроен автоматически в скрипте `run.sh`, поэтому достаточно просто выполнить:

    chmod +x run.sh
    ./run.sh

**Важно:** путь в команде `PYTHONPATH` должен указывать на папку, **внутри которой лежит** `example_scenarios`. Если у тебя проект в другом месте, замени путь на свой.

Пример использования

Чтобы запустить, используйте

    python3 main_program.py

Для запуска конкретного сценария:

    python3 main_program.py --scenario 0

Интерактивный режим:

    python3 main_program.py --interactive

Показать все графики на экране:

    python3 main_program.py --show-all

На Linux можно использовать скрипт:

    chmod +x run.sh
    ./run.sh

Дополнительно

Доступные флаги запуска:

    --scenario, -s       Запуск конкретного сценария (0, 1, 2)
    --scenario-name      Запуск сценария по названию
    --list-scenarios     Показать список сценариев
    --interactive, -i    Интерактивный ввод параметров
    --output, -o         Указать папку для результатов
    --no-show            Не показывать графики на экране
    --show-all           Показать все графики на экране
    --help, -h           Справка

Описание сценариев:

    0. Равновесие — система в покое, популяции постоянны
    1. Эффективные хищники — быстрые колебания с резкими пиками
    2. Эффективные жертвы — большие амплитуды колебаний

Структура проекта:

   Структура проекта:

    Lotka-Volterra equations/
    ├── main_program.py      — Главная программа
    ├── validator.py         — Модуль валидации параметров
    ├── solver.py            — Модуль численного решения ОДУ
    ├── visualizer.py        — Модуль построения графиков
    ├── run.sh               — Скрипт запуска для Linux
    ├── README.md            — Документация
    └── output/              — Папка для результатов

    example_scenarios/       — Отдельная папка с примерами сценариев
    ├── __init__.py
    └── scenarios.py

Автор

Семенова Александра Сергеевна. Студентка Политехнического университета им. Петра Великого второго курса по направлению "Биоинженерия и биоинформатика"
Курсовая работа по теме "Визуализация модели Лотки-Вольтерра"
Вариант № 15
