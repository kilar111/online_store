from app.repositories.category_repository import CategoryRepository
from app.services.common import CrudService


class CategoryService(CrudService):
    def __init__(self):
        super().__init__(CategoryRepository, "Category")
