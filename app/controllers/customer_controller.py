from fastapi import APIRouter

from app.schemas.common import Id
from app.schemas.customer_schema import CustomerInput, CustomerResponse
from app.services.customer_service import CustomerService

router = APIRouter(prefix="/customers", tags=["Customers"])
service = CustomerService()


@router.post("/", response_model=CustomerResponse, status_code=201)
def create_customer(data: CustomerInput):
    return service.create(data)


@router.get("/", response_model=list[CustomerResponse])
def list_customers():
    return service.get_all()


@router.get("/{id}", response_model=CustomerResponse)
def get_customer(id: Id):
    return service.get_by_id(id)


@router.put("/{id}", response_model=CustomerResponse)
def update_customer(id: Id, data: CustomerInput):
    return service.update(id, data)


@router.delete("/{id}", status_code=204)
def delete_customer(id: Id):
    service.delete(id)
