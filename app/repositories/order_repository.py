from app.repositories.base_repository import BaseRepository


class OrderRepository(BaseRepository):
    def get_all(self):
        self.cursor.execute("SELECT * FROM orders ORDER BY id DESC")
        return self.cursor.fetchall()

    def by_customer(self, customer_id):
        self.cursor.execute(
            "SELECT * FROM orders WHERE customer_id = %s ORDER BY id DESC",
            (customer_id,),
        )
        return self.cursor.fetchall()

    def get_by_id(self, id):
        self.cursor.execute("SELECT * FROM orders WHERE id = %s", (id,))
        order = self.cursor.fetchone()
        if order:
            self.cursor.execute(
                "SELECT * FROM order_items WHERE order_id = %s ORDER BY product_id", (id,)
            )
            order["items"] = self.cursor.fetchall()
        return order

    def lock_status(self, id):
        self.cursor.execute("SELECT status FROM orders WHERE id = %s FOR UPDATE", (id,))
        return self.cursor.fetchone()

    def lock_product(self, id):
        self.cursor.execute(
            "SELECT price, stock_quantity FROM products WHERE id = %s FOR UPDATE", (id,)
        )
        return self.cursor.fetchone()

    def change_stock(self, id, difference):
        self.cursor.execute(
            "UPDATE products SET stock_quantity = stock_quantity + %s WHERE id = %s",
            (difference, id),
        )

    def insert_order(self, customer_id, total):
        self.cursor.execute(
            "INSERT INTO orders (customer_id, total_amount) VALUES (%s, %s) RETURNING id",
            (customer_id, total),
        )
        return self.cursor.fetchone()["id"]

    def insert_item(self, order_id, item):
        self.cursor.execute(
            """INSERT INTO order_items (order_id, product_id, quantity, unit_price)
               VALUES (%s, %s, %s, %s)""",
            (order_id, item.product_id, item.quantity, item.unit_price),
        )

    def set_status(self, id, status):
        self.cursor.execute("UPDATE orders SET status = %s WHERE id = %s", (status, id))
