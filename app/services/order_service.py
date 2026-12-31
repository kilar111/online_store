from app.database.connection import transaction
from app.models.order import OrderItem, Status
from app.repositories.customer_repository import CustomerRepository
from app.repositories.order_repository import OrderRepository
from app.services.common import require, StoreError


class OrderService:
    next_status = {
        Status.PENDING: Status.CONFIRMED,
        Status.CONFIRMED: Status.PROCESSING,
        Status.PROCESSING: Status.SHIPPED,
        Status.SHIPPED: Status.DELIVERED,
    }

    def create(self, data):
        with transaction() as cursor:
            require(CustomerRepository(cursor).get_by_id(data.customer_id), "Customer")
            repo = OrderRepository(cursor)
            items = []
            # Always lock products in the same order, even for reversed carts.
            for line in sorted(data.items, key=lambda item: item.product_id):
                product = require(repo.lock_product(line.product_id), "Product")
                if product["stock_quantity"] < line.quantity:
                    raise StoreError(409, f"Insufficient stock for product {line.product_id}")
                items.append(OrderItem(line.product_id, line.quantity, product["price"]))
                repo.change_stock(line.product_id, -line.quantity)

            total = sum(item.subtotal for item in items)
            order_id = repo.insert_order(data.customer_id, total)
            for item in items:
                repo.insert_item(order_id, item)
            return repo.get_by_id(order_id)

    def get_all(self):
        with transaction() as cursor:
            return OrderRepository(cursor).get_all()

    def get_by_id(self, id):
        with transaction() as cursor:
            return require(OrderRepository(cursor).get_by_id(id), "Order")

    def by_customer(self, customer_id):
        with transaction() as cursor:
            require(CustomerRepository(cursor).get_by_id(customer_id), "Customer")
            return OrderRepository(cursor).by_customer(customer_id)

    def update_status(self, id, status):
        with transaction() as cursor:
            repo = OrderRepository(cursor)
            current = require(repo.lock_status(id), "Order")["status"]
            if status == Status.CANCELLED:
                if current not in (Status.PENDING, Status.CONFIRMED, Status.PROCESSING):
                    raise StoreError(409, "This order cannot be cancelled")
                for item in repo.get_by_id(id)["items"]:
                    repo.change_stock(item["product_id"], item["quantity"])
            elif self.next_status.get(current) != status:
                raise StoreError(409, f"Cannot change {current} to {status}")
            repo.set_status(id, status.value)
            return repo.get_by_id(id)
