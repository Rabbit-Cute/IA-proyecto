# Quick start
Web Online de nuestro aplicacion:
https://metrorrey-upm.vercel.app/

## Repositorio para desplegar web online
https://github.com/krunsky/Metrorey-web-vercel

# Sistema de Rutas del Metro (Web App)

Aplicación web para calcular rutas de metro. 
El backend está desarrollado en Python con FastAPI,
y el frontend se sirve directamente desde el mismo servidor para facilitar su despliegue.

## 🚀 Instalación y Ejecución Local

El backend utiliza [`uv`](https://github.com/astral-sh/uv) para una gestión rápida del entorno.

### 1. Instalar `uv`
- **Windows (PowerShell)**:
  ```powershell
  powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
  ```
- **macOS/Linux**:
  ```bash
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```

### 2. Arrancar el servidor local
En la carpeta raíz, ejecuta:
```bash
# Sincronizar dependencias
uv sync

# Arrancar el servidor
uv run uvicorn main:app --reload
```

Abre tu navegador index.html.
