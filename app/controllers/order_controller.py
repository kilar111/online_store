from fastapi import APIRouter

from app.models.order import Status
from app.schemas.common import Id
from app.schemas.order_schema import OrderInput, OrderResponse, OrderSummary, StatusInput
from app.services.order_service import OrderService

router = APIRouter(prefix="/orders", tags=["Orders"])
service = OrderService()


@router.post("/", status_code=201, response_model=OrderResponse)
def create_order(data: OrderInput):
    return service.create(data)


@router.get("/", response_model=list[OrderSummary])
def list_orders():
    return service.get_all()


@router.get("/customer/{customer_id}", response_model=list[OrderSummary])
def customer_orders(customer_id: Id):
    return service.by_customer(customer_id)


@router.get("/{id}", response_model=OrderResponse)
def get_order(id: Id):
    return service.get_by_id(id)


@router.patch("/{id}/status", response_model=OrderResponse)
def update_status(id: Id, data: StatusInput):
    return service.update_status(id, data.status)


@router.patch("/{id}/cancel", response_model=OrderResponse)
def cancel_order(id: Id):
    return service.update_status(id, Status.CANCELLED)
