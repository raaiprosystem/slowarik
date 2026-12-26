# Словарик: журнал и инструкция

Сайт: https://raaiprosystem.github.io/slowarik/
Источник кода: https://claude.ai/artifact/HAtocK5q65GFsJMdqvDyB4
База: Supabase, проект nsueurxxtjjernkbrhhw, таблица public.slovarik (user_id, id, data)

## Как обновить сайт (для Claude)
1. Прочитать артефакт (read_artifact): он сохранит index.html в контейнер.
2. git clone https://github.com/raaiprosystem/slowarik
3. GH_TOKEN=<новый ключ от владелицы> python3 slowarik/tools/update.py <путь к index.html>
Ключ в репозиторий и в память не записывать.

## Правила
Менять только нужное место, не трогать работающее, перед изменениями предупреждать, не делать дубликатов.

## 26.12.2026
- В Supabase скопированы 266 слов и 4 служебные записи (разовая копия, сверена).
- Сайт выложен на GitHub Pages, ваши данные в файл не включены.
- Добавлены tools/update.py и этот журнал.
- Без Claude не работают: «Перевести», «Объяснить ошибку», тренировка по ошибкам.
