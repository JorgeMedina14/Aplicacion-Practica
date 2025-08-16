from pydantic import BaseModel, EmailStr

class ClienteRegistro(BaseModel):
    nombre: str
    correo_electronico: EmailStr
    edad: int
