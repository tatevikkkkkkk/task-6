# Домашнее задание 6 — статический анализ и CI

Татевик Аракелян

[GitHub Actions](https://github.com/tatevikkkkkkk/task-6/actions/workflows/static-analysis.yml) · [Аналитический отчёт](REPORT.md) · [Локальный вывод проверок](analysis/after.md)

Для локального запуска я использовала Python 3.12 и Java 21. Команды запускаются из корня проекта.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt -r requirements-analysis.txt
bash scripts/static-analysis.sh
```

Сценарий сохраняет вывод в `static-analysis-report.md`. В GitHub Actions тот же отчёт появляется в **Summary** и в разделе **Artifacts** успешного запуска под именем `static-analysis-report`.
