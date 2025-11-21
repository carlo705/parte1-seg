# Tasas de Cambio — Aplicación mínima (MVC)

Esta aplicación muestra las tasas de cambio (base PEN) y está organizada siguiendo el patrón MVC.

Arquitectura mínima:

- `app/controllers/exchange_controller.py` — blueprint y rutas
- `app/services/exchange_service.py` — llamada a la API externa
- `app/templates/exchange/index.html` — vista
- `app/templates/base.html` — plantilla base
- `run.py` — punto de entrada

Ruta principal:

- `/exchange` — muestra las claves `PEN`, `EUR`, `USD` obtenidas desde la API.

API usada:

`https://v6.exchangerate-api.com/v6/bf5da18b40fd912394ccb5cc/latest/PEN`

Instalación y ejecución (macOS / zsh):

```bash
python3 -m venv env
source env/bin/activate
pip install -r requirements.txt
python run.py
# abrir: http://127.0.0.1:5000/exchange
```

Si quieres que la app soporte productos o una base de datos en el futuro, puedo volver a añadir esa funcionalidad.