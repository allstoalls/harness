# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_browser_replay_driver_main____18883fe984 = False
def fn_browser_replay_driver_main____18883fe984(state) -> None:
    "Generated function: fn_browser_replay_driver_main____18883fe984"
    global _linked_fn_browser_replay_driver_main____18883fe984, unit_83262983a516, unit_9d63ef9f21e4, unit_b70bec4e12f7
    if not _linked_fn_browser_replay_driver_main____18883fe984:
        from pcc_electron.runtime.units.runtime_source import browser_replay_beb69462c3 as unit_83262983a516
        from harness._translated.units.apps.web import index_3dbf19acaf as unit_9d63ef9f21e4
        from harness._translated.units.apps.web.src import main_828841d560 as unit_b70bec4e12f7
        _linked_fn_browser_replay_driver_main____18883fe984 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_9d63ef9f21e4.fn_html_9494e6dcf55116014016a3c7667bc430245_0621e8f93a(state)
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_83262983a516.fn_t2p_rt_browser_replay_ts_jsBrowserReplay_a04884277c(state, value_2, value_4, value_5, value_6)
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
    global _linked_fn_browser_replay_driver_t2p_session_main___d20d864f0a, unit_3d0c4d3b503e
    if not _linked_fn_browser_replay_driver_t2p_session_main___d20d864f0a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_browser_replay_driver_t2p_session_main___d20d864f0a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsFinishJobs_404314____c8f9411828(state)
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
