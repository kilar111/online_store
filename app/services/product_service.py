from app.repositories.category_repository import CategoryRepository
from app.database.connection import transaction
from app.services.common import require
from app.repositories.product_repository import ProductRepository
from app.services.common import CrudService


class ProductService(CrudService):
    def __init__(self):
        super().__init__(ProductRepository, "Product")

    def validate(self, cursor, data):
        require(CategoryRepository(cursor).get_by_id(data.category_id), "Category")

    def by_category(self, category_id):
        with transaction() as cursor:
            require(CategoryRepository(cursor).get_by_id(category_id), "Category")
            return ProductRepository(cursor).by_category(category_id)
