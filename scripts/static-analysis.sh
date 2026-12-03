#!/usr/bin/env bash
set -euo pipefail

report=${ANALYSIS_REPORT:-static-analysis-report.md}
export NO_COLOR=1

start_report() {
    {
        printf '# Фактический отчёт о проверках\n\n'
        printf 'Среда — %s.\n\n' "$(uname -s)"
        printf '````text\n'
        python --version
        java -version 2>&1
        python -m pip list --format=freeze |
            sed -nE '/^(black|flake8|flake8-cognitive-complexity|cognitive_complexity|pyrefly|vulture|bandit|pytest)==/p'
        printf '````\n'
    } > "$report"
}

run_check() {
    local title=$1 status=0
    shift
    {
        printf '\n## %s\n\n' "$title"
        printf '````text\n$'
        printf ' %q' "$@"
        printf '\n'
    } | tee -a "$report"
    if "$@" 2>&1 | tee -a "$report"; then
        status=0
    else
        status=$?
    fi
    printf '````\n\nКод возврата — %s.\n' "$status" | tee -a "$report"
    return "$status"
}

run_stage() {
    case "$1" in
        init) start_report ;;
        black) run_check "1. Black" black --check --diff src tests vulture_whitelist.py ;;
        flake8) run_check "2. Flake8" flake8 src --extend-ignore=CCR001 ;;
        complexity)
            run_check "3. Когнитивная сложность" \
                flake8 src --select=CCR001 --max-cognitive-complexity=7 ;;
        pyrefly) run_check "4. Pyrefly" pyrefly check --config pyrefly.toml ;;
        vulture) run_check "5. Vulture" vulture src vulture_whitelist.py ;;
        bandit) run_check "6. Bandit" bandit -r src ;;
        pytest) run_check "7. Pytest" python -m pytest -q ;;
        *) printf 'Неизвестный шаг — %s\n' "$1" >&2; return 2 ;;
    esac
}

if [[ ${1:-all} == all ]]; then
    for stage in init black flake8 complexity pyrefly vulture bandit pytest; do
        run_stage "$stage"
    done
else
    run_stage "$1"
fi
