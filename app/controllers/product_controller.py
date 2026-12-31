from fastapi import APIRouter

from app.schemas.common import Id
from app.schemas.product_schema import ProductInput, ProductResponse
from app.services.product_service import ProductService

router = APIRouter(prefix="/products", tags=["Products"])
service = ProductService()


@router.post("/", response_model=ProductResponse, status_code=201)
def create_product(data: ProductInput):
    return service.create(data)


@router.get("/", response_model=list[ProductResponse])
def list_products():
    return service.get_all()


@router.get("/{id}", response_model=ProductResponse)
def get_product(id: Id):
    return service.get_by_id(id)


@router.put("/{id}", response_model=ProductResponse)
def update_product(id: Id, data: ProductInput):
    return service.update(id, data)


@router.delete("/{id}", status_code=204)
def delete_product(id: Id):
    service.delete(id)


@router.get("/category/{category_id}", response_model=list[ProductResponse])
def products_by_category(category_id: Id):
    return service.by_category(category_id)
