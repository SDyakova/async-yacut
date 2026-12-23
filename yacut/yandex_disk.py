import asyncio
import urllib.parse

import aiohttp

from yacut import app

API_HOST = 'https://cloud-api.yandex.net/'
API_VERSION = 'v1'
REQUEST_UPLOAD_URL = f'{API_HOST}{API_VERSION}/disk/resources/upload'
DOWNLOAD_LINK_URL = f'{API_HOST}{API_VERSION}/disk/resources/download'
APP_FOLDER = 'app:/'


def auth_headers():
    return {'Authorization': f"OAuth {app.config['DISK_TOKEN']}"}


async def upload_file_to_disk(session, file):
    async with session.get(
        REQUEST_UPLOAD_URL,
        headers=auth_headers(),
        params={
            'path': f'{APP_FOLDER}{file.filename}',
            'overwrite': 'true',
        },
    ) as response:
        upload_data = await response.json()
    async with session.put(
        upload_data['href'],
        data=file.read(),
    ) as response:
        location = response.headers['Location']
    disk_path = urllib.parse.unquote(location).replace('/disk', '', 1)
    async with session.get(
        DOWNLOAD_LINK_URL,
        headers=auth_headers(),
        params={'path': disk_path},
    ) as response:
        download_data = await response.json()
    return download_data['href']


async def upload_files_to_disk(files):
    async with aiohttp.ClientSession() as session:
        tasks = [
            upload_file_to_disk(session, file) for file in files
        ]
        return await asyncio.gather(*tasks)
