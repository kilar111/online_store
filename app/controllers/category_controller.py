from fastapi import APIRouter

from app.schemas.common import Id
from app.schemas.category_schema import CategoryInput, CategoryResponse
from app.services.category_service import CategoryService

router = APIRouter(prefix="/categories", tags=["Categories"])
service = CategoryService()


@router.post("/", response_model=CategoryResponse, status_code=201)
def create_category(data: CategoryInput):
    return service.create(data)


@router.get("/", response_model=list[CategoryResponse])
def list_categories():
    return service.get_all()


@router.get("/{id}", response_model=CategoryResponse)
def get_category(id: Id):
    return service.get_by_id(id)


@router.put("/{id}", response_model=CategoryResponse)
def update_category(id: Id, data: CategoryInput):
    return service.update(id, data)


@router.delete("/{id}", status_code=204)
def delete_category(id: Id):
    service.delete(id)
