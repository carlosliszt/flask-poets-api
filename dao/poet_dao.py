from database import execute_query

class PoetDAO:
    @staticmethod
    def create(poet_data):
        query = """
            INSERT INTO poets (name, pseudonym, birth_year, death_year, nationality,
                              literary_movement, biography, photo_url)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        return execute_query(
            query,
            (poet_data.get('name'), poet_data.get('pseudonym'), poet_data.get('birth_year'),
             poet_data.get('death_year'), poet_data.get('nationality'),
             poet_data.get('literary_movement'), poet_data.get('biography'),
             poet_data.get('photo_url')),
            commit=True
        )

    @staticmethod
    def find_by_id(poet_id):
        query = "SELECT * FROM poets WHERE id = %s"
        return execute_query(query, (poet_id,), fetch_one=True)

    @staticmethod
    def find_by_name(name):
        query = "SELECT * FROM poets WHERE name = %s"
        return execute_query(query, (name,), fetch_one=True)

    @staticmethod
    def get_all():
        query = "SELECT * FROM poets ORDER BY name"
        return execute_query(query)

    @staticmethod
    def get_with_books(poet_id):
        poet_query = "SELECT * FROM poets WHERE id = %s"
        poet = execute_query(poet_query, (poet_id,), fetch_one=True)

        if poet:
            books_query = """
                SELECT b.*,
                       (SELECT COUNT(*) FROM poems WHERE book_id = b.id) as poems_count
                FROM books b
                WHERE b.poet_id = %s
                ORDER BY b.publication_year DESC
            """
            books = execute_query(books_query, (poet_id,))
            poet['books'] = books

        return poet

    @staticmethod
    def update(poet_id, poet_data):
        query = """
            UPDATE poets
            SET name = %s, pseudonym = %s, birth_year = %s, death_year = %s,
                nationality = %s, literary_movement = %s, biography = %s, photo_url = %s
            WHERE id = %s
        """
        execute_query(
            query,
            (poet_data.get('name'), poet_data.get('pseudonym'), poet_data.get('birth_year'),
             poet_data.get('death_year'), poet_data.get('nationality'),
             poet_data.get('literary_movement'), poet_data.get('biography'),
             poet_data.get('photo_url'), poet_id),
            commit=True,
            fetch_all=False
        )
        return poet_id

    @staticmethod
    def delete(poet_id):
        query = "DELETE FROM poets WHERE id = %s"
        execute_query(query, (poet_id,), commit=True, fetch_all=False)
        return True

