# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_browser_replay_driver_main____18883fe984 = False
def fn_browser_replay_driver_main____18883fe984(state) -> None:
    "Generated function: fn_browser_replay_driver_main____18883fe984"
    global _linked_fn_browser_replay_driver_main____18883fe984, unit_124bf96eefb1, unit_4e3c375dbbcb, unit_71e1fa429a15, unit_83262983a516, unit_982a8213d58c, unit_98dc5857e65f, unit_ca9fd11e9478
    if not _linked_fn_browser_replay_driver_main____18883fe984:
        from harness._translated.units.apps.desktop.src.client import welcome_503b2fcb57 as unit_124bf96eefb1
        from harness._translated.units.apps.desktop.src import preload_welcome_43e08def35 as unit_4e3c375dbbcb
        from harness._translated.units.compiler import t2p_css_catalog_393ae2ccfc3771bdb23defe040d2a972afc00ddc65fdf104045a0ea6405dc3d2_a13fe8a538 as unit_71e1fa429a15
        from pcc_electron.runtime.units.runtime_source import browser_replay_beb69462c3 as unit_83262983a516
        from harness._translated.units.apps.desktop.renderer import welcome_79020bb3fa as unit_982a8213d58c
        from harness._translated.units.apps.desktop.src import locale_ecc346b0ab as unit_98dc5857e65f
        from harness._translated.units.apps.desktop.src import welcome_window_3bfa9fd6ed as unit_ca9fd11e9478
        _linked_fn_browser_replay_driver_main____18883fe984 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_982a8213d58c.fn_html_2486e9a143332f0cc0397ac7fd2f63c36aa_894f84c250(state)
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = state.global_apps_desktop_src_client_welcome_tsx_t2p__b380e98194.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = state.global_t2p_preload_apps_desktop_src_preload_wel_147f495f03.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = state.global_t2p_main_apps_desktop_src_welcome_window_52661efffc.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = state.global_t2p_main_apps_desktop_src_locale_ts_t2p__0cb662b282.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("openWelcomeWindow")
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("resolveDesktopLocale")
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("en")
                _roots.operands[-1].append(value_13)
                value_14 = _Cell("/sources/deepseek-harness/apps/desktop")
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(False)
                _roots.operands[-1].append(value_16)
                value_17 = unit_71e1fa429a15.fn_t2p_css_catalog_393ae2ccfc3771bdb23defe0_4ef3e4febe(state)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(False)
                _roots.operands[-1].append(value_19)
                value_20 = unit_83262983a516.fn_t2p_rt_browser_replay_ts_jsBrowserReplay_7c13755920(state, value_2, value_4, value_6, value_8, value_10, value_11, value_12, value_13, value_14, value_15, value_16, value_18, value_19)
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
        try:
            with _roots.heap.statement_context:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_jsFinishJobs_292252____0fe1aa03f1(state)
            return None
        except _Return as returned:
            return returned.value
