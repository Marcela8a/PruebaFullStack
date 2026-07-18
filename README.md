# Gestión de Productos - Full Stack Application

Aplicación web para la gestión de productos desarrollada como objetivo de practica

El sistema permite administrar productos mediante operaciones CRUD, control de estados, búsqueda, paginación e historial de cambios.

## Tecnologías utilizadas

### Backend

* Python
* FastAPI
* SQLAlchemy
* PostgreSQL
* Uvicorn
* Pydantic

### Frontend

* Vue 3
* Vite
* Pinia
* Axios

## Funcionalidades

### Gestión de productos

* Crear productos.
* Consultar listado de productos.
* Editar productos.
* Eliminar productos.
* Cambiar estado del producto (Activo/Inactivo).

### Búsqueda y navegación

* Búsqueda de productos.
* Paginación de resultados.
* Actualización automática de información después de las operaciones.

### Historial de cambios

El sistema registra las acciones realizadas sobre los productos:

* Creación.
* Actualización.
* Eliminación.
* Cambio de estado.

Cada registro almacena:

* Fecha de modificación.
* Tipo de acción.
* Descripción del cambio.

## Arquitectura del proyecto

### Backend

```
backend/
│
├── app/
│   ├── models/
│   │   ├── product.py
│   │   └── history.py
│   │
│   ├── schemas/
│   │   └── product_schema.py
│   │
│   ├── routers/
│   │   └── product_router.py
│   │
│   ├── services/
│   │   └── product_service.py
│   │
│   ├── database/
│   │   └── database.py
│   │
│   └── main.py
│
└── requirements.txt
```

### Frontend

```
frontend/
│
├── src/
│   ├── components/
│   │   ├── ProductForm.vue
│   │   └── ProductTable.vue
│   │
│   ├── views/
│   │   └── Products.vue
│   │
│   ├── stores/
│   │   └── productStore.js
│   │
│   ├── services/
│   │   └── api.js
│   │
│   └── router/
│       └── index.js
│
└── package.json
```

# Instalación y ejecución

## Backend

Ingresar a la carpeta backend:

```bash
cd backend
```

Crear entorno virtual:

```bash
python -m venv venv
```

Activar entorno virtual:

Windows:

```bash
venv\Scripts\activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

Configurar variables de entorno para la conexión a PostgreSQL.

Ejecutar servidor:

```bash
uvicorn app.main:app --reload
```

El backend estará disponible en:

```
http://127.0.0.1:8000
```

Documentación Swagger:

```
http://127.0.0.1:8000/docs
```

---

## Frontend

Ingresar a la carpeta frontend:

```bash
cd frontend
```

Instalar dependencias:

```bash
npm install
```

Ejecutar aplicación:

```bash
npm run dev
```

La aplicación estará disponible en:

```
http://localhost:5173
```

---

# Base de datos

Motor utilizado:

```
PostgreSQL
```

Tablas principales:

## products

Almacena la información principal de los productos.

Campos principales:

* id
* nombre
* descripción
* precio
* stock
* estado
* fecha_creacion

## product_history

Almacena la auditoría de cambios.

Campos principales:

* id
* product_id
* action
* description
* created_at

# API Endpoints

## Productos

### Obtener productos

```
GET /products/
```

### Crear producto

```
POST /products/
```

### Actualizar producto

```
PUT /products/{id}
```

### Eliminar producto

```
DELETE /products/{id}
```

### Cambiar estado

```
PATCH /products/{id}/status
```

### Consultar historial

```
GET /products/{id}/history
```

# Consideraciones técnicas

* Separación por capas utilizando modelos, servicios, esquemas y routers.
* Manejo de persistencia mediante SQLAlchemy ORM.
* Comunicación frontend/backend mediante API REST.
* Manejo de estado global con Pinia.
* Diseño responsive para mejorar experiencia de usuario.

# Autor

Marcela Ochoa
Desarrollo Full Stack
