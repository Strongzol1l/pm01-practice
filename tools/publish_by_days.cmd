@echo off
setlocal
cd /d "%~dp0"

echo Проверка репозитория...
git status
if errorlevel 1 exit /b 1

echo Добавление материалов дней 1-2...
git add day1 docs/day1-2
git commit -m "docs(day1-2): add requirements planning and base notes app"
git tag -f day1-2

echo Добавление материалов дня 3...
git add day3 docs/day3
git commit -m "feat(day3): add domain model repository and architecture"
git tag -f day3

echo Добавление материалов дней 4-5...
git add day4 day5 day4-5 docs/day4-5
git commit -m "feat(day4-5): add file operations sqlite integration and mock api"
git tag -f day4-5

echo Добавление материалов дня 6...
git add day6 docs/day6
git commit -m "test(day6): add test cases bug reports and test results"
git tag -f day6

echo Добавление материалов дня 7...
git add day7 docs/day7
git commit -m "docs(day7): add release notes and finalization materials"
git tag -f day7

echo Добавление материалов дня 8 и финальных документов...
git add day8 docs/day8 final README.md .gitignore build_final_documents.py
git commit -m "docs(day8): add practice report and presentation"
git tag -f day8

echo Добавление материалов дня 9...
git add day9 docs/day9
git commit -m "fix(day9): add reserve day corrections and verification"
git tag -f day9

echo Добавление материалов дней 10-11...
git add day10-11 docs/day10-11 assets/day10-11
git commit -m "integrate(day10-11): add safe archive materials"
git tag -f day10-11

echo Добавление материалов дня 12...
git add day12 docs/day12 assets/day12 summary_12_days.md analyze_zip.py examine_asm.py
git commit -m "docs(day12): add static asm analysis and final materials"
git tag -f day12
git tag -f v1.0-final

echo Отправка ветки master и тегов...
git push origin master
git push origin --tags

echo Готово. Проверка истории:
git log --oneline --decorate --all -12
git status
endlocal
