@echo off
setlocal
cd /d "%~dp0"

echo Проверка текущего репозитория...
git status
if errorlevel 1 (
  echo Ошибка: Git не найден или это не папка репозитория.
  pause
  exit /b 1
)

echo Добавление всех исправлений...
git add .
if errorlevel 1 goto error

git diff --cached --quiet
if not errorlevel 1 (
  echo Новых изменений нет.
  goto push
)

git commit -m "docs: add navigation for all practice days"
if errorlevel 1 goto error

:push
echo Отправка в GitHub, ветка master...
git push origin master
if errorlevel 1 goto error

echo.
echo Готово. Проверить можно на:
echo https://github.com/Strongzol1l/pm01-practice
echo.
git status
pause
exit /b 0

:error
echo.
echo Произошла ошибка. Скопируйте сообщение выше.
pause
exit /b 1
