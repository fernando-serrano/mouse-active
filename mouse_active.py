from __future__ import annotations

import ctypes
import os
import subprocess
import time
from datetime import datetime, timedelta
from pathlib import Path

import pyautogui


ENV_FILE = Path(__file__).with_name(".env")
DEFAULT_MOVE_INTERVAL_SECONDS = 10 * 60
DEFAULT_MOVE_DISTANCE_PIXELS = 80
DEFAULT_TARGET_HOUR = 0
DEFAULT_TARGET_MINUTE = 30
SHUTDOWN_WARNING_SECONDS = 30

ES_CONTINUOUS = 0x80000000
ES_DISPLAY_REQUIRED = 0x00000002
ES_SYSTEM_REQUIRED = 0x00000001


def load_env_file() -> None:
    if not ENV_FILE.exists():
        return

    for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
        line = line.strip()

        if not line or line.startswith("#") or "=" not in line:
            continue

        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def env_int(name: str, default: int) -> int:
    value = os.environ.get(name)

    if value is None:
        return default

    try:
        return int(value)
    except ValueError:
        print(f"Valor invalido para {name}: {value!r}. Se usara {default}.")
        return default


def parse_duration_to_minutes(raw: str) -> int | None:
    raw = raw.strip().lower().replace(",", ".")

    if not raw:
        return None

    if raw.endswith("h"):
        try:
            return round(float(raw[:-1]) * 60)
        except ValueError:
            return None

    if raw.endswith("m"):
        raw = raw[:-1]

    try:
        minutes = round(float(raw))
    except ValueError:
        return None

    return minutes if minutes > 0 else None


def prompt_duration_minutes() -> int:
    print()
    print("Cuanto tiempo quieres que el equipo permanezca encendido?")
    print("Ejemplos: 90 o 90m (minutos), 2h o 2.5h (horas).")
    print("Deja vacio para usar la hora fija de .env (TARGET_HOUR/TARGET_MINUTE) sin apagado automatico.")

    while True:
        raw = input("> ")

        if not raw.strip():
            return 0

        minutes = parse_duration_to_minutes(raw)

        if minutes is not None:
            return minutes

        print("Valor invalido. Intenta de nuevo (ej: 90m, 2h) o Enter para omitir.")


def next_day_target(now: datetime, target_hour: int, target_minute: int) -> datetime:
    tomorrow = now.date() + timedelta(days=1)
    return datetime.combine(tomorrow, datetime.min.time()).replace(
        hour=target_hour,
        minute=target_minute,
    )


def keep_windows_awake() -> None:
    ctypes.windll.kernel32.SetThreadExecutionState(
        ES_CONTINUOUS | ES_DISPLAY_REQUIRED | ES_SYSTEM_REQUIRED
    )


def allow_windows_sleep_again() -> None:
    ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS)


def shutdown_windows(warning_seconds: int) -> None:
    print(f"Apagando el equipo en {warning_seconds} segundos...")
    subprocess.run(
        ["shutdown", "/s", "/t", str(warning_seconds)],
        check=False,
    )


def move_mouse(distance_pixels: int) -> None:
    current_x, current_y = pyautogui.position()
    pyautogui.moveRel(distance_pixels, 0, duration=0.2)
    pyautogui.moveRel(0, distance_pixels, duration=0.2)
    pyautogui.moveRel(-distance_pixels, 0, duration=0.2)
    pyautogui.moveRel(0, -distance_pixels, duration=0.2)
    pyautogui.moveTo(current_x, current_y, duration=0.2)


def main() -> None:
    load_env_file()

    move_interval_seconds = env_int(
        "MOVE_INTERVAL_SECONDS",
        DEFAULT_MOVE_INTERVAL_SECONDS,
    )
    move_distance_pixels = env_int(
        "MOVE_DISTANCE_PIXELS",
        DEFAULT_MOVE_DISTANCE_PIXELS,
    )
    duration_minutes = prompt_duration_minutes()

    if duration_minutes > 0:
        end_at = datetime.now() + timedelta(minutes=duration_minutes)
        shutdown_on_finish = True
    else:
        target_hour = env_int("TARGET_HOUR", DEFAULT_TARGET_HOUR)
        target_minute = env_int("TARGET_MINUTE", DEFAULT_TARGET_MINUTE)
        end_at = next_day_target(datetime.now(), target_hour, target_minute)
        shutdown_on_finish = False

    pyautogui.FAILSAFE = True

    print(f"Mouse activo hasta: {end_at:%Y-%m-%d %H:%M}")
    print(f"Intervalo entre movimientos: {move_interval_seconds} segundos")
    print(f"Distancia del movimiento: {move_distance_pixels} pixeles")
    if shutdown_on_finish:
        print("Al llegar a esa hora, el equipo se apagara automaticamente.")
    print("Mueve el mouse a una esquina de la pantalla para detener por seguridad.")

    keep_windows_awake()

    finished_naturally = False

    try:
        while datetime.now() < end_at:
            move_mouse(move_distance_pixels)
            print(f"Movimiento realizado: {datetime.now():%Y-%m-%d %H:%M:%S}")
            time.sleep(move_interval_seconds)
        finished_naturally = True
    except KeyboardInterrupt:
        print("Ejecucion detenida por el usuario.")
    finally:
        allow_windows_sleep_again()
        print("Finalizado. Windows puede suspender la pantalla nuevamente.")

    if finished_naturally and shutdown_on_finish:
        shutdown_windows(SHUTDOWN_WARNING_SECONDS)


if __name__ == "__main__":
    main()
