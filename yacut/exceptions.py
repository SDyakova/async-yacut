from yacut.constants import (
    MESSAGE_CUSTOM_ID_EXISTS,
    MESSAGE_INVALID_SHORT_ID,
    MESSAGE_SHORT_ID_GENERATION_FAILED,
)


class URLMapError(Exception):
    """Базовое исключение при работе с короткими ссылками."""

    message = 'Ошибка при работе с короткой ссылкой'


class InvalidShortIdError(URLMapError):
    """Указан недопустимый короткий идентификатор."""

    message = MESSAGE_INVALID_SHORT_ID


class ShortIdExistsError(URLMapError):
    """Предложенный короткий идентификатор уже занят."""

    message = MESSAGE_CUSTOM_ID_EXISTS


class ShortIdGenerationError(URLMapError):
    """Не удалось сгенерировать свободный короткий идентификатор."""

    message = MESSAGE_SHORT_ID_GENERATION_FAILED
