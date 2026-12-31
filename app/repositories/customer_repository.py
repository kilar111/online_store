from app.models.customer import Customer
from app.repositories.base_repository import BaseRepository


class CustomerRepository(BaseRepository):
    def _one(self):
        row = self.cursor.fetchone()
        return Customer(**row) if row else None

    def create(self, data):
        self.cursor.execute(
            """INSERT INTO customers (full_name, email, contact_number, delivery_address)
               VALUES (%s, %s, %s, %s) RETURNING *""",
            (data.full_name, data.email, data.contact_number, data.delivery_address),
        )
        return self._one()

    def get_all(self):
        self.cursor.execute("SELECT * FROM customers ORDER BY id")
        return [Customer(**row) for row in self.cursor.fetchall()]

    def get_by_id(self, id):
        self.cursor.execute("SELECT * FROM customers WHERE id = %s", (id,))
        return self._one()

    def update(self, id, data):
        self.cursor.execute(
            """UPDATE customers SET full_name = %s, email = %s, contact_number = %s, delivery_address = %s
               WHERE id = %s RETURNING *""",
            (data.full_name, data.email, data.contact_number, data.delivery_address, id),
        )
        return self._one()

    def delete(self, id):
        self.cursor.execute("DELETE FROM customers WHERE id = %s RETURNING id", (id,))
        return self.cursor.fetchone()
