import time
from functools import partial
from itertools import cycle
from queue import Empty, Queue

from pynput import keyboard

WALKING_KEYS = ("w", "s")
WALKING_HOLD_MS = 40
WALKING_DELAY_MS = 20

SWIRL_KEYS = ("a", "d")
SWIRL_HOLD_MS = 25
SWIRL_DELAY_MS = 360  # Gap from releasing one key to pressing the next.
HOLD_STEP_MS = 10
DELAY_STEP_MS = 1

# Each shortcut uses Ctrl + Alt plus the key below.
HOTKEYS = {
    "k": ("toggle", "Starten / Pausieren"),
    "m": ("switch", "Walking / Swirl"),
    "j": ("shorter_gap", "Swirl: kürzere Pause"),
    "l": ("longer_gap", "Swirl: längere Pause"),
    "u": ("shorter_hold", "Swirl: kürzer halten"),
    "i": ("longer_hold", "Swirl: länger halten"),
    "x": ("exit", "Beenden"),
}


def run_automation(
    controller: keyboard.Controller, listener: keyboard.GlobalHotKeys, commands: Queue
) -> None:
    active = False
    swirl = False
    keys = cycle(WALKING_KEYS)
    held_key = None
    swirl_hold = SWIRL_HOLD_MS
    swirl_delay = SWIRL_DELAY_MS
    next_action = 0.0

    def show_status() -> None:
        state = "GESTARTET" if active else "PAUSIERT"
        mode = "Swirl" if swirl else "Walking"
        hold = swirl_hold if swirl else WALKING_HOLD_MS
        delay = swirl_delay if swirl else WALKING_DELAY_MS
        print(f"[Status] {state} | {mode} | Halten: {hold} ms | Pause: {delay} ms")

    def release_key() -> None:
        nonlocal held_key
        if held_key is not None:
            controller.release(held_key)
            held_key = None

    show_status()
    try:
        while listener.running and listener.is_alive():
            # Wake immediately for hotkeys, even during a long hold or gap.
            # Bound idle waits to notice listener failures and Ctrl+C on Windows.
            timeout = 0.5
            if active:
                timeout = min(timeout, max(0, next_action - time.monotonic()))
            try:
                command = commands.get(timeout=timeout)
            except Empty:
                if not active or time.monotonic() < next_action:
                    continue

                if held_key is None:
                    held_key = next(keys)
                    controller.press(held_key)
                    duration = swirl_hold if swirl else WALKING_HOLD_MS
                else:
                    release_key()
                    duration = swirl_delay if swirl else WALKING_DELAY_MS
                next_action = time.monotonic() + duration / 1000
                continue

            if command == "exit":
                break
            if command in ("toggle", "switch"):
                release_key()
                next_action = 0.0
                if command == "toggle":
                    active = not active
                else:
                    swirl = not swirl
                    keys = cycle(SWIRL_KEYS if swirl else WALKING_KEYS)
            elif not swirl:
                print("Zum Ändern der Zeiten zuerst Swirl auswählen.")
            elif command == "shorter_gap" and swirl_delay > DELAY_STEP_MS:
                swirl_delay -= DELAY_STEP_MS
            elif command == "longer_gap":
                swirl_delay += DELAY_STEP_MS
            elif command == "shorter_hold" and swirl_hold > HOLD_STEP_MS:
                swirl_hold -= HOLD_STEP_MS
            elif command == "longer_hold":
                swirl_hold += HOLD_STEP_MS
            show_status()
    finally:
        release_key()


def main() -> None:
    if min(SWIRL_HOLD_MS, SWIRL_DELAY_MS, HOLD_STEP_MS, DELAY_STEP_MS) <= 0:
        raise ValueError("Swirl timings and steps must be positive.")

    controller = keyboard.Controller()
    commands = Queue()
    hotkeys = {}

    # Only the main loop sends keystrokes. Listener callbacks just queue commands.
    print("Steuerung:")
    for key, (command, description) in HOTKEYS.items():
        hotkeys[f"<ctrl>+<alt>+{key}"] = partial(commands.put, command)
        print(f"  Strg + Alt + {key.upper()} : {description}")

    with keyboard.GlobalHotKeys(hotkeys) as listener:
        run_automation(controller, listener, commands)
    listener.join()
    print("[Status] Beende Skript...")


if __name__ == "__main__":
    main()
