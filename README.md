# Python_lessons

Учебные задания по Python и автоматизации тестирования.

## lesson_10. PageObject + Allure

Автотесты с паттерном PageObject (Selenium + pytest) и отчётом Allure.

### Требования

- Python 3.10+
- Браузеры Google Chrome и Mozilla Firefox
- Java 8+ и Allure Commandline (для просмотра отчёта)

### Установка

```bash
pip install -r lesson_10/requirements.txt
```

Установка Allure Commandline:

- Windows: `scoop install allure`
- macOS: `brew install allure`

### Запуск тестов и формирование результатов

```bash
pytest lesson_10 --alluredir=lesson_10/allure-results
```

### Просмотр отчёта

```bash
allure serve lesson_10/allure-results
```

Отчёт откроется в браузере автоматически. Остановить сервер: `Ctrl+C`.

> [!NOTE]
> Папки `allure-results` и `allure-report` не хранятся в репозитории, они добавлены в `.gitignore`.

### Проверка стиля кода

```bash
flake8 lesson_10
```

### Структура

- `lesson_10/*_page.py` — Page-классы
- `lesson_10/test_*.py` — тесты
- `lesson_10/requirements.txt` — зависимости
