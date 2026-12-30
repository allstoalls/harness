# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_browser_replay_driver_main____18883fe984 = False
def fn_browser_replay_driver_main____18883fe984(state) -> None:
    "Generated function: fn_browser_replay_driver_main____18883fe984"
    global _linked_fn_browser_replay_driver_main____18883fe984, unit_124bf96eefb1, unit_1311ffedc8b3, unit_259b81372571, unit_4e3c375dbbcb, unit_98dc5857e65f, unit_991c9b60d6ab, unit_ca9fd11e9478
    if not _linked_fn_browser_replay_driver_main____18883fe984:
        from harness._translated.units.apps.desktop.src.client import welcome_503b2fcb57 as unit_124bf96eefb1
        from harness._translated.units.compiler import t2p_css_catalog_ac61ef369c7500158b44d9416cfeee8fcf4944d48102357348dad1c5d7476ed6_d77f8da8de as unit_1311ffedc8b3
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_2 as unit_259b81372571
        from harness._translated.units.apps.desktop.src import preload_welcome_43e08def35 as unit_4e3c375dbbcb
        from harness._translated.units.apps.desktop.src import locale_ecc346b0ab as unit_98dc5857e65f
        from harness._translated.units.apps.desktop.renderer import welcome_4592dccf57 as unit_991c9b60d6ab
        from harness._translated.units.apps.desktop.src import welcome_window_3bfa9fd6ed as unit_ca9fd11e9478
        _linked_fn_browser_replay_driver_main____18883fe984 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_991c9b60d6ab.fn_html_93bb048f913cb5dd959b2fea60627c8dfe5_476f69cb19(state)
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = state.global_apps_desktop_src_client_welcome_tsx_t2p__b380e98194.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = state.global_t2p_preload_apps_desktop_src_preload_wel_147f495f03.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = state.global_t2p_main_apps_desktop_src_welcome_window_52661efffc.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = state.global_t2p_main_apps_desktop_src_locale_ts_t2p__0cb662b282.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("openWelcomeWindow")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("resolveDesktopLocale")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("en")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("/sources/deepseek-harness/apps/desktop")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_1311ffedc8b3.fn_t2p_css_catalog_ac61ef369c7500158b44d941_47138ee8bb(state)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_259b81372571.fn_t2p_rt_browser_replay_ts_jsBrowserReplay_37d6a2b7da(state, value_2, value_4, value_6, value_8, value_10, value_11, value_12, value_13, value_14, value_15, value_16, value_18, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_browser_replay_driver_t2p_session_main___d20d864f0a = False
def fn_browser_replay_driver_t2p_session_main___d20d864f0a(state) -> None:
    "Generated function: fn_browser_replay_driver_t2p_session_main___d20d864f0a"
    global _linked_fn_browser_replay_driver_t2p_session_main___d20d864f0a, unit_73e301235121
    if not _linked_fn_browser_replay_driver_t2p_session_main___d20d864f0a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_browser_replay_driver_t2p_session_main___d20d864f0a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_jsFinishJobs_407997____69cfba5161(state)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
