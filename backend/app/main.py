"""
This is the entry point of the FatstAPI app
FastAPI() instance, includes routers and defines basic endpoints.
"""

from fastapi import FastAPI
from app.routers import health_check

app = FastAPI()

# Middleware can be added here

@app.get("/")
def read_root():
    return {"message": "Welcome to the FastAPI application"}

app.include_router(health_check.router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)