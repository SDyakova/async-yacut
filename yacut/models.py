import random
import re
from datetime import datetime

from flask import url_for

from yacut import db
from yacut.constants import (
    CUSTOM_ID_PATTERN,
    RESERVED_SHORT_IDS,
    SHORT_ID_CHARS,
    SHORT_ID_GENERATION_ATTEMPTS,
    SHORT_ID_LENGTH,
    SHORT_ID_MAX_LENGTH,
)
from yacut.exceptions import (
    InvalidShortIdError,
    ShortIdExistsError,
    ShortIdGenerationError,
)


class URLMap(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    original = db.Column(db.Text, nullable=False)
    short = db.Column(
        db.String(SHORT_ID_MAX_LENGTH), unique=True, nullable=False,
    )
    timestamp = db.Column(db.DateTime, index=True, default=datetime.utcnow)

    @staticmethod
    def generate_short_id():
        return ''.join(random.choices(SHORT_ID_CHARS, k=SHORT_ID_LENGTH))

    @classmethod
    def is_short_id_taken(cls, short_id):
        if short_id in RESERVED_SHORT_IDS:
            return True
        return cls.query.filter_by(short=short_id).first() is not None

    @classmethod
    def get_unique_short_id(cls):
        for _ in range(SHORT_ID_GENERATION_ATTEMPTS):
            short_id = cls.generate_short_id()
            if not cls.is_short_id_taken(short_id):
                return short_id
        raise ShortIdGenerationError

    @staticmethod
    def is_valid_custom_id(custom_id):
        return (
            isinstance(custom_id, str)
            and 0 < len(custom_id) <= SHORT_ID_MAX_LENGTH
            and re.fullmatch(CUSTOM_ID_PATTERN, custom_id) is not None
        )

    @classmethod
    def create(cls, original, custom_id=None):
        if custom_id:
            if not cls.is_valid_custom_id(custom_id):
                raise InvalidShortIdError
            if cls.is_short_id_taken(custom_id):
                raise ShortIdExistsError
            short_id = custom_id
        else:
            short_id = cls.get_unique_short_id()
        url_map = cls(original=original, short=short_id)
        db.session.add(url_map)
        db.session.commit()
        return url_map

    @classmethod
    def get_by_short_id(cls, short_id):
        return cls.query.filter_by(short=short_id).first()

    @classmethod
    def get_or_404(cls, short_id):
        return cls.query.filter_by(short=short_id).first_or_404()

    def get_short_link(self):
        return url_for('redirect_view', short_id=self.short, _external=True)

    def to_dict(self):
        return {
            'url': self.original,
            'short_link': self.get_short_link(),
        }
