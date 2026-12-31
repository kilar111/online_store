from app.models.category import Category
from app.repositories.base_repository import BaseRepository


class CategoryRepository(BaseRepository):
    def _one(self):
        row = self.cursor.fetchone()
        return Category(**row) if row else None

    def create(self, data):
        self.cursor.execute(
            """INSERT INTO categories (name, description)
               VALUES (%s, %s) RETURNING *""",
            (data.name, data.description),
        )
        return self._one()

    def get_all(self):
        self.cursor.execute("SELECT * FROM categories ORDER BY id")
        return [Category(**row) for row in self.cursor.fetchall()]

    def get_by_id(self, id):
        self.cursor.execute("SELECT * FROM categories WHERE id = %s", (id,))
        return self._one()

    def update(self, id, data):
        self.cursor.execute(
            """UPDATE categories SET name = %s, description = %s
               WHERE id = %s RETURNING *""",
            (data.name, data.description, id),
        )
        return self._one()

    def delete(self, id):
        self.cursor.execute("DELETE FROM categories WHERE id = %s RETURNING id", (id,))
        return self.cursor.fetchone()
