import hashlib
@app.post('/checksum')
def checksum(text: Text):
    """
    Accepts a JSON body with a single field 'text' and returns its checksum (SHA256).
    Example POST request body:
    {
        "text": "your string here"
    }
    """
    checksum_value = hashlib.sha256(text.text.encode('utf-8')).hexdigest()
    return {"checksum": checksum_value}

import os
import hashlib
from typing import Union
from os.path import dirname, abspath, join
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel


class Text(BaseModel):
    text: str


class Body(BaseModel):
    length: Union[int, None] = 20


current_dir = dirname(abspath(__file__))
static_path = join(current_dir, "static")

app = FastAPI()
app.mount("/ui", StaticFiles(directory=static_path), name="ui")


@app.get('/')
def root():
    html_path = join(static_path, "index.html")
    return FileResponse(html_path)


@app.post('/generate')
def generate(body: Body):
    """
    Generate a pseudo-random token ID of twenty characters by default.
    Example POST request body:

    {
        "length": 20
    }
    """
    string = base64.b64encode(os.urandom(64))[:body.length].decode('utf-8')
    return {'token': string}