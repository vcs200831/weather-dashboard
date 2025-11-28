from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from starlette.templating import Jinja2Templates
import os, requests

app = FastAPI()
app.mount('/static', StaticFiles(directory='static'), name='static')
templates = Jinja2Templates(directory='templates')

OWM_KEY = "f535f3ca657ac174ac5ad6207930e9dc"


@app.get('/', response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse('index.html', {'request': request})

@app.get('/api/weather')
def weather(q: str):
    if not OWM_KEY:
        return {'error':'No API key set. Set OWM_KEY env variable.'}
    geo = requests.get(f'https://api.openweathermap.org/geo/1.0/direct?q={q}&limit=1&appid={OWM_KEY}').json()
    if not geo: return {'error':'City not found'}
    lat, lon = geo[0]['lat'], geo[0]['lon']
    r = requests.get(f'https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&units=metric&appid={OWM_KEY}').json()
    return r

if __name__=='__main__':
    import uvicorn; uvicorn.run('main:app', host='0.0.0.0', port=8001, reload=True)
