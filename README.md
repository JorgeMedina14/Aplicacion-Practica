Este proyecto es una API básica para registrar clientes utilizando FastAPI y Pydantic. Permite validar los datos enviados por los usuarios antes de procesarlos.


## Estructura del proyecto
- app/models/cliente.py: Define el modelo `ClienteRegistro` usando Pydantic, con los campos `nombre`, `correo_electronico` y `edad`.
- app/routes/clientes.py: Contiene el endpoint POST `/clientes/registrar` para recibir y validar los datos del cliente.
- app/main.py: Archivo principal que inicia la aplicación FastAPI e incluye las rutas.

## Validaciones
El modelo Pydantic realiza las siguientes validaciones automáticas:
- `nombre`: campo obligatorio (texto).
- `correo_electronico`: campo obligatorio, debe tener formato de correo válido.
- `edad`: campo obligatorio, debe ser un número entero.

## Tipos de errores esperados
- Campos faltantes: Si falta algún campo, se devuelve un error 422.
- Formato de correo inválido: Si el correo no es válido, se devuelve error de validación.
- **Tipo de dato incorrecto: Si se envía un tipo de dato incorrecto, se devuelve error de tipo.

## Ejecución

1. Instala las dependencias:
   ```bash
   pip install fastapi uvicorn pydantic email-validator
   ```
2. Inicia el servidor:
   ```powershell
   & ".venv/Scripts/python.exe" -m uvicorn app.main:app --reload
   ```
3. Accede a la documentación interactiva en [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## Uso

Envía una petición POST a `/clientes/registrar` con un JSON como:
```json
{
  "nombre": "Juan Perez",
  "correo_electronico": "juan@mail.com",
  "edad": 25
}
```

La API validará los datos y responderá con el cliente registrado o un error de validación.
