# Конфигурация и запуск Qawafi

## 1. Предварительные требования
- Python 3.10 + `pip` и `git`.
- Утилиты `virtualenv` (или встроенный `venv`), `curl`, по необходимости `gdown`/`unzip` для моделей.
- GPU опционален; TensorFlow настроен на автоматическое ограничение памяти.

## 2. Подготовка окружения
```bash
cd ~/code/qawafi
python3.10 -m venv .venv310
source .venv310/bin/activate
python -m pip install --upgrade pip
pip install -r qawafi_server/qawafi_server_requirements.txt
```
> В Windows активируйте `.\.venv310\Scripts\activate`.

## 3. Переменные окружения
При запуске в корне репозитория укажите:
```bash
export PYTHONPATH=$(pwd)
export QAWAFI_SKIP_ANALYZER=1      # пропустить загрузку анализатора, если нет весов
export QAWAFI_USE_CBHGS=0          # отключить инициализацию CBHG-диакритизатора
```
Снимите два последних флага, когда подготовите модели. Параметр `DIACRITIZER_HOST_URL` по умолчанию `http://127.0.0.1:8080` и переопределяется обычным `export`.

## 4. Модели и анализатор
`qawafi_server/bait_analysis.py` скачивает архив `deep-learning-models.zip` (Google Drive ID `1P8t7wfjxgLSSdVA9fZ5UYHq9iQ6bkz9G`). Если автоматическая загрузка недоступна, скачайте архив вручную, поместите в корень и распакуйте: `unzip deep-learning-models.zip`. Внутри должны появиться каталоги `meters_model`, `embeddings_extractor_model`, `baits_embeddings`, `era_classification_models_shorter_context`, `theme_classification_model`. После распаковки снимите `QAWAFI_SKIP_ANALYZER` и перезапустите сервер, чтобы включить полнофункциональный анализ.

## 5. Миграции базы данных
```bash
PYTHONPATH=$(pwd) python qawafi_server/manage.py migrate
```
использует встроенную SQLite (`qawafi_server/db.sqlite3`) и не требует дополнительной настройки.

## 6. Запуск сервера
```bash
env PYTHONPATH=$(pwd) \
    QAWAFI_SKIP_ANALYZER=1 \
    QAWAFI_USE_CBHGS=0 \
    .venv310/bin/python qawafi_server/manage.py runserver 0.0.0.0:8000
```
Команда запускает сервер прямо через `python` внутри `.venv310`. Чтобы оставить его работать в фоне и собрать логи, используйте:
```bash
env PYTHONPATH=$(pwd) QAWAFI_SKIP_ANALYZER=1 QAWAFI_USE_CBHGS=0 \
    .venv310/bin/python qawafi_server/manage.py runserver 0.0.0.0:8000 \
    > /tmp/qawafi_run.log 2>&1 & echo $! > /tmp/qawafi_run.pid
tail -f /tmp/qawafi_run.log        # мониторинг
kill $(cat /tmp/qawafi_run.pid)    # остановка
```
REST API доступен по `http://127.0.0.1:8000/`, основной endpoint — `POST /api/analyze`.

## 7. Проверка работоспособности
```bash
curl -X POST http://127.0.0.1:8000/api/analyze \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -d "baits=قفا نبك من ذكرى حبيب ومنزل"
```
Используйте `curl -I http://127.0.0.1:8000/` или просматривайте `/tmp/qawafi_run.log`, чтобы убедиться в корректных ответах. Для автоматической проверки также подойдёт `PYTHONPATH=$(pwd) python qawafi_server/manage.py test qawafi_api`.

## 8. Полезные утилиты
- Админ-консоль Django: `PYTHONPATH=$(pwd) python qawafi_server/manage.py shell`.
- Форматирование перед коммитом: `black qawafi_server && isort qawafi_server`.
