from http import HTTPStatus

from flask import jsonify, request

from yacut import app
from yacut.constants import (
    MESSAGE_EMPTY_BODY,
    MESSAGE_SHORT_ID_NOT_FOUND,
    MESSAGE_URL_REQUIRED,
)
from yacut.exceptions import URLMapError
from yacut.models import URLMap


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
    try:
        url_map = URLMap.create(url, data.get('custom_id'))
    except URLMapError as error:
        return error_response(error.message, HTTPStatus.BAD_REQUEST)
    return jsonify(url_map.to_dict()), HTTPStatus.CREATED


@app.route('/api/id/<string:short_id>/')
def get_original_link(short_id):
    url_map = URLMap.get_by_short_id(short_id)
    if url_map is None:
        return error_response(
            MESSAGE_SHORT_ID_NOT_FOUND, HTTPStatus.NOT_FOUND,
        )
    return jsonify({'url': url_map.original}), HTTPStatus.OK
