# README.md
# Todo CLI

Простое приложение управления задачами из терминала.

## Команды

| Команда | 1. Переключение и обновление кодаbashgit checkout main && git pull
Используйте код с осторожностью.Что делает: Переводит вас на главную ветку и скачивает в неё самый свежий код с GitHub.2. Подготовка файла к сохранениюbashgit add README.md
Используйте код с осторожностью.Что делает: Берет ваш новый файл README.md и кладет его в «коробку» для отправки (индекс Git).3. Создание коммита (сохранение)bashgit commit -m "docs: add README"
Используйте код с осторожностью.Что делает: Намертво упаковывает коробку и подписывает её: «Здесь лежит документация проекта».4. Отправка на сайтbashgit push
Используйте код с осторожностью.Что делает: Загружает созданный коммит с файлом README.md прямо на сайт GitHub в ветку main.5. Создание версии (тега)bashgit tag -a v1.0.0 -m "First release: add, list, done, remove" |
|---------|------------|
| \`add "title"\` | добавить задачу |
| \`list\` | показать список |
| \`done ID\` | отметить выполненной |
| \`remove ID\` | удалить |

## Запуск

\`\`\`bash
python main.py add "купить хлеб"
python main.py list
python main.py done 1
\`\`\`

git checkout main && git pull
git add README.md
git commit -m "docs: add README"
git push

git tag -a v1.0.0 -m "First release: add, list, done, remove"
git push origin --tags