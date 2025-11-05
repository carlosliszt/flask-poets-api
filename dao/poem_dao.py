from database import execute_query

class PoemDAO:
    @staticmethod
    def create(poem_data):
        query = """
            INSERT INTO poems (title, book_id, content, page_number, verses_count,
                              stanzas_count, style, theme, notes)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        return execute_query(
            query,
            (poem_data.get('title'), poem_data.get('book_id'), poem_data.get('content'),
             poem_data.get('page_number'), poem_data.get('verses_count'),
             poem_data.get('stanzas_count'), poem_data.get('style'),
             poem_data.get('theme'), poem_data.get('notes')),
            commit=True
        )

    @staticmethod
    def find_by_id(poem_id):
        query = """
            SELECT pm.*, b.title as book_title, p.name as poet_name
            FROM poems pm
            LEFT JOIN books b ON pm.book_id = b.id
            LEFT JOIN poets p ON b.poet_id = p.id
            WHERE pm.id = %s
        """
        return execute_query(query, (poem_id,), fetch_one=True)

    @staticmethod
    def find_by_title_and_book(title, book_id):
        query = "SELECT * FROM poems WHERE title = %s AND book_id = %s"
        return execute_query(query, (title, book_id), fetch_one=True)

    @staticmethod
    def get_all():
        query = """
            SELECT pm.*, b.title as book_title, p.name as poet_name
            FROM poems pm
            LEFT JOIN books b ON pm.book_id = b.id
            LEFT JOIN poets p ON b.poet_id = p.id
            ORDER BY pm.title
        """
        return execute_query(query)

    @staticmethod
    def update(poem_id, poem_data):
        query = """
            UPDATE poems
            SET title = %s, book_id = %s, content = %s, page_number = %s,
                verses_count = %s, stanzas_count = %s, style = %s, theme = %s, notes = %s
            WHERE id = %s
        """
        execute_query(
            query,
            (poem_data.get('title'), poem_data.get('book_id'), poem_data.get('content'),
             poem_data.get('page_number'), poem_data.get('verses_count'),
             poem_data.get('stanzas_count'), poem_data.get('style'),
             poem_data.get('theme'), poem_data.get('notes'), poem_id),
            commit=True,
            fetch_all=False
        )
        return poem_id

    @staticmethod
    def delete(poem_id):
        query = "DELETE FROM poems WHERE id = %s"
        execute_query(query, (poem_id,), commit=True, fetch_all=False)
        return True

