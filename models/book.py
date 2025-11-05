class Book:

    def __init__(self, id=None, title=None, poet_id=None, publication_year=None,
                 publisher=None, isbn=None, pages=None, language=None, edition=None,
                 description=None, cover_url=None, created_at=None, poet_name=None):
        self.id = id
        self.title = title
        self.poet_id = poet_id
        self.publication_year = publication_year
        self.publisher = publisher
        self.isbn = isbn
        self.pages = pages
        self.language = language
        self.edition = edition
        self.description = description
        self.cover_url = cover_url
        self.created_at = created_at
        self.poet_name = poet_name

    def to_dict(self):
        result = {
            'id': self.id,
            'title': self.title,
            'poet_id': self.poet_id,
            'publication_year': self.publication_year,
            'publisher': self.publisher,
            'isbn': self.isbn,
            'pages': self.pages,
            'language': self.language,
            'edition': self.edition,
            'description': self.description,
            'cover_url': self.cover_url,
            'created_at': self.created_at
        }
        if self.poet_name:
            result['poet_name'] = self.poet_name
        return result

    @staticmethod
    def from_dict(data):
        if not data:
            return None
        return Book(
            id=data.get('id'),
            title=data.get('title'),
            poet_id=data.get('poet_id'),
            publication_year=data.get('publication_year'),
            publisher=data.get('publisher'),
            isbn=data.get('isbn'),
            pages=data.get('pages'),
            language=data.get('language'),
            edition=data.get('edition'),
            description=data.get('description'),
            cover_url=data.get('cover_url'),
            created_at=data.get('created_at'),
            poet_name=data.get('poet_name')
        )

