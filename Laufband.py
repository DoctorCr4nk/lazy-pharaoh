import threading
import time
from pynput import keyboard

HOLD_SECONDS = 0.04  # Taste kurz halten, damit das Spiel sie sicher erkennt
DELAY_SECONDS = 0.02  # 20 ms Pause nach dem Loslassen

running = False
stop_program = False
lock = threading.Lock()

kb_controller = keyboard.Controller()

def press_key(key_char: str) -> None:
    kb_controller.press(key_char)
    time.sleep(HOLD_SECONDS)
    kb_controller.release(key_char)


def input_loop() -> None:
    global running, stop_program
    toggle_ws = True

    while True:
        with lock:
            if stop_program:
                break
            is_running = running

        if is_running:
            key_to_press = "w" if toggle_ws else "s"
            press_key(key_to_press)
            toggle_ws = not toggle_ws
            time.sleep(DELAY_SECONDS)
        else:
            time.sleep(0.05)


def toggle_running() -> None:
    global running
    with lock:
        running = not running
        state = "GESTARTET" if running else "PAUSIERT"
    print(f"[Status] {state}")


def exit_program() -> None:
    global running, stop_program
    with lock:
        running = False
        stop_program = True
    print("[Status] Beende Skript...")
    return False  # Stoppt den pynput Listener


def main() -> None:
    print("Steuerung:")
    print("  Strg + Alt + K : Starten / Pausieren")
    print("  Strg + Alt + X : Beenden")

    worker = threading.Thread(target=input_loop, daemon=True)
    worker.start()

    hotkeys = keyboard.GlobalHotKeys({
        "<ctrl>+<alt>+k": toggle_running,
        "<ctrl>+<alt>+x": exit_program,
    })

    with hotkeys:
        hotkeys.join()

    worker.join(timeout=1.0)


if __name__ == "__main__":
    main()
