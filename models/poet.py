class Poet:

    def __init__(self, id=None, name=None, pseudonym=None, birth_year=None,
                 death_year=None, nationality=None, literary_movement=None,
                 biography=None, photo_url=None, created_at=None):
        self.id = id
        self.name = name
        self.pseudonym = pseudonym
        self.birth_year = birth_year
        self.death_year = death_year
        self.nationality = nationality
        self.literary_movement = literary_movement
        self.biography = biography
        self.photo_url = photo_url
        self.created_at = created_at

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'pseudonym': self.pseudonym,
            'birth_year': self.birth_year,
            'death_year': self.death_year,
            'nationality': self.nationality,
            'literary_movement': self.literary_movement,
            'biography': self.biography,
            'photo_url': self.photo_url,
            'created_at': self.created_at
        }

    @staticmethod
    def from_dict(data):
        if not data:
            return None
        return Poet(
            id=data.get('id'),
            name=data.get('name'),
            pseudonym=data.get('pseudonym'),
            birth_year=data.get('birth_year'),
            death_year=data.get('death_year'),
            nationality=data.get('nationality'),
            literary_movement=data.get('literary_movement'),
            biography=data.get('biography'),
            photo_url=data.get('photo_url'),
            created_at=data.get('created_at')
        )

