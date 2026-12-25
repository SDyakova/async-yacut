from http import HTTPStatus

from flask import jsonify, request, url_for

from yacut import app
from yacut.constants import (
    MESSAGE_CUSTOM_ID_EXISTS,
    MESSAGE_EMPTY_BODY,
    MESSAGE_INVALID_SHORT_ID,
    MESSAGE_SHORT_ID_NOT_FOUND,
    MESSAGE_URL_REQUIRED,
)
from yacut.models import URLMap
from yacut.services import (
    create_url_map,
    get_unique_short_id,
    is_valid_custom_id,
    short_id_is_taken,
)


def error_response(message, status_code):
    return jsonify({'message': message}), status_code


@app.route('/api/id/', methods=['POST'])
def create_short_link():
    data = request.get_json(silent=True)
    if not data:
        return error_response(MESSAGE_EMPTY_BODY, HTTPStatus.BAD_REQUEST)
    url = data.get('url') if isinstance(data, dict) else None
    if not url:
        return error_response(MESSAGE_URL_REQUIRED, HTTPStatus.BAD_REQUEST)
    custom_id = data.get('custom_id')
    if custom_id:
        if not is_valid_custom_id(custom_id):
            return error_response(
                MESSAGE_INVALID_SHORT_ID, HTTPStatus.BAD_REQUEST,
            )
        if short_id_is_taken(custom_id):
            return error_response(
                MESSAGE_CUSTOM_ID_EXISTS, HTTPStatus.BAD_REQUEST,
            )
        short_id = custom_id
    else:
        short_id = get_unique_short_id()
    url_map = create_url_map(url, short_id)
    return jsonify({
        'url': url_map.original,
        'short_link': url_for(
            'redirect_view', short_id=url_map.short, _external=True,
        ),
    }), HTTPStatus.CREATED


@app.route('/api/id/<string:short_id>/')
def get_original_link(short_id):
    url_map = URLMap.query.filter_by(short=short_id).first()
    if url_map is None:
        return error_response(
            MESSAGE_SHORT_ID_NOT_FOUND, HTTPStatus.NOT_FOUND,
        )
    return jsonify({'url': url_map.original}), HTTPStatus.OK
