from database import execute_query

class UserDAO:
    @staticmethod
    def create(user_data):
        query = """
            INSERT INTO users (username, email, password)
            VALUES (%s, %s, %s)
        """
        return execute_query(
            query,
            (user_data['username'], user_data['email'], user_data['password']),
            commit=True
        )

    @staticmethod
    def find_by_email(email):
        query = "SELECT * FROM users WHERE email = %s"
        return execute_query(query, (email,), fetch_one=True)

    @staticmethod
    def find_by_username(username):
        query = "SELECT * FROM users WHERE username = %s"
        return execute_query(query, (username,), fetch_one=True)

    @staticmethod
    def find_by_email(email):
        query = "SELECT * FROM users WHERE email = %s"
        return execute_query(query, (email,), fetch_one=True)

    @staticmethod
    def find_by_id(user_id):
        query = "SELECT id, username, email, created_at FROM users WHERE id = %s"
        return execute_query(query, (user_id,), fetch_one=True)

    @staticmethod
    def get_all():
        query = "SELECT id, username, email, created_at FROM users ORDER BY created_at DESC"
        return execute_query(query)

    @staticmethod
    def update(user_id, user_data):
        query = """
            UPDATE users
            SET username = %s, email = %s
            WHERE id = %s
        """
        execute_query(
            query,
            (user_data['username'], user_data['email'], user_id),
            commit=True,
            fetch_all=False
        )
        return user_id

    @staticmethod
    def delete(user_id):
        query = "DELETE FROM users WHERE id = %s"
        execute_query(query, (user_id,), commit=True, fetch_all=False)
        return True

