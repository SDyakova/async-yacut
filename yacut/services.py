import random

from yacut import db
from yacut.constants import (
    RESERVED_SHORT_IDS,
    SHORT_ID_CHARS,
    SHORT_ID_LENGTH,
)
from yacut.models import URLMap


def generate_short_id():
    return ''.join(random.choices(SHORT_ID_CHARS, k=SHORT_ID_LENGTH))


def short_id_is_taken(short_id):
    if short_id in RESERVED_SHORT_IDS:
        return True
    return URLMap.query.filter_by(short=short_id).first() is not None


def get_unique_short_id():
    while True:
        short_id = generate_short_id()
        if not short_id_is_taken(short_id):
            return short_id


def create_url_map(original, short):
    url_map = URLMap(original=original, short=short)
    db.session.add(url_map)
    db.session.commit()
    return url_map
