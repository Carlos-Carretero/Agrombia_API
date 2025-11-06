# 🌾 Agrombia API – Asistente Agrícola Inteligente

**Autor:** Carlos Andrés Carretero Hernández  
**Tecnología:** FastAPI + SQLite + SQLAlchemy  
**Versión:** 1.0  
**Año:** 2025  

---

## 🧩 Descripción del Proyecto

**Agrombia API** es una aplicación desarrollada con **FastAPI** que busca ofrecer una herramienta digital para apoyar a los agricultores colombianos.  
Permite **registrar usuarios y cultivos**, **consultar información agrícola**, y **mantener una base de datos persistente** con **SQLite**.

Este proyecto forma parte de la actividad **05 – Contenido (Pasos 1 al 6)** del curso de **Fundamentos de Desarrollo con FastAPI – SENA**.

---

## 🎯 Objetivo

Desarrollar una API RESTful que:
- Permita gestionar usuarios y cultivos.
- Guarde la información en una base de datos SQLite.
- Exponga endpoints documentados automáticamente con Swagger UI.
- Sirva como base para futuras aplicaciones agrícolas inteligentes.

---

## 🧠 Propuesta de Valor

El proyecto **Agrombia API** busca resolver la falta de herramientas tecnológicas accesibles para el campo colombiano.  
Ofrece una solución simple, gratuita y fácilmente integrable, ayudando a agricultores a **planificar, registrar y proteger sus cultivos.**

---

## 👥 Roles y Historias de Usuario

### Roles
- 👨‍🌾 **Agricultor:** Registra cultivos, consulta clima, recibe alertas.  
- 🧑‍💻 **Administrador:** Supervisa y valida reportes.  
- 🌍 **Usuario anónimo:** Consulta noticias agrícolas y clima.

### Historias de Usuario
- *Como agricultor*, quiero registrar mis cultivos para llevar un control de mis siembras.  
- *Como agricultor*, quiero recibir alertas meteorológicas para prevenir daños.  
- *Como administrador*, quiero aprobar reportes para mantener datos confiables.

---

## 🗃️ Modelo de Datos

### Entidades Principales
**Usuario**
```python
id: int
nombre: str
email: str
rol: str
ubicacion: str
tipo_cultivo_principal: str
medio_contacto: str
```

**Cultivo**
```python
id: int
nombre: str
tipo: str
fecha_registro: date
id_usuario: int
```

📊 Relación:  
Un **Usuario** puede tener varios **Cultivos** (1:N).

---

## 🔗 Endpoints Principales

| Método | Ruta | Descripción |
|--------|------|-------------|
| `POST` | `/usuarios/` | Crear un nuevo usuario |
| `GET`  | `/usuarios/` | Listar todos los usuarios |
| `POST` | `/cultivos/` | Registrar un nuevo cultivo |
| `GET`  | `/cultivos/` | Consultar cultivos registrados |

---

## ⚙️ Tecnologías Utilizadas

| Tecnología | Descripción |
|-------------|-------------|
| **FastAPI** | Framework para desarrollo de APIs rápidas y modernas |
| **SQLite** | Base de datos liviana y portable |
| **SQLAlchemy** | ORM para gestionar las tablas y relaciones |
| **Uvicorn** | Servidor ASGI para ejecutar FastAPI |
| **Pydantic v2** | Validación de datos y modelos de respuesta |

---

## 🧰 Instalación y Configuración

### 1️⃣ Clonar el repositorio
```bash
git clone https://github.com/tuusuario/agrombia_api.git
cd agrombia_api
```

### 2️⃣ Crear entorno virtual
```bash
python -m venv venv
```

### 3️⃣ Activar entorno virtual
- En Windows:
  ```bash
  venv\Scripts\activate
  ```
- En Linux/macOS:
  ```bash
  source venv/bin/activate
  ```

### 4️⃣ Instalar dependencias
```bash
pip install fastapi uvicorn sqlalchemy
```

### 5️⃣ Ejecutar la aplicación
```bash
uvicorn main:app --reload
```

---

## 🌐 Uso de la API

Una vez ejecutada la aplicación, abre en el navegador:

👉 **Documentación automática:**  
`http://127.0.0.1:8000/docs`

👉 **Ruta base:**  
`http://127.0.0.1:8000/`

Puedes crear usuarios, registrar cultivos y listar la información almacenada.

---

## 🧾 Ejemplo de Creación de Usuario (JSON)
```json
{
  "nombre": "Carlos",
  "email": "carlos@agrombia.com",
  "rol": "Agricultor",
  "ubicacion": "Antioquia",
  "tipo_cultivo_principal": "Café",
  "medio_contacto": "WhatsApp"
}
```

---

## 🧠 Resultados y Conclusiones

- API completamente funcional con persistencia real en SQLite.  
- Endpoints RESTful organizados y documentados con Swagger.  
- Cumplimiento de los pasos 1 al 6 de la guía FastAPI SENA.  
- Base sólida para ampliar el sistema con alertas, clima y autenticación.

---

## 🚀 Próximos Pasos

- Autenticación con JWT.  
- Integración con APIs de clima (OpenWeatherMap).  
- Gestión de tareas agrícolas.  
- Dashboard web o móvil para usuarios.

---

## 📜 Licencia

Este proyecto es de uso educativo y libre, desarrollado como parte del proceso formativo del **SENA – 2025**.
