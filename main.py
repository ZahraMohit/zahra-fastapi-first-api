from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "Hello Zahra! 🚀",
        "status": "API is working"
    }

@app.get("/about")
def about():
    return {
        "name": "Zahra",
	"field": "Machine Learning",
	"background": "Physics & Cosmology"
    }

@app.get("/hello/{name}")
def hello(name: str):
    return {
	"message": f"Hello {name}! Welcome to my first API 🚀"
    }
