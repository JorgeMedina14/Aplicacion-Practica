from fastapi import FastAPI
from app.routes.clientes import router as clientes_router

app = FastAPI()

app.include_router(clientes_router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
