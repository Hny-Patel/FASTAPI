from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def test():
    return {"message": "Hello World"}

@app.get("/paint")
def paint():
    return {"message": "Paint this wall"}

# test()