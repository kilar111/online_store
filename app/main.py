import psycopg2
from fastapi import FastAPI
from fastapi.responses import JSONResponse

from app.controllers import category_controller, customer_controller
from app.controllers import order_controller, product_controller
from app.services.common import StoreError

app = FastAPI(title="Online Store Management System", version="1.0.0")
for controller in (category_controller, product_controller, customer_controller, order_controller):
    app.include_router(controller.router)


@app.get("/")
def home():
    return {"message": "Welcome to Online Store Management System"}


@app.get("/health")
def health_check():
    return {"status": "Running"}


@app.exception_handler(StoreError)
async def store_error(request, exc):
    return JSONResponse({"detail": str(exc)}, status_code=exc.code)


@app.exception_handler(psycopg2.Error)
async def database_error(request, exc):
    if isinstance(exc, psycopg2.errors.UniqueViolation):
        code, message = 409, "Category name or customer email already exists"
    elif isinstance(exc, psycopg2.IntegrityError):
        code, message = 409, "Record is still referenced or violates a database rule"
    elif isinstance(exc, psycopg2.DataError):
        code, message = 409, "Value outside database limits"
    elif isinstance(exc, psycopg2.OperationalError):
        code, message = 503, "Database unavailable. Check connection settings."
    else:
        code, message = 500, "Database operation failed"
    return JSONResponse({"detail": message}, status_code=code)
