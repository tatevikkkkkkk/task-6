# Фактический отчёт о проверках

Среда — Darwin.

````text
Python 3.12.14
openjdk version "21.0.13.1" 2026-11-17 LTS
OpenJDK Runtime Environment Zulu21.54+201-CA (build 21.0.13.1+2-LTS)
OpenJDK 64-Bit Server VM Zulu21.54+201-CA (build 21.0.13.1+2-LTS, mixed mode, sharing)
bandit==1.9.4
black==26.3.1
cognitive_complexity==1.3.0
flake8==7.3.0
pyrefly==0.58.0
pytest==8.1.1
vulture==2.16
````

## 1. Black

````text
$ black --check --diff src tests vulture_whitelist.py
All done! ✨ 🍰 ✨
18 files would be left unchanged.
````

Код возврата — 0.

## 2. Flake8

````text
$ flake8 src --extend-ignore=CCR001
````

Код возврата — 0.

## 3. Когнитивная сложность

````text
$ flake8 src --select=CCR001 --max-cognitive-complexity=7
````

Код возврата — 0.

## 4. Pyrefly

````text
$ pyrefly check --config pyrefly.toml
 INFO Checking project configured at `pyrefly.toml`
 INFO 0 errors
````

Код возврата — 0.

## 5. Vulture

````text
$ vulture src vulture_whitelist.py
````

Код возврата — 0.

## 6. Bandit

````text
$ bandit -r src
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.14
Run started:2026-12-03 21:26:02.226446+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 510
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 1

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):
````

Код возврата — 0.

## 7. Pytest

````text
$ python -m pytest -q
........................................................................ [100%]
72 passed in 5.50s
````

Код возврата — 0.
