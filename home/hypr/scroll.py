#!/usr/bin/python3 -IS
"""Scroll one wheel step, click, or hold the left button under the cursor:
scroll.py left|down|up|right|click-left|click-right
scroll.py hold-left PATH  (releases once PATH exists, then removes it)

Speaks the Wayland wire protocol directly (zwlr_virtual_pointer_v1), so it
needs neither a daemon nor access to /dev/uinput.
"""
import os
import socket
import struct
import sys
import time

VERTICAL, HORIZONTAL = 0, 1
STEPS = {
    "left": (HORIZONTAL, -1),
    "down": (VERTICAL, 1),
    "up": (VERTICAL, -1),
    "right": (HORIZONTAL, 1),
}
BUTTONS = {"click-left": 272, "click-right": 273}
RELEASED, PRESSED = 0, 1
HOLD_LIMIT = 60
STEP_LENGTH = 15
SOURCE_WHEEL = 0
MANAGER = "zwlr_virtual_pointer_manager_v1"
DISPLAY_ID, REGISTRY_ID, GLOBALS_DONE_ID, MANAGER_ID, POINTER_ID, SCROLL_DONE_ID = range(1, 7)


def request(object_id, opcode, body=b""):
    return struct.pack("=II", object_id, (8 + len(body)) << 16 | opcode) + body


def string(text):
    data = text.encode() + b"\0"
    return struct.pack("=I", len(data)) + data + b"\0" * (-len(data) % 4)


def events_until_done(stream, callback_id):
    while True:
        header = stream.read(8)
        if len(header) < 8:
            sys.exit("scroll.py: compositor closed the connection")
        object_id, size_opcode = struct.unpack("=II", header)
        body = stream.read((size_opcode >> 16) - 8)
        opcode = size_opcode & 0xFFFF
        if object_id == DISPLAY_ID and opcode == 0:
            sys.exit(f"scroll.py: protocol error: {body[12:]!r}")
        if object_id == callback_id:
            return
        yield object_id, opcode, body


def find_manager(stream):
    found = None
    for object_id, opcode, body in events_until_done(stream, GLOBALS_DONE_ID):
        if object_id == REGISTRY_ID and opcode == 0:
            name, length = struct.unpack_from("=II", body)
            if body[8:8 + length - 1].decode() == MANAGER:
                found = name
    if found is None:
        sys.exit(f"scroll.py: compositor does not offer {MANAGER}")
    return found


def scroll(now, axis, step):
    length = step * STEP_LENGTH * 256
    return (
        request(POINTER_ID, 5, struct.pack("=I", SOURCE_WHEEL))
        + request(POINTER_ID, 7, struct.pack("=IIii", now, axis, length, step))
        + request(POINTER_ID, 4)
    )


def press(now, button, state):
    return request(POINTER_ID, 2, struct.pack("=III", now, button, state)) + request(POINTER_ID, 4)


def click(now, button):
    return press(now, button, PRESSED) + press(now, button, RELEASED)


def wait_for(path):
    deadline = time.monotonic() + HOLD_LIMIT
    while not os.path.exists(path) and time.monotonic() < deadline:
        time.sleep(0.01)
    if os.path.exists(path):
        os.remove(path)


def milliseconds():
    return time.monotonic_ns() // 1_000_000 & 0xFFFFFFFF


def main():
    action, *paths = sys.argv[1:] or [""]
    holding = action == "hold-left" and len(paths) == 1
    if not holding and (paths or action not in STEPS.keys() | BUTTONS.keys()):
        sys.exit("usage: scroll.py left|down|up|right|click-left|click-right|hold-left PATH")

    connection = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    connection.settimeout(2)
    connection.connect(os.path.join(os.environ["XDG_RUNTIME_DIR"], os.environ["WAYLAND_DISPLAY"]))
    stream = connection.makefile("rb")

    connection.sendall(
        request(DISPLAY_ID, 1, struct.pack("=I", REGISTRY_ID))
        + request(DISPLAY_ID, 0, struct.pack("=I", GLOBALS_DONE_ID))
    )
    manager = find_manager(stream)

    now = milliseconds()
    if holding:
        events = press(now, BUTTONS["click-left"], PRESSED)
    elif action in BUTTONS:
        events = click(now, BUTTONS[action])
    else:
        events = scroll(now, *STEPS[action])
    connection.sendall(
        request(REGISTRY_ID, 0, struct.pack("=I", manager) + string(MANAGER) + struct.pack("=II", 1, MANAGER_ID))
        + request(MANAGER_ID, 0, struct.pack("=II", 0, POINTER_ID))
        + events
    )
    if holding:
        wait_for(paths[0])
        connection.sendall(press(milliseconds(), BUTTONS["click-left"], RELEASED))
    connection.sendall(request(DISPLAY_ID, 0, struct.pack("=I", SCROLL_DONE_ID)))
    for _ in events_until_done(stream, SCROLL_DONE_ID):
        pass


main()
