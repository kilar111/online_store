# Online Store Management System

Python 3.12, FastAPI, Pydantic 2, PostgreSQL and Psycopg 2. All queries use SQL directly.
This is a local coursework API with no authentication. Keep it on localhost.

## Setup in PyCharm on Windows

1. Open the folder containing this README as a project. In the terminal run the commands below.

   
       python -m venv .venv
       .\.venv\Scripts\python.exe -m pip install -r requirements.txt
       Copy-Item .env.example .env

2. Set PyCharm's interpreter to .venv\Scripts\python.exe.
3. In pgAdmin connect to PostgreSQL. Open Query Tool on the postgres database with auto-commit enabled.
   Run sql/create_database.sql once. Refresh Databases. Open a **new Query Tool on online_store** and
   execute sql/schema.sql once. The scripts expect a fresh database. If the name is taken, choose a new
   database name and match DB_NAME in .env. Never reset an existing database to install this project.
4. Edit .env with the actual host, port, database name, username and password.
   Quote passwords containing spaces or #. Existing environment variables take precedence.
   Keep .env out of Git. Only .env.example belongs in the submission.
5. From the project root run

       .\.venv\Scripts\python.exe -m uvicorn app.main:app --reload

6. Visit [Swagger UI](http://127.0.0.1:8000/docs) or [ReDoc](http://127.0.0.1:8000/redoc).
   GET /health checks the server. GET /categories/ also checks database access.
   For 503 check the PostgreSQL service, port and credentials. For a missing table, verify the
   selected database and run the schema there. Stop the server with Ctrl+C.

## Workflow

POST to /categories/, /products/ and /customers/ in that order. Use the IDs returned by the API.
Each resource has GET /, GET /{id}, PUT /{id} (full replacement) and DELETE /{id}.
Filter with GET /products/category/{category_id}. Referenced rows cannot be deleted.
Email addresses use a common ASCII format and are stored in lowercase. Phone numbers accept
7 to 15 digits with an optional leading +. Send prices as decimal strings for exact cents.

Example POST /orders/ body using example IDs

    {"customer_id":1,"items":[{"product_id":1,"quantity":2},{"product_id":2,"quantity":1}]}

GET /orders/ and GET /orders/customer/{customer_id} return summaries. GET /orders/{id} includes lines.
A cart accepts 1 to 100 distinct products. Prices come from locked product rows. Historical unit prices
are retained. Monetary responses are decimal strings. For PATCH /orders/{id}/status use
{"status":"Confirmed"}. Move one step at a time from Pending through Confirmed, Processing,
Shipped and Delivered. PATCH /orders/{id}/cancel takes no body. Cancellation is allowed before
shipment. Both cancellation routes restore stock exactly once. Invalid input returns 422,
missing records 404, and stock, relationship, duplicate or state conflicts 409.

## Tests

Use a disposable database. Test runs create records including order history.
Import OnlineStore.postman_collection.json in Postman and run the whole collection in order.
The first request sets a run identifier. Later requests capture and reuse real IDs.
Alternatively, with the API running on localhost port 8000, open another terminal and run

    .\.venv\Scripts\python.exe tests/check_api.py

The Python runner reads the collection, checks 49 HTTP responses, then checks concurrent checkout,
the full delivery sequence and rejection of cancellation after delivery.

## Design

Controllers accept validated schemas and call services. Services own business rules and transaction
boundaries. Repositories execute parameterized statements on the shared cursor. Models represent
entities and immutable order lines. The database connection context commits on success and rolls
back on exceptions. Categories have many products. Customers have many orders. Orders and products
are linked by order_items.

## Repository

[GitHub project](https://github.com/kilar111/online_store)

