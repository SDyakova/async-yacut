import string

SHORT_ID_LENGTH = 6
SHORT_ID_MAX_LENGTH = 16
SHORT_ID_CHARS = string.ascii_letters + string.digits
RESERVED_SHORT_IDS = ('files',)

MESSAGE_CUSTOM_ID_EXISTS = (
    'Предложенный вариант короткой ссылки уже существует.'
)
