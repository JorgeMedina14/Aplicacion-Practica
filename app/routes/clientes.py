from fastapi import APIRouter
from app.models.cliente import ClienteRegistro

router = APIRouter()

@router.post("/clientes/registrar")
def registrar_cliente(cliente: ClienteRegistro):
    return cliente
