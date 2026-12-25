from flask import flash, redirect, render_template

from yacut import app
from yacut.exceptions import URLMapError
from yacut.forms import FilesForm, URLMapForm
from yacut.models import URLMap
from yacut.yandex_disk import upload_files_to_disk


@app.route('/', methods=['GET', 'POST'])
def index_view():
    form = URLMapForm()
    if form.validate_on_submit():
        try:
            url_map = URLMap.create(
                original=form.original_link.data,
                custom_id=form.custom_id.data,
            )
        except URLMapError as error:
            flash(error.message)
            return render_template('index.html', form=form)
        return render_template(
            'index.html', form=form, short_link=url_map.get_short_link(),
        )
    return render_template('index.html', form=form)


@app.route('/files', methods=['GET', 'POST'])
async def files_view():
    form = FilesForm()
    if form.validate_on_submit():
        download_links = await upload_files_to_disk(form.files.data)
        created_files = []
        try:
            for file, download_link in zip(form.files.data, download_links):
                url_map = URLMap.create(download_link)
                created_files.append((
                    file.filename,
                    url_map.get_short_link(),
                ))
        except URLMapError as error:
            flash(error.message)
            return render_template('files.html', form=form)
        return render_template(
            'files.html', form=form, files=created_files,
        )
    return render_template('files.html', form=form)


@app.route('/<short_id>')
def redirect_view(short_id):
    url_map = URLMap.get_or_404(short_id)
    return redirect(url_map.original)
