from database import execute_query

class BookDAO:
    @staticmethod
    def create(book_data):
        query = """
            INSERT INTO books (title, poet_id, publication_year, publisher, isbn,
                              pages, language, edition, description, cover_url)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        return execute_query(
            query,
            (book_data.get('title'), book_data.get('poet_id'), book_data.get('publication_year'),
             book_data.get('publisher'), book_data.get('isbn'), book_data.get('pages'),
             book_data.get('language'), book_data.get('edition'), book_data.get('description'),
             book_data.get('cover_url')),
            commit=True
        )

    @staticmethod
    def find_by_id(book_id):
        query = """
            SELECT b.*, p.name as poet_name
            FROM books b
            LEFT JOIN poets p ON b.poet_id = p.id
            WHERE b.id = %s
        """
        return execute_query(query, (book_id,), fetch_one=True)

    @staticmethod
    def find_by_title_and_poet(title, poet_id):
        query = "SELECT * FROM books WHERE title = %s AND poet_id = %s"
        return execute_query(query, (title, poet_id), fetch_one=True)

    @staticmethod
    def get_all():
        query = """
            SELECT b.*, p.name as poet_name
            FROM books b
            LEFT JOIN poets p ON b.poet_id = p.id
            ORDER BY b.title
        """
        return execute_query(query)

    @staticmethod
    def get_with_poems(book_id):
        book_query = """
            SELECT b.*, p.name as poet_name
            FROM books b
            LEFT JOIN poets p ON b.poet_id = p.id
            WHERE b.id = %s
        """
        book = execute_query(book_query, (book_id,), fetch_one=True)

        if book:
            poems_query = """
                SELECT * FROM poems
                WHERE book_id = %s
                ORDER BY page_number, title
            """
            poems = execute_query(poems_query, (book_id,))
            book['poems'] = poems

        return book

    @staticmethod
    def update(book_id, book_data):
        query = """
            UPDATE books
            SET title = %s, poet_id = %s, publication_year = %s, publisher = %s,
                isbn = %s, pages = %s, language = %s, edition = %s,
                description = %s, cover_url = %s
            WHERE id = %s
        """
        execute_query(
            query,
            (book_data.get('title'), book_data.get('poet_id'), book_data.get('publication_year'),
             book_data.get('publisher'), book_data.get('isbn'), book_data.get('pages'),
             book_data.get('language'), book_data.get('edition'), book_data.get('description'),
             book_data.get('cover_url'), book_id),
            commit=True,
            fetch_all=False
        )
        return book_id

    @staticmethod
    def delete(book_id):
        query = "DELETE FROM books WHERE id = %s"
        execute_query(query, (book_id,), commit=True, fetch_all=False)
        return True

