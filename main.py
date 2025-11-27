from fastapi import FastAPI
from routers import users, images

app = FastAPI()

# Include routers from other files
app.include_router(users.router)
app.include_router(images.router)

@app.get("/")
def home():
    return {"message": "FastAPI Project Structure Complete!"}
