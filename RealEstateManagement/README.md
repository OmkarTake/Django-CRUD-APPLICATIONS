# RealEstate Management

Standalone Django CRUD project using MySQL database `capgemini`.

## Setup
1. Install Python and MySQL 8.
2. Create/confirm the `capgemini` database (do not drop it).
3. Run `pip install -r requirements.txt`.
4. Copy `.env.example` values into your environment and set your real `DB_PASSWORD`.
5. Run `python manage.py makemigrations realestateapp` then `python manage.py migrate`.
6. Run `python manage.py runserver` and open `http://127.0.0.1:8000/`.

The project uses its own app and uniquely named business table: `realestate_property_10`. Django's standard framework tables and migration history are shared in this database; keep all projects on the same Django version.
