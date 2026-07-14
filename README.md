# Mouse Active

Mantiene Windows despierto y mueve el mouse cada 10 minutos hasta las 12:30 a. m. del dia siguiente.

## Configurar

Edita `.env` para cambiar el intervalo o la hora final:

```env
MOVE_INTERVAL_SECONDS=10
MOVE_DISTANCE_PIXELS=120
TARGET_HOUR=0
TARGET_MINUTE=30
```

Para produccion, usa `MOVE_INTERVAL_SECONDS=600`.

## Ejecutar en esta maquina

Haz doble clic en:

```bat
run_mouse_active.bat
```

## Usar en otra maquina sin internet

Copia toda esta carpeta completa, incluyendo:

- `mouse_active.py`
- `.env`
- `requirements.txt`
- `install_offline.bat`
- `run_mouse_active.bat`
- `vendor\wheels`

Luego, en la otra maquina:

1. Ejecuta `install_offline.bat`.
2. Ejecuta `run_mouse_active.bat`.

Nota: la otra maquina debe tener Python instalado. El entorno `.venv` ya creado puede no funcionar si cambia la ruta, version de Python o sistema operativo, por eso se incluye `vendor\wheels` para reconstruirlo sin descargar paquetes.
