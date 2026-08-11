# Mouse Active

Mantiene Windows despierto y mueve el mouse cada 10 minutos. Al iniciar, el script pregunta en la terminal por cuanto tiempo debe permanecer encendido; al cumplirse ese tiempo, apaga el equipo automaticamente.

## Configurar

Edita `.env` para cambiar el intervalo del movimiento o la hora final de respaldo:

```env
MOVE_INTERVAL_SECONDS=10
MOVE_DISTANCE_PIXELS=120
TARGET_HOUR=0
TARGET_MINUTE=30
```

Para produccion, usa `MOVE_INTERVAL_SECONDS=600`.

### Apagado automatico despues de X tiempo

Al ejecutar el script, este pregunta en la consola:

```
Cuanto tiempo quieres que el equipo permanezca encendido?
Ejemplos: 90 o 90m (minutos), 2h o 2.5h (horas).
Deja vacio para usar la hora fija de .env (TARGET_HOUR/TARGET_MINUTE) sin apagado automatico.
>
```

- Si escribes un tiempo (ej. `90m`, `2h`), el script mueve el mouse durante ese tiempo y luego **apaga el equipo automaticamente** (`shutdown /s`), ignorando `TARGET_HOUR`/`TARGET_MINUTE`.
- Si dejas la respuesta vacia (Enter), se usa la hora final fija (`TARGET_HOUR`/`TARGET_MINUTE` del `.env`) y el equipo **no** se apaga, como antes.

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
