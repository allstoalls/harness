# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_browser_replay_driver_main____18883fe984 = False
def fn_browser_replay_driver_main____18883fe984(state) -> None:
    "Generated function: fn_browser_replay_driver_main____18883fe984"
    global _linked_fn_browser_replay_driver_main____18883fe984, unit_b70bec4e12f7, unit_caa59d59ce3c, unit_f6015366f194
    if not _linked_fn_browser_replay_driver_main____18883fe984:
        from harness._translated.units.apps.web.src import main_828841d560 as unit_b70bec4e12f7
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_c as unit_caa59d59ce3c
        from harness._translated.units.apps.web import index_0cbdd25689 as unit_f6015366f194
        _linked_fn_browser_replay_driver_main____18883fe984 = True
    try:
        value_1 = unit_f6015366f194.fn_html_7081dcd4defa739bb85810b5e63f5e54e4e_efba51e07e(state)
        value_2 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7
        value_2 = value_2._value if not value_2._state else value_2.get()
        value_3 = unit_caa59d59ce3c.fn_t2p_rt_browser_replay_ts_jsBrowserReplay_60397431aa(state, value_1, value_2, False, True, True)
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
    try:
        value_1 = unit_73e301235121.fn_t2p_rt_core_ts_jsFinishJobs_407997____69cfba5161(state)
        return None
    except _Return as returned:
        return returned.value
