from app.repositories.customer_repository import CustomerRepository
from app.services.common import CrudService


class CustomerService(CrudService):
    def __init__(self):
        super().__init__(CustomerRepository, "Customer")
