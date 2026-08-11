# Mouse Active

Mantiene Windows despierto y mueve el mouse cada 10 minutos hasta las 12:30 a. m. del dia siguiente (o hasta que se cumpla el tiempo que definas con `DURATION_MINUTES`, apagando el equipo al terminar).

## Configurar

Edita `.env` para cambiar el intervalo, la hora final o el tiempo de encendido:

```env
MOVE_INTERVAL_SECONDS=10
MOVE_DISTANCE_PIXELS=120
TARGET_HOUR=0
TARGET_MINUTE=30
DURATION_MINUTES=0
```

Para produccion, usa `MOVE_INTERVAL_SECONDS=600`.

### Apagado automatico despues de X tiempo

Si defines `DURATION_MINUTES` con un valor mayor a 0 (por ejemplo `480` para 8 horas), el script:

- Ignora `TARGET_HOUR`/`TARGET_MINUTE`.
- Mueve el mouse hasta que se cumpla ese tiempo.
- Apaga el equipo automaticamente (`shutdown /s`) al finalizar.

Si `DURATION_MINUTES` es `0` (o no esta definido), se usa la hora final (`TARGET_HOUR`/`TARGET_MINUTE`) y el equipo NO se apaga, como antes.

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
