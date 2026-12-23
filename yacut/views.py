from flask import abort, flash, redirect, render_template, url_for

from yacut import app
from yacut.constants import MESSAGE_CUSTOM_ID_EXISTS
from yacut.forms import URLMapForm
from yacut.models import URLMap
from yacut.services import (
    create_url_map, get_unique_short_id, short_id_is_taken,
)


@app.route('/', methods=['GET', 'POST'])
def index_view():
    form = URLMapForm()
    if form.validate_on_submit():
        custom_id = form.custom_id.data
        if custom_id:
            if short_id_is_taken(custom_id):
                flash(MESSAGE_CUSTOM_ID_EXISTS)
                return render_template('index.html', form=form)
            short_id = custom_id
        else:
            short_id = get_unique_short_id()
        url_map = create_url_map(form.original_link.data, short_id)
        short_link = url_for(
            'redirect_view', short_id=url_map.short, _external=True,
        )
        return render_template(
            'index.html', form=form, short_link=short_link,
        )
    return render_template('index.html', form=form)


@app.route('/<short_id>')
def redirect_view(short_id):
    url_map = URLMap.query.filter_by(short=short_id).first()
    if url_map is None:
        abort(404)
    return redirect(url_map.original)
