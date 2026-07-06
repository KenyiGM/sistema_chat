# 💬 Sistema de Chat

API REST y WebSocket para un sistema de chat en tiempo real con FastAPI y SQLModel.

---

## 🛠 Tecnologías

| Tecnología | Uso |
|---|---|
| **Python 3.14** | Lenguaje principal |
| **FastAPI** | Framework web para API REST y WebSocket |
| **SQLModel** | ORM basado en SQLAlchemy + Pydantic |
| **SQLite** | Base de datos ligera por defecto |
| **JWT (python-jose)** | Autenticación tokenizada |
| **pwdlib** | Hash de contraseñas |
| **pytest** | Suite de pruebas |
| **uvicorn** | Servidor ASGI |

---

## 📂 Estructura del Proyecto

```
sistema_chat/
├── src/
│   ├── core/                # Configuración, seguridad y WebSocket manager
│   ├── database/            # Conexión y modelos de la base de datos
│   ├── dependecies/         # Dependencias FastAPI y servicios
│   ├── repositories/        # Acceso a datos y repositorios
│   ├── routes/              # Endpoints REST y WebSocket
│   ├── schemas/             # Schemas Pydantic para request/response
│   ├── seeds/               # Datos iniciales para arranque
│   ├── services/            # Lógica de negocio
│   └── utils/               # Utilidades y enums compartidos
├── tests/                   # Pruebas de integración y WebSocket
├── main.py                  # Punto de entrada de la aplicación
├── pyproject.toml           # Dependencias y packaging
└── README.md                # Documentación del proyecto
```

---

## 🚀 Instalación y Ejecución

### 1. Clonar el repositorio
```bash
git clone git clone https://github.com/KenyiGM/sistema_chat.git
cd sistema_chat
```

### 2. Crear y activar entorno virtual

```bash
# Con uv (recomendado)
uv venv
.venv\Scripts\activate # Windows
source .venv/bin/activate # Linux/macOS

# Con pip
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configurar variables de entorno
```bash
cp .env.example .env
```
Edita el archivo `.env` con tus valores:
```env
APP_NAME=nombre de la app
DATABASE_URL=url de la base de datos
SECRET_KEY="tu_secreto_muy_seguro"
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 4. Ejecutar la aplicación

```bash
fastapi dev main.py
```

La aplicación crea la base de datos y ejecuta los seeds al iniciar.

---

## 👤 Credenciales de Prueba (Entorno de Desarrollo)

Al iniciar por primera vez, se generan datos de prueba listos para usar:

| Campo | Valor |
|---|---|
| **Usuario** | `admin` |
| **Contraseña** | `admin123` |

| Campo | Valor |
|---|---|
| **Usuario** | `demo` |
| **Contraseña** | `demo123` |

| Campo | Valor |
|---|---|
| **Usuario** | `prueba` |
| **Contraseña** | `prueba123` |

> ⚠️ Estas credenciales son solo para desarrollo local. Cámbialas antes de un despliegue en producción.


## 🔐 Autenticación

La API usa **JWT Bearer Token**.

### Login

- `POST /auth/login`
- Body:

```json
{
  "nombre": "usuario",
  "password": "contraseña"
}
```

### Uso del token

Agrega este header en cada petición REST protegida:

```
Authorization: Bearer <access_token>
```

---

## 📌 Endpoints Principales

### Usuarios (`/usuario`)

- `POST /usuario/` — crear usuario
- `GET /usuario/` — listar usuarios
- `GET /usuario/{id}` — obtener usuario por id
- `GET /usuario/{nombre}` — obtener usuario por nombre
- `GET /usuario/online` — usuarios online
- `GET /usuario/offline` — usuarios offline
- `PUT /usuario/{id}` — actualizar usuario
- `DELETE /usuario/{id}` — eliminar usuario

### Chats (`/chat`)

