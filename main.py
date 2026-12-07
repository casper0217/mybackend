from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def read_root():
    return {"Helllo": "World"}

@app.get('/echo')
def read_echo(echo:str)->dict:
    return {"echo":echo}

@app.get('/health')
def health()->dict:
    return {"status": "ok"}