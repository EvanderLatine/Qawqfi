# Шаги по конфигурации и запуску Qawafi

1. **Подготовьте окружение.** Убедитесь, что установлен `python3.10`, `pip`, `git`, а также системные зависимости для TensorFlow (Build Essentials, libffi, libssl при необходимости). Перейдите в каталог репозитория `cd ~/code/qawafi`.
2. **Создайте виртуальное окружение.**
   ```bash
   python3.10 -m venv .venv310
   source .venv310/bin/activate
   python -m pip install --upgrade pip
   ```
3. **Установите зависимости сервера.**
   ```bash
   pip install -r qawafi_server/qawafi_server_requirements.txt
   ```
   При необходимости добавьте дополнительные пакеты (например, `gdown`) тем же способом.
4. **Подготовьте переменные окружения.** Для локального запуска без тяжёлых моделей экспортируйте:
   ```bash
   export PYTHONPATH=$(pwd)
   export QAWAFI_SKIP_ANALYZER=1
   export QAWAFI_USE_CBHGS=0
   ```
   Когда модели будут доступны, снимите флаги и оставьте только `PYTHONPATH`.
5. **Загрузите модели (опционально сейчас, обязательно для полной функциональности).** Получите файл `deep-learning-models.zip` с Google Drive ID `1P8t7wfjxgLSSdVA9fZ5UYHq9iQ6bkz9G`, поместите его в корень репозитория и распакуйте: `unzip deep-learning-models.zip`. Убедитесь, что путь `./deep-learning-models/...` содержит веса и токенизаторы.
6. **Выполните миграции базы.**
   ```bash
   PYTHONPATH=$(pwd) python qawafi_server/manage.py migrate
   ```
7. **Запустите сервер.**
   ```bash
   PYTHONPATH=$(pwd) python qawafi_server/manage.py runserver 0.0.0.0:8000
   ```
   При включённых флагах `QAWAFI_SKIP_ANALYZER` и `QAWAFI_USE_CBHGS` запуск произойдёт без диакритизатора.
8. **Проверьте API.**
   ```bash
   curl -X POST http://127.0.0.1:8000/api/analyze \
        -d "baits=قفا نبك من ذكرى حبيب ومنزل"
   ```
   После успешного отклика можно отключать флаги, загружать модели и повторно стартовать сервер для полноценного анализа.