- `POST /chat/` — crear chat
- `GET /chat/` — listar chats
- `GET /chat/{id}` — obtener chat por id
- `GET /chat/{nombre}` — obtener chat por nombre
- `GET /chat/usuario/me` — chats del usuario actual
- `GET /chat/usuario/{usuario_id}` — chats de un usuario
- `GET /chat/tipo/{tipo_id}` — chats por tipo
- `GET /chat/estado/{estado_id}` — chats por estado
- `PUT /chat/{id}` — actualizar chat

### Mensajes (`/mensaje`)

- `GET /mensaje/` — listar todos los mensajes
- `GET /mensaje/{id}` — obtener mensaje por id
- `GET /mensaje/chat/{chat_id}` — mensajes de un chat
- `GET /mensaje/emisor/{emisor_id}` — mensajes de un emisor
- `GET /mensaje/estado/{estado_id}` — mensajes por estado
- `PUT /mensaje/{id}` — editar mensaje
- `DELETE /mensaje/{id}` — eliminar mensaje

### Participantes (`/participante_chat`)

- `POST /participante_chat/` — agregar participante a chat
- `GET /participante_chat/` — listar participantes
- `GET /participante_chat/{id}` — obtener participante
- `GET /participante_chat/usuario/{usuario_id}` — participantes por usuario
- `GET /participante_chat/chat/{chat_id}` — participantes por chat
- `PUT /participante_chat/{id}` — actualizar participante
- `DELETE /participante_chat/{id}` — eliminar participante

### Tipo de chat (`/tipo_chat`)

- `POST /tipo_chat/` — crear tipo de chat
- `GET /tipo_chat/` — listar tipos de chat
- `GET /tipo_chat/{id}` — obtener tipo de chat
- `PUT /tipo_chat/{id}` — actualizar tipo de chat
- `DELETE /tipo_chat/{id}` — eliminar tipo de chat

### Estado de mensaje (`/estado_mensaje`)

- `POST /estado_mensaje/` — crear estado
- `GET /estado_mensaje/` — listar estados
- `GET /estado_mensaje/{id}` — obtener estado
- `GET /estado_mensaje/{nombre}` — obtener estado por nombre
- `PUT /estado_mensaje/{id}` — actualizar estado
- `DELETE /estado_mensaje/{id}` — eliminar estado

---

## 🌐 WebSocket

### URL de conexión

- `ws://localhost:8000/ws/{chat_id}?token=<JWT>`

En producción usa `wss://`.

### Evento de envío de mensaje

Envía JSON válido desde el cliente:

```json
{
  "type": "send_message",
  "contenido": "hola mundo"
}
```

### Ejemplo básico de cliente JS

```javascript
const token = '<ACCESS_TOKEN>';
const chatId = 1;
const socket = new WebSocket(`ws://localhost:8000/ws/${chatId}?token=${encodeURIComponent(token)}`);

socket.onopen = () => {
  socket.send(JSON.stringify({ type: 'send_message', contenido: 'hola mundo' }));
};

socket.onmessage = (event) => {
  const data = JSON.parse(event.data);
  console.log('Recibido:', data);
};

socket.onclose = (event) => {
  console.log('Cerrado WS', event.code);
};

socket.onerror = (error) => {
  console.error('Error WS', error);
};
```

### Respuesta del servidor

```json
{
  "id": 1,
  "contenido": "hola mundo",
  "chat_id": 1,
  "emisor_id": 1,
  "estado_id": 1,
  "creado_en": "2026-07-05T12:34:56.123456+00:00"
}
```

---

## 🧪 Pruebas

```bash
.venv\Scripts\activate
pytest
```

Prueba específica de WebSocket:

```bash
pytest tests/test_websocket.py -q
```

---

## 📝 Notas

- El backend valida que el usuario sea participante del chat antes de aceptar la conexión WS.
- El token se pasa en la query string `?token=<JWT>` para la conexión WebSocket.
- Para escalar con múltiples instancias, sería necesario un broker compartido para el manager de conexiones.

---

## 📄 Licencia

Proyecto para uso personal y educativo. Libre para usar como referencia.
