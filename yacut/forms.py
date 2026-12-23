from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import (
    DataRequired, Length, Optional, Regexp, URL,
)

from yacut.constants import SHORT_ID_MAX_LENGTH


class URLMapForm(FlaskForm):
    original_link = StringField(
        'Длинная ссылка',
        validators=[
            DataRequired(message='Обязательное поле'),
            URL(message='Введите корректную ссылку'),
        ],
    )
    custom_id = StringField(
        'Ваш вариант короткой ссылки',
        validators=[
            Optional(),
            Length(
                max=SHORT_ID_MAX_LENGTH,
                message=(
                    'Длина короткой ссылки не должна превышать '
                    f'{SHORT_ID_MAX_LENGTH} символов'
                ),
            ),
            Regexp(
                r'^[a-zA-Z0-9]+$',
                message='Допустимы только латинские буквы и цифры',
            ),
        ],
    )
    submit = SubmitField('Создать')
