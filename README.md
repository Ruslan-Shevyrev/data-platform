# Data Platform

Учебный шаблон. Docker Compose и интеграции не проверены запуском.

## Существующий стенд
Не заменяйте работающий compose вслепую. Сохраните имя Compose-проекта и существующие volumes. Сверьте образ MinIO с рабочим. Новый каталог может создать новые volumes. Не используйте down -v. Пароли предназначены только для локального стенда.

## Запуск
1. При необходимости скопируйте .env.example в .env.
2. docker compose config --quiet
3. docker compose up -d --build
4. MinIO: http://localhost:9001. Создайте bronze и silver, загрузите data/samples/orders.jsonl как bronze/orders/orders.jsonl.
5. Airflow: http://localhost:8089. Пароль: docker compose exec airflow cat /opt/airflow/standalone_admin_password.txt
6. Активируйте orders_etl и запустите вручную. Результат silver/orders/orders.parquet.

## Локальный Python (Windows)
python -m venv .venv

.venv\Scripts\activate

python -m pip install -e .[test]

python -m pytest tests/unit -v

python scripts/examples/query_orders.py

DAG-тесты требуют Linux с Airflow. Для CLI Airflow, которому нужна metadata DB, передайте AIRFLOW__DATABASE__SQL_ALCHEMY_CONN явно: startup задаёт её только дочерним процессам.

Pandas загружает файл в RAM и перезаписывает результат. DuckDB SQL — отдельный пример, не подключён к DAG. Пустые файлы и каталоги — заготовки, будущие сервисы не включены.
