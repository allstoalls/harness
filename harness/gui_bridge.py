"""Narrow native window bridge over pcc-gui's pcc-Python AppKit/Metal window.

The window, event pump, Metal rectangles and window text are pcc_gui
functions compiled into this program by pcc1; there is no dynamic library.
"""

from pcc.extern import (
    c_int64,
    c_ptr,
    c_rawptr,
    extern,
)
from pcc.unsafe import (
    define_global_i64_array,
    global_addr,
    load_i64,
    load_ptr,
    null,
    stack_alloc,
    store_i64,
)


pcc_platform_sleep_ns = extern("pcc_platform_sleep_ns", (c_int64,), c_int64)
window_create = extern("pcc_gui_metal_window_create", (c_rawptr, c_int64, c_int64), c_rawptr)
window_show = extern("pcc_gui_metal_window_show", (c_rawptr,), c_int64)
window_render = extern(
    "pcc_gui_metal_window_render",
    (c_rawptr, c_rawptr, c_rawptr, c_int64, c_int64, c_int64),
    c_int64,
)
window_text = extern(
    "pcc_gui_metal_window_text",
    (c_rawptr, c_rawptr, c_rawptr, c_int64, c_int64, c_int64),
    c_int64,
)
run_loop_pump = extern("pcc_gui_metal_run_loop_pump", (), c_int64)
window_is_closed = extern("pcc_gui_metal_window_is_closed", (c_rawptr,), c_int64)
window_poll_click = extern("pcc_gui_metal_window_poll_click", (c_rawptr, c_rawptr, c_rawptr), c_int64)
window_capture = extern("pcc_gui_metal_window_capture", (c_rawptr, c_rawptr), c_int64)
window_close = extern("pcc_gui_metal_window_close", (c_rawptr,), c_int64)

# Byte offsets into the bridge-owned raw state array.
WINDOW_SLOT = 0
WIDTH_SLOT = 8
HEIGHT_SLOT = 16
RENDER_ACK_SLOT = 24
TEXT_COUNT_SLOT = 32

# Existing kit render-record ABI, consumed without retaining borrowed pointers.
TEXT_RECORD_BYTES = 48
TEXT_X_OFFSET = 0
TEXT_Y_OFFSET = 8
TEXT_LENGTH_OFFSET = 16
TEXT_FONT_OFFSET = 24
TEXT_COLOR_OFFSET = 32
TEXT_POINTER_OFFSET = 40
TEXT_CALL_BYTES = 48
TEXT_CALL_SLOT_OFFSET = 0
TEXT_CALL_X_OFFSET = 8
TEXT_CALL_Y_OFFSET = 16
TEXT_CALL_RESERVED_X_OFFSET = 24
TEXT_CALL_RESERVED_Y_OFFSET = 32
NATIVE_TEXT_CAPACITY = 512

define_global_i64_array("harness_gui_bridge_state", 0, 0, 0, -1, 0)


def _g(offset: int) -> int:
    return load_i64(global_addr("harness_gui_bridge_state"), offset)


def _setg(offset: int, value: int) -> None:
    store_i64(global_addr("harness_gui_bridge_state"), offset, value)


# Raw addresses are ints in an application module, and the window functions
# take c_rawptr, so an int-typed address reaches them as the address itself.
def init(title: c_ptr, width: int, height: int) -> int:
    if _g(WINDOW_SLOT) != 0:
        return -4
    window = window_create(title, width, height)
    if window == 0:
        return -3
    _setg(WINDOW_SLOT, window)
    _setg(WIDTH_SLOT, width)
    _setg(HEIGHT_SLOT, height)
    _setg(RENDER_ACK_SLOT, -1)
    _setg(TEXT_COUNT_SLOT, 0)
    window_show(window)
    run_loop_pump()
    return 0


def render_scene(rects: int, colors: int, rect_count: int, texts: int, text_count: int) -> None:
    if _g(WINDOW_SLOT) == 0:
        return
    if text_count < 0 or text_count > NATIVE_TEXT_CAPACITY:
        raise ValueError("Harness text count exceeds the native slot capacity")
    window = _g(WINDOW_SLOT)
    _setg(
        RENDER_ACK_SLOT,
        window_render(window, rects, colors, rect_count, _g(WIDTH_SLOT), _g(HEIGHT_SLOT)),
    )
    i = 0
    while i < text_count:
        record = texts
        params = stack_alloc(TEXT_CALL_BYTES)
        store_i64(params, TEXT_CALL_SLOT_OFFSET, i)
        store_i64(params, TEXT_CALL_X_OFFSET, load_i64(record, i * TEXT_RECORD_BYTES + TEXT_X_OFFSET))
        store_i64(params, TEXT_CALL_Y_OFFSET, load_i64(record, i * TEXT_RECORD_BYTES + TEXT_Y_OFFSET))
        store_i64(params, TEXT_CALL_RESERVED_X_OFFSET, 0)
        store_i64(params, TEXT_CALL_RESERVED_Y_OFFSET, 0)
        window_text(
            window,
            load_ptr(record, i * TEXT_RECORD_BYTES + TEXT_POINTER_OFFSET),
            params,
            load_i64(record, i * TEXT_RECORD_BYTES + TEXT_LENGTH_OFFSET),
            load_i64(record, i * TEXT_RECORD_BYTES + TEXT_FONT_OFFSET),
            load_i64(record, i * TEXT_RECORD_BYTES + TEXT_COLOR_OFFSET),
        )
        i += 1
    # Clear every previously published slot, including transcripts above the
    # old fixed 64-slot clearing range, when a new session has fewer rows.
    while i < _g(TEXT_COUNT_SLOT):
        params = stack_alloc(TEXT_CALL_BYTES)
        store_i64(params, TEXT_CALL_SLOT_OFFSET, i)
        window_text(window, null(), params, 0, 12, 0)
        i += 1
    _setg(TEXT_COUNT_SLOT, text_count)


def render_ack() -> int:
    return _g(RENDER_ACK_SLOT)


def poll_click(x_out: int, y_out: int) -> int:
    if _g(WINDOW_SLOT) == 0:
        return 0
    return window_poll_click(_g(WINDOW_SLOT), x_out, y_out)


def running() -> int:
    if _g(WINDOW_SLOT) == 0:
        return 0
    run_loop_pump()
    return 0 if window_is_closed(_g(WINDOW_SLOT)) != 0 else 1


def sleep(milliseconds: int) -> None:
    pcc_platform_sleep_ns(milliseconds * 1000000)


def capture(path: int) -> int:
    if _g(WINDOW_SLOT) == 0:
        return -1
    return window_capture(_g(WINDOW_SLOT), path)


def close() -> None:
    if _g(WINDOW_SLOT) == 0:
        return
    window = _g(WINDOW_SLOT)
    # Revoke the handle before the platform callback, even if it fails.
    offset = 0
    while offset <= TEXT_COUNT_SLOT:
        _setg(offset, 0)
        offset += 8
    _setg(RENDER_ACK_SLOT, -1)
    window_close(window)
