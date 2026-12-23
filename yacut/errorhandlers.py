from flask import jsonify, render_template, request

from yacut import app, db


def is_api_request():
    return request.path.startswith('/api/')


@app.errorhandler(404)
def page_not_found(error):
    if is_api_request():
        return jsonify({'message': 'Ресурс не найден'}), 404
    return render_template('404.html'), 404


@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    if is_api_request():
        return jsonify({'message': 'Внутренняя ошибка сервера'}), 500
    return render_template('500.html'), 500
