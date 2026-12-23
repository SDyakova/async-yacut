import string

SHORT_ID_LENGTH = 6
SHORT_ID_MAX_LENGTH = 16
SHORT_ID_CHARS = string.ascii_letters + string.digits
RESERVED_SHORT_IDS = ('files',)

MESSAGE_CUSTOM_ID_EXISTS = (
    'Предложенный вариант короткой ссылки уже существует.'
)
MESSAGE_EMPTY_BODY = 'Отсутствует тело запроса'
MESSAGE_INVALID_SHORT_ID = 'Указано недопустимое имя для короткой ссылки'
MESSAGE_URL_REQUIRED = '"url" является обязательным полем!'
MESSAGE_SHORT_ID_NOT_FOUND = 'Указанный id не найден'
