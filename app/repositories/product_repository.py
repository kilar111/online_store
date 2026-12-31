from app.models.product import Product
from app.repositories.base_repository import BaseRepository


class ProductRepository(BaseRepository):
    def _one(self):
        row = self.cursor.fetchone()
        return Product(**row) if row else None

    def create(self, data):
        self.cursor.execute(
            """INSERT INTO products (name, description, price, stock_quantity, category_id)
               VALUES (%s, %s, %s, %s, %s) RETURNING *""",
            (data.name, data.description, data.price, data.stock_quantity, data.category_id),
        )
        return self._one()

    def get_all(self):
        self.cursor.execute("SELECT * FROM products ORDER BY id")
        return [Product(**row) for row in self.cursor.fetchall()]

    def get_by_id(self, id):
        self.cursor.execute("SELECT * FROM products WHERE id = %s", (id,))
        return self._one()

    def update(self, id, data):
        self.cursor.execute(
            """UPDATE products SET name = %s, description = %s, price = %s, stock_quantity = %s, category_id = %s
               WHERE id = %s RETURNING *""",
            (data.name, data.description, data.price, data.stock_quantity, data.category_id, id),
        )
        return self._one()

    def delete(self, id):
        self.cursor.execute("DELETE FROM products WHERE id = %s RETURNING id", (id,))
        return self.cursor.fetchone()


    def by_category(self, category_id):
        self.cursor.execute(
            "SELECT * FROM products WHERE category_id = %s ORDER BY id", (category_id,)
        )
        return [Product(**row) for row in self.cursor.fetchall()]
