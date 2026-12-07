#!/bin/bash
# ============================================================
# Скрипт запуска курсовой работы: Модель Лотки-Вольтерра
# Вариант № 15
# ============================================================

set -e

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo -e "${GREEN}============================================================${NC}"
echo -e "${GREEN}  КУРСОВАЯ РАБОТА: МОДЕЛЬ ЛОТКИ-ВОЛЬТЕРРА (Вариант №15)    ${NC}"
echo -e "${GREEN}============================================================${NC}"
echo ""

# Переходим в директорию, где лежит скрипт
cd "$(dirname "$0")"

# Создаём папку для результатов
mkdir -p output

# -----------------------------------------------------------
# Шаг 1: Проверка Python
# -----------------------------------------------------------
echo -e "${YELLOW}[1/3] Проверка Python...${NC}"

PYTHON_CMD=""
if command -v python3 >/dev/null 2>&1; then
    PYTHON_CMD="python3"
elif command -v python >/dev/null 2>&1; then
    PYTHON_CMD="python"
else
    echo -e "${RED}[ОШИБКА] Python не найден!${NC}"
    echo "Установите: sudo apt install python3 python3-pip"
    exit 1
fi

PYTHON_VERSION=$($PYTHON_CMD --version 2>&1)
echo -e "${GREEN}  Найден: ${PYTHON_VERSION}${NC}"

# -----------------------------------------------------------
# Шаг 2: Проверка matplotlib
# -----------------------------------------------------------
echo -e "${YELLOW}[2/3] Проверка matplotlib...${NC}"

if ! $PYTHON_CMD -c "import matplotlib" 2>/dev/null; then
    echo -e "${YELLOW}  Устанавливаем matplotlib...${NC}"
    pip3 install --user matplotlib || $PYTHON_CMD -m pip install --user matplotlib
    echo -e "${GREEN}  matplotlib установлен.${NC}"
else
    echo -e "${GREEN}  matplotlib уже установлен.${NC}"
fi

# -----------------------------------------------------------
# Шаг 3: Запуск
# -----------------------------------------------------------
echo -e "${YELLOW}[3/3] Запуск программы...${NC}"
echo ""

$PYTHON_CMD main_program.py "$@"

EXIT_CODE=$?

echo ""
if [ $EXIT_CODE -eq 0 ]; then
    echo -e "${GREEN}============================================================${NC}"
    echo -e "${GREEN}  Работа завершена успешно!                                ${NC}"
    echo -e "${GREEN}  Графики сохранены в папке: ./output/                     ${NC}"
    echo -e "${GREEN}============================================================${NC}"
else
    echo -e "${RED}============================================================${NC}"
    echo -e "${RED}  Ошибка (код: $EXIT_CODE)                                  ${NC}"
    echo -e "${RED}============================================================${NC}"
fi

exit $EXIT_CODE


