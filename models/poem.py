class Poem:

    def __init__(self, id=None, title=None, book_id=None, content=None, page_number=None,
                 verses_count=None, stanzas_count=None, style=None, theme=None, notes=None,
                 created_at=None, book_title=None, poet_name=None):
        self.id = id
        self.title = title
        self.book_id = book_id
        self.content = content
        self.page_number = page_number
        self.verses_count = verses_count
        self.stanzas_count = stanzas_count
        self.style = style
        self.theme = theme
        self.notes = notes
        self.created_at = created_at
        self.book_title = book_title
        self.poet_name = poet_name

    def to_dict(self):
        result = {
            'id': self.id,
            'title': self.title,
            'book_id': self.book_id,
            'content': self.content,
            'page_number': self.page_number,
            'verses_count': self.verses_count,
            'stanzas_count': self.stanzas_count,
            'style': self.style,
            'theme': self.theme,
            'notes': self.notes,
            'created_at': self.created_at
        }
        if self.book_title:
            result['book_title'] = self.book_title
        if self.poet_name:
            result['poet_name'] = self.poet_name
        return result

    @staticmethod
    def from_dict(data):
        if not data:
            return None
        return Poem(
            id=data.get('id'),
            title=data.get('title'),
            book_id=data.get('book_id'),
            content=data.get('content'),
            page_number=data.get('page_number'),
            verses_count=data.get('verses_count'),
            stanzas_count=data.get('stanzas_count'),
            style=data.get('style'),
            theme=data.get('theme'),
            notes=data.get('notes'),
            created_at=data.get('created_at'),
            book_title=data.get('book_title'),
            poet_name=data.get('poet_name')
        )

