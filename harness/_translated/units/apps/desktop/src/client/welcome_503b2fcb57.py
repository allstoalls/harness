# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_apps_desktop_src_client_welcome_tsx_t2p__e521772d8c = False
def fn_apps_desktop_src_client_welcome_tsx_t2p__e521772d8c(state) -> None:
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__e521772d8c"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__e521772d8c, unit_73e301235121, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__e521772d8c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__e521772d8c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_apps_desktop_src_client_welcome_tsx_cont_39e0daefd9.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("container")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_5, value_7)
                value_9 = value_8
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("Error")
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(True)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        with _roots.heap.scope_context:
                            try:
                                value_17 = "desktop welcome: missing React root"
                                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                                value_19 = _Cell(value_18)
                                value_20 = _Vector([value_19], 1)
                                local_t2p_l35492_40d079007a_20 = _roots.bind(_Cell(value_20))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_22 = _roots.keep(local_t2p_l35492_40d079007a_20)
                            value_23 = value_22
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_16, value_24)
                        _stmt_stack[-1].append(value_25)
                        raise _Thrown("_exception_722c8d56560652", value_25, True)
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
                else:
                    pass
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

_linked_fn_apps_desktop_src_client_welcome_tsx_t2p__a2b9e67886 = False
def fn_apps_desktop_src_client_welcome_tsx_t2p__a2b9e67886(state) -> None:
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__a2b9e67886"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__a2b9e67886, unit_327198920797, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__a2b9e67886:
        from pcc_npm_react_dom.units import index_2930bff7b6 as unit_327198920797
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__a2b9e67886 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = state.global____npm_cache_packages_6346c0473e77961102_a8319d08c5.get()
                        _stmt_stack[-1].append(value_1)
                        value_2 = _Cell(value_1)
                        _stmt_stack[-1].append(value_2)
                        value_3 = _Cell("__moduleExports")
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell("__moduleExports")
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_2, value_3, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l35493_a1be3b95b8_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l35493_a1be3b95b8_5)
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
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l35493_a1be3b95b8_5
                        value_8 = _storage._copy_722c8d56560652(value_7, False)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "flushSync"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l35494_61daf88259_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l35494_61daf88259_13)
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
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l35493_a1be3b95b8_5
                        value_16 = _storage._copy_722c8d56560652(value_15, False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l35494_61daf88259_13
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l35495_0d7afc6442_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l35495_0d7afc6442_21)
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
                    value_23 = local_t2p_l35495_0d7afc6442_21
                    value_24 = _storage._copy_722c8d56560652(value_23, False)
                    _stmt_stack[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l35493_a1be3b95b8_5
                    value_27 = _storage._copy_722c8d56560652(value_26, False)
                    _stmt_stack[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l35494_61daf88259_13
                    value_30 = _storage._copy_722c8d56560652(value_29, False)
                    _stmt_stack[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_32 = _Cell("")
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(0.0)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell("")
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(False)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(True)
                            _stmt_stack[-1].append(value_36)
                            def value_37():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return fn_apps_desktop_src_client_welcome_tsx_t2p__0d65164996(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_37()
                                return _Function(fn_apps_desktop_src_client_welcome_tsx_t2p__0d65164996, invoke, clone, state._function_code(fn_apps_desktop_src_client_welcome_tsx_t2p__0d65164996), (state, ))
                            value_38 = _roots.keep(value_37())
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_32, value_33, value_34, value_35, value_36, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _roots.keep(_Vector([value_41], 1))
                            local_t2p_l35496_ee29ab610b_42 = _roots.bind(_Cell(value_42))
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
                        value_44 = _roots.keep(local_t2p_l35496_ee29ab610b_42)
                        value_45 = value_44
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_25, value_28, value_31, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = value_47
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

_linked_fn_apps_desktop_src_client_welcome_tsx_t2p__76144496d0 = False
def fn_apps_desktop_src_client_welcome_tsx_t2p__76144496d0(state) -> None:
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__76144496d0"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__76144496d0, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__76144496d0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__76144496d0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = _Cell("window")
                        _stmt_stack[-1].append(value_1)
                        value_2 = _Cell(True)
                        _stmt_stack[-1].append(value_2)
                        value_3 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_1, value_2)
                        _stmt_stack[-1].append(value_3)
                        local_t2p_l35497_476d1a76c1_3 = value_3
                        _roots.scopes[-1].append(local_t2p_l35497_476d1a76c1_3)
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
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l35497_476d1a76c1_3
                        value_6 = _storage._copy_722c8d56560652(value_5, False)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = "addEventListener"
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l35498_727abaef81_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l35498_727abaef81_11)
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
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l35497_476d1a76c1_3
                        value_14 = _storage._copy_722c8d56560652(value_13, False)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l35498_727abaef81_11
                        value_17 = _storage._copy_722c8d56560652(value_16, False)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l35499_e8daf7a589_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l35499_e8daf7a589_19)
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
                    value_21 = local_t2p_l35499_e8daf7a589_19
                    value_22 = _storage._copy_722c8d56560652(value_21, False)
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l35497_476d1a76c1_3
                    value_25 = _storage._copy_722c8d56560652(value_24, False)
                    _stmt_stack[-1].append(value_25)
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l35498_727abaef81_11
                    value_28 = _storage._copy_722c8d56560652(value_27, False)
                    _stmt_stack[-1].append(value_28)
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_30 = "pagehide"
                            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell("")
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(0.0)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell("")
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(False)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(True)
                            _stmt_stack[-1].append(value_37)
                            def value_38():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return fn_apps_desktop_src_client_welcome_tsx_t2p__8b23dde27b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_38()
                                return _Function(fn_apps_desktop_src_client_welcome_tsx_t2p__8b23dde27b, invoke, clone, state._function_code(fn_apps_desktop_src_client_welcome_tsx_t2p__8b23dde27b), (state, ))
                            value_39 = _roots.keep(value_38())
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_33, value_34, value_35, value_36, value_37, value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                    _stmt_stack[-1].append(value_43)
                                    local_t2p_l35500_6b1da1bf01_43 = value_43
                                    _roots.scopes[-1].append(local_t2p_l35500_6b1da1bf01_43)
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
                                _stmt_stack.append([])
                                try:
                                    value_45 = local_t2p_l35500_6b1da1bf01_43
                                    value_46 = _storage._copy_722c8d56560652(value_45, False)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell("once")
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = True
                                    value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_49,))
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_47, value_48, value_51)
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
                                value_53 = local_t2p_l35500_6b1da1bf01_43
                                value_54 = _storage._copy_722c8d56560652(value_53, False)
                                _stmt_stack[-1].append(value_54)
                                value_55 = value_54
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _roots.keep(_Vector([value_32, value_42, value_56], 3))
                            local_t2p_l35501_2c4a678698_57 = _roots.bind(_Cell(value_57))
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
                        value_59 = _roots.keep(local_t2p_l35501_2c4a678698_57)
                        value_60 = value_59
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_23, value_26, value_29, value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = value_62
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

_linked_fn_apps_desktop_src_client_welcome_tsx_t2p__0fab11c8c8 = False
def fn_apps_desktop_src_client_welcome_tsx_t2p__0fab11c8c8(state) -> None:
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__0fab11c8c8"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__0fab11c8c8, unit_51fda80c043a, unit_5bb63d128905, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__0fab11c8c8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_react_dom.units import client_1be154f6fc as unit_5bb63d128905
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__0fab11c8c8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_apps_desktop_src_client_welcome_tsx_cont_39e0daefd9.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("document")
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(True)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_3, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l35502_d14a9130ba_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l35502_d14a9130ba_5)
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
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l35502_d14a9130ba_5
                        value_8 = _storage._copy_722c8d56560652(value_7, False)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "getElementById"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l35503_008257f6a4_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l35503_008257f6a4_13)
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
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l35502_d14a9130ba_5
                        value_16 = _storage._copy_722c8d56560652(value_15, False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l35503_008257f6a4_13
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l35504_81f0a19210_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l35504_81f0a19210_21)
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
                    value_23 = local_t2p_l35504_81f0a19210_21
                    value_24 = _storage._copy_722c8d56560652(value_23, False)
                    _stmt_stack[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l35502_d14a9130ba_5
                    value_27 = _storage._copy_722c8d56560652(value_26, False)
                    _stmt_stack[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l35503_008257f6a4_13
                    value_30 = _storage._copy_722c8d56560652(value_29, False)
                    _stmt_stack[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = "root"
                            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                            value_34 = _Cell(value_33)
                            value_35 = _Vector([value_34], 1)
                            local_t2p_l35505_8711f0b003_35 = _roots.bind(_Cell(value_35))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l35505_8711f0b003_35)
                        value_38 = value_37
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_25, value_28, value_31, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = value_40
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_42)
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
            _stmt_stack.append([])
            try:
                value_44 = fn_apps_desktop_src_client_welcome_tsx_t2p__e521772d8c(state)
                local_t2p_l35506_849e64eb56_44 = value_44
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
            _stmt_stack.append([])
            try:
                value_46 = state.global_apps_desktop_src_client_welcome_tsx_root_9722dd7344.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_48 = state.global____npm_cache_packages_6346c0473e77961102_d4d08e3289.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell("__moduleExports")
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell("__moduleExports")
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_49, value_50, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l35507_62da1b8a00_52 = value_52
                        _roots.scopes[-1].append(local_t2p_l35507_62da1b8a00_52)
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
                    _stmt_stack.append([])
                    try:
                        value_54 = local_t2p_l35507_62da1b8a00_52
                        value_55 = _storage._copy_722c8d56560652(value_54, False)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = "createRoot"
                        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_56, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l35508_93abe2cc6d_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l35508_93abe2cc6d_60)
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
                    _stmt_stack.append([])
                    try:
                        value_62 = local_t2p_l35507_62da1b8a00_52
                        value_63 = _storage._copy_722c8d56560652(value_62, False)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = local_t2p_l35508_93abe2cc6d_60
                        value_66 = _storage._copy_722c8d56560652(value_65, False)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_64, value_67)
                        _stmt_stack[-1].append(value_68)
                        local_t2p_l35509_d7966c1820_68 = value_68
                        _roots.scopes[-1].append(local_t2p_l35509_d7966c1820_68)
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
                    value_70 = local_t2p_l35509_d7966c1820_68
                    value_71 = _storage._copy_722c8d56560652(value_70, False)
                    _stmt_stack[-1].append(value_71)
                    value_72 = _Cell(value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = local_t2p_l35507_62da1b8a00_52
                    value_74 = _storage._copy_722c8d56560652(value_73, False)
                    _stmt_stack[-1].append(value_74)
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = local_t2p_l35508_93abe2cc6d_60
                    value_77 = _storage._copy_722c8d56560652(value_76, False)
                    _stmt_stack[-1].append(value_77)
                    value_78 = _Cell(value_77)
                    _stmt_stack[-1].append(value_78)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_79 = state.global_apps_desktop_src_client_welcome_tsx_cont_39e0daefd9.get()
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell("container")
                            _stmt_stack[-1].append(value_81)
                            value_82 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_80, value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = _roots.keep(_Vector([value_83], 1))
                            local_t2p_l35510_c5f15d4551_84 = _roots.bind(_Cell(value_84))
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
                        value_86 = _roots.keep(local_t2p_l35510_c5f15d4551_84)
                        value_87 = value_86
                    value_88 = _Cell(value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_72, value_75, value_78, value_88)
                    _stmt_stack[-1].append(value_89)
                    value_90 = value_89
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_47, value_91)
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
            _stmt_stack.append([])
            try:
                value_93 = fn_apps_desktop_src_client_welcome_tsx_t2p__a2b9e67886(state)
                local_t2p_l35511_a381db96c6_93 = value_93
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
            _stmt_stack.append([])
            try:
                value_95 = fn_apps_desktop_src_client_welcome_tsx_t2p__76144496d0(state)
                local_t2p_l35512_1a7350ad81_95 = value_95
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

_linked_fn_apps_desktop_src_client_welcome_tsx_t2p__2f3581ad35 = False
def fn_apps_desktop_src_client_welcome_tsx_t2p__2f3581ad35(state):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__2f3581ad35"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__2f3581ad35, unit_327198920797, unit_50eada227e89, unit_52965b3c16a1, unit_54c15ed27d95, unit_5bb63d128905, unit_96c2e7a6b552
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__2f3581ad35:
        from pcc_npm_react_dom.units import index_2930bff7b6 as unit_327198920797
        from harness._translated.units.apps.desktop.src.client import WelcomePage_884aed1ea2 as unit_50eada227e89
        from harness._translated.units.packages.client.ui_theme.src.styles import gradient_shadow_text_2e278963da as unit_52965b3c16a1
        from pcc_npm_react.units import jsx_runtime_f863ed3915 as unit_54c15ed27d95
        from pcc_npm_react_dom.units import client_1be154f6fc as unit_5bb63d128905
        from harness._translated.units.packages.client.ui_theme.src.styles import design_platform_4bfe4197ae as unit_96c2e7a6b552
        _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__2f3581ad35 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                value_2 = _Cell(value_1)
                value_3 = state.global_t2p_css_51f9ffe8ebe5f285c0a6e2d51ee9cad1_90a61b1aa3.get()
                value_4 = _Cell(value_3)
                value_5 = state.global_t2p_css_b5b51b4bd10aa05c3a1891e8cb86b4cb_04724787cc.get()
                value_6 = _Cell(value_5)
                value_7 = state.global____npm_cache_packages_6346c0473e77961102_d4d08e3289.get()
                value_8 = _Cell(value_7)
                value_9 = state.global____npm_cache_packages_6346c0473e77961102_a8319d08c5.get()
                value_10 = _Cell(value_9)
                value_11 = state.global_apps_desktop_src_client_WelcomePage_tsx__d2eb7c08c6.get()
                value_12 = _Cell(value_11)
                value_13 = _Vector([value_2, value_4, value_6, value_8, value_10, value_12], 6)
                local_t2p_l35513_a874868a4b_13 = _roots.bind(_Cell(value_13))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = local_t2p_l35513_a874868a4b_13
                _roots.operands[0].append(value_15)
                return value_15
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_welcome_tsx_t2p__fc083e6402 = False
def fn_apps_desktop_src_client_welcome_tsx_t2p__fc083e6402(state) -> None:
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__fc083e6402"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__fc083e6402, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__fc083e6402:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__fc083e6402 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_apps_desktop_src_client_welcome_tsx_t2p__b380e98194.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_2)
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
            _stmt_stack.append([])
            try:
                value_4 = state.global_apps_desktop_src_client_welcome_tsx_t2p__b380e98194.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_5)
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
            _stmt_stack.append([])
            try:
                value_7 = state.global_apps_desktop_src_client_welcome_tsx_t2p__b380e98194.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_8)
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

def fn_apps_desktop_src_client_welcome_tsx_t2p__ca902c01c6(state):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__ca902c01c6"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l35514_2f66eea5aa_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l35514_2f66eea5aa_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_welcome_tsx_t2p__fb0e3b1b7d = False
def fn_apps_desktop_src_client_welcome_tsx_t2p__fb0e3b1b7d(state):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__fb0e3b1b7d"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__fb0e3b1b7d, unit_5f1acd6a945c
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__fb0e3b1b7d:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__fb0e3b1b7d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("jsx")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("react/jsx-runtime")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_apps_desktop_src_client_welcome_tsx_t2p__09dc5dfc38(state)
                    def clone():
                        return value_3()
                    return _Function(fn_apps_desktop_src_client_welcome_tsx_t2p__09dc5dfc38, invoke, clone, state._function_code(fn_apps_desktop_src_client_welcome_tsx_t2p__09dc5dfc38), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("createRoot")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("react-dom/client")
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke():
                        return fn_apps_desktop_src_client_welcome_tsx_t2p__0436ef9d49(state)
                    def clone():
                        return value_10()
                    return _Function(fn_apps_desktop_src_client_welcome_tsx_t2p__0436ef9d49, invoke, clone, state._function_code(fn_apps_desktop_src_client_welcome_tsx_t2p__0436ef9d49), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("flushSync")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("react-dom")
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke():
                        return fn_apps_desktop_src_client_welcome_tsx_t2p__98b7bbdd46(state)
                    def clone():
                        return value_17()
                    return _Function(fn_apps_desktop_src_client_welcome_tsx_t2p__98b7bbdd46, invoke, clone, state._function_code(fn_apps_desktop_src_client_welcome_tsx_t2p__98b7bbdd46), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_15, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("Welcome")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("./WelcomePage.tsx")
                _stmt_stack[-1].append(value_23)
                def value_24():
                    def invoke():
                        return fn_apps_desktop_src_client_welcome_tsx_t2p__4cbf964e77(state)
                    def clone():
                        return value_24()
                    return _Function(fn_apps_desktop_src_client_welcome_tsx_t2p__4cbf964e77, invoke, clone, state._function_code(fn_apps_desktop_src_client_welcome_tsx_t2p__4cbf964e77), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_22, value_23, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _roots.keep(_Vector([value_7, value_14, value_21, value_28], 4))
                local_t2p_l35515_f56910d421_29 = _roots.bind(_Cell(value_29))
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
            try:
                value_31 = local_t2p_l35515_f56910d421_29
                _roots.operands[0].append(value_31)
                return value_31
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_welcome_tsx_t2p__09dc5dfc38 = False
def fn_apps_desktop_src_client_welcome_tsx_t2p__09dc5dfc38(state):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__09dc5dfc38"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__09dc5dfc38, unit_54c15ed27d95
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__09dc5dfc38:
        from pcc_npm_react.units import jsx_runtime_f863ed3915 as unit_54c15ed27d95
        _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__09dc5dfc38 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_apps_desktop_src_client_welcome_tsx_t2p__0436ef9d49 = False
def fn_apps_desktop_src_client_welcome_tsx_t2p__0436ef9d49(state):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__0436ef9d49"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__0436ef9d49, unit_5bb63d128905
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__0436ef9d49:
        from pcc_npm_react_dom.units import client_1be154f6fc as unit_5bb63d128905
        _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__0436ef9d49 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_6346c0473e77961102_d4d08e3289.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_apps_desktop_src_client_welcome_tsx_t2p__98b7bbdd46 = False
def fn_apps_desktop_src_client_welcome_tsx_t2p__98b7bbdd46(state):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__98b7bbdd46"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__98b7bbdd46, unit_327198920797
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__98b7bbdd46:
        from pcc_npm_react_dom.units import index_2930bff7b6 as unit_327198920797
        _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__98b7bbdd46 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_6346c0473e77961102_a8319d08c5.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_apps_desktop_src_client_welcome_tsx_t2p__4cbf964e77 = False
def fn_apps_desktop_src_client_welcome_tsx_t2p__4cbf964e77(state):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__4cbf964e77"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__4cbf964e77, unit_50eada227e89
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__4cbf964e77:
        from harness._translated.units.apps.desktop.src.client import WelcomePage_884aed1ea2 as unit_50eada227e89
        _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__4cbf964e77 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_apps_desktop_src_client_WelcomePage_tsx__d2eb7c08c6.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_apps_desktop_src_client_welcome_tsx_t2p__8cee5fec6b = False
def fn_apps_desktop_src_client_welcome_tsx_t2p__8cee5fec6b(state, local_t2p_l35516_54ae5ec040_0, local_t2p_l35517_ed18fe7c4a_1, local_t2p_l35518_cce30a0ea6_2):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__8cee5fec6b"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__8cee5fec6b, unit_232313f05355, unit_50eada227e89, unit_51fda80c043a, unit_54c15ed27d95, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__8cee5fec6b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.client import WelcomePage_884aed1ea2 as unit_50eada227e89
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_react.units import jsx_runtime_f863ed3915 as unit_54c15ed27d95
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__8cee5fec6b = True
    with state._heap.frame(state, (local_t2p_l35516_54ae5ec040_0, local_t2p_l35517_ed18fe7c4a_1, local_t2p_l35518_cce30a0ea6_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = state.global_apps_desktop_src_client_welcome_tsx_root_9722dd7344.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell("root")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l35519_429b06178f_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l35519_429b06178f_7)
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
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l35519_429b06178f_7
                        value_10 = _storage._copy_722c8d56560652(value_9, False)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "render"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l35520_bb86793964_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l35520_bb86793964_15)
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
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l35519_429b06178f_7
                        value_18 = _storage._copy_722c8d56560652(value_17, False)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l35520_bb86793964_15
                        value_21 = _storage._copy_722c8d56560652(value_20, False)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l35521_19eb41e707_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l35521_19eb41e707_23)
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
                    value_25 = local_t2p_l35521_19eb41e707_23
                    value_26 = _storage._copy_722c8d56560652(value_25, False)
                    _stmt_stack[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l35519_429b06178f_7
                    value_29 = _storage._copy_722c8d56560652(value_28, False)
                    _stmt_stack[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l35520_bb86793964_15
                    value_32 = _storage._copy_722c8d56560652(value_31, False)
                    _stmt_stack[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_34 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell("__moduleExports")
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell("__moduleExports")
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_35, value_36, value_37)
                                    _stmt_stack[-1].append(value_38)
                                    local_t2p_l35522_5f32ccbff1_38 = value_38
                                    _roots.scopes[-1].append(local_t2p_l35522_5f32ccbff1_38)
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
                                _stmt_stack.append([])
                                try:
                                    value_40 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell("jsx")
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell("react/jsx-runtime")
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_41, value_42, value_43)
                                    _stmt_stack[-1].append(value_44)
                                    local_t2p_l35523_5a636ee409_44 = value_44
                                    _roots.scopes[-1].append(local_t2p_l35523_5a636ee409_44)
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
                                _stmt_stack.append([])
                                try:
                                    value_46 = state.global_apps_desktop_src_client_WelcomePage_tsx__d2eb7c08c6.get()
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell("Welcome")
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell("Welcome")
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_47, value_48, value_49)
                                    _stmt_stack[-1].append(value_50)
                                    local_t2p_l35524_171ce3aaba_50 = value_50
                                    _roots.scopes[-1].append(local_t2p_l35524_171ce3aaba_50)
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
                                _stmt_stack.append([])
                                try:
                                    value_52 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                    _stmt_stack[-1].append(value_52)
                                    local_t2p_l35525_b761cc4f0e_52 = value_52
                                    _roots.scopes[-1].append(local_t2p_l35525_b761cc4f0e_52)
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
                                _stmt_stack.append([])
                                try:
                                    value_54 = local_t2p_l35525_b761cc4f0e_52
                                    value_55 = _storage._copy_722c8d56560652(value_54, False)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell("api")
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell("window")
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(True)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_58, value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell("dshWelcome")
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_61, value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_56, value_57, value_64)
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
                                try:
                                    value_66 = _Vector([], 0)
                                    local_t2p_l35526_a9afecd59c_66 = value_66
                                    _roots.scopes[-1].append(local_t2p_l35526_a9afecd59c_66)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_68 = local_t2p_l35523_5a636ee409_44
                                value_69 = _storage._copy_722c8d56560652(value_68, False)
                                _stmt_stack[-1].append(value_69)
                                value_70 = _Cell(value_69)
                                _stmt_stack[-1].append(value_70)
                                value_71 = local_t2p_l35522_5f32ccbff1_38
                                value_72 = _storage._copy_722c8d56560652(value_71, False)
                                _stmt_stack[-1].append(value_72)
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                with _roots.heap.scope_context:
                                    try:
                                        value_74 = local_t2p_l35524_171ce3aaba_50
                                        value_75 = _storage._copy_722c8d56560652(value_74, False)
                                        value_76 = _Cell(value_75)
                                        value_77 = local_t2p_l35525_b761cc4f0e_52
                                        value_78 = _storage._copy_722c8d56560652(value_77, False)
                                        value_79 = _Cell(value_78)
                                        value_80 = _Vector([value_76, value_79], 2)
                                        local_t2p_l35527_b787dc56c3_80 = _roots.bind(_Cell(value_80))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_82 = _roots.keep(local_t2p_l35527_b787dc56c3_80)
                                    value_83 = value_82
                                value_84 = _Cell(value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_70, value_73, value_84)
                                _stmt_stack[-1].append(value_85)
                                value_86 = value_85
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = _roots.keep(_Vector([value_87], 1))
                            local_t2p_l35528_5117298d5d_88 = _roots.bind(_Cell(value_88))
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
                        value_90 = _roots.keep(local_t2p_l35528_5117298d5d_88)
                        value_91 = value_90
                    value_92 = _Cell(value_91)
                    _stmt_stack[-1].append(value_92)
                    value_93 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_27, value_30, value_33, value_92)
                    _stmt_stack[-1].append(value_93)
                    value_94 = value_93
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
            try:
                value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_95)
                return value_95
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_apps_desktop_src_client_welcome_tsx_t2p__0d65164996(state, local_t2p_l35529_db84321206_0, local_t2p_l35530_810b8287ae_1, local_t2p_l35531_357a2d0e1f_2, local_t2p_l35532_3839b89db3_3):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__0d65164996"
    with state._heap.frame(state, (local_t2p_l35529_db84321206_0, local_t2p_l35530_810b8287ae_1, local_t2p_l35531_357a2d0e1f_2, local_t2p_l35532_3839b89db3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l35532_3839b89db3_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l35529_db84321206_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l35530_810b8287ae_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_apps_desktop_src_client_welcome_tsx_t2p__8cee5fec6b(state, value_6, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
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

_linked_fn_apps_desktop_src_client_welcome_tsx_t2p__6eea71d7fa = False
def fn_apps_desktop_src_client_welcome_tsx_t2p__6eea71d7fa(state, local_t2p_l35533_833125f1e4_0, local_t2p_l35534_8f5fe39c40_1, local_t2p_l35535_348101546b_2):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__6eea71d7fa"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__6eea71d7fa, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__6eea71d7fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__6eea71d7fa = True
    with state._heap.frame(state, (local_t2p_l35533_833125f1e4_0, local_t2p_l35534_8f5fe39c40_1, local_t2p_l35535_348101546b_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = state.global_apps_desktop_src_client_welcome_tsx_root_9722dd7344.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell("root")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l35536_85af17db74_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l35536_85af17db74_7)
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
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l35536_85af17db74_7
                        value_10 = _storage._copy_722c8d56560652(value_9, False)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "unmount"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l35537_9f47d9bb22_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l35537_9f47d9bb22_15)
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
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l35536_85af17db74_7
                        value_18 = _storage._copy_722c8d56560652(value_17, False)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l35537_9f47d9bb22_15
                        value_21 = _storage._copy_722c8d56560652(value_20, False)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l35538_c157c01e58_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l35538_c157c01e58_23)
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
                    value_25 = local_t2p_l35538_c157c01e58_23
                    value_26 = _storage._copy_722c8d56560652(value_25, False)
                    _stmt_stack[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l35536_85af17db74_7
                    value_29 = _storage._copy_722c8d56560652(value_28, False)
                    _stmt_stack[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l35537_9f47d9bb22_15
                    value_32 = _storage._copy_722c8d56560652(value_31, False)
                    _stmt_stack[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = _Vector([], 0)
                            local_t2p_l35539_822229ebb4_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l35539_822229ebb4_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_27, value_30, value_33, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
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
            try:
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_41)
                return value_41
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_apps_desktop_src_client_welcome_tsx_t2p__8b23dde27b(state, local_t2p_l35540_eba61b50e9_0, local_t2p_l35541_ec96fea594_1, local_t2p_l35542_ff81527534_2, local_t2p_l35543_8fdac9fcf4_3):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__8b23dde27b"
    with state._heap.frame(state, (local_t2p_l35540_eba61b50e9_0, local_t2p_l35541_ec96fea594_1, local_t2p_l35542_ff81527534_2, local_t2p_l35543_8fdac9fcf4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l35543_8fdac9fcf4_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l35540_eba61b50e9_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l35541_ec96fea594_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_apps_desktop_src_client_welcome_tsx_t2p__6eea71d7fa(state, value_6, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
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

def fn_apps_desktop_src_client_welcome_tsx_t2p__de07906799(state):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__de07906799"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_apps_desktop_src_client_welcome_tsx_t2p__b380e98194.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_apps_desktop_src_client_welcome_tsx__ini_078a6dfd18 = False
def fn_apps_desktop_src_client_welcome_tsx__ini_078a6dfd18(state) -> None:
    "Generated function: fn_apps_desktop_src_client_welcome_tsx__ini_078a6dfd18"
    global _linked_fn_apps_desktop_src_client_welcome_tsx__ini_078a6dfd18, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_apps_desktop_src_client_welcome_tsx__ini_078a6dfd18:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_desktop_src_client_welcome_tsx__ini_078a6dfd18 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_apps_desktop_src_client_welcome_tsx_t2p__b380e98194.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_apps_desktop_src_client_welcome_tsx_t2p__2f3581ad35(state)
                    def clone():
                        return value_3()
                    return _Function(fn_apps_desktop_src_client_welcome_tsx_t2p__2f3581ad35, invoke, clone, state._function_code(fn_apps_desktop_src_client_welcome_tsx_t2p__2f3581ad35), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_apps_desktop_src_client_welcome_tsx_t2p__0fab11c8c8(state)
                    def clone():
                        return value_6()
                    return _Function(fn_apps_desktop_src_client_welcome_tsx_t2p__0fab11c8c8, invoke, clone, state._function_code(fn_apps_desktop_src_client_welcome_tsx_t2p__0fab11c8c8), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_2, value_5, value_8)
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
            _stmt_stack.append([])
            try:
                value_10 = state.global_apps_desktop_src_client_welcome_tsx_t2p__b380e98194.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_apps_desktop_src_client_welcome_tsx_t2p__ca902c01c6(state)
                    def clone():
                        return value_12()
                    return _Function(fn_apps_desktop_src_client_welcome_tsx_t2p__ca902c01c6, invoke, clone, state._function_code(fn_apps_desktop_src_client_welcome_tsx_t2p__ca902c01c6), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_apps_desktop_src_client_welcome_tsx_t2p__fb0e3b1b7d(state)
                    def clone():
                        return value_15()
                    return _Function(fn_apps_desktop_src_client_welcome_tsx_t2p__fb0e3b1b7d, invoke, clone, state._function_code(fn_apps_desktop_src_client_welcome_tsx_t2p__fb0e3b1b7d), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_11, value_14, value_17)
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

_linked_fn_apps_desktop_src_client_welcome_tsx_cont_fbf4c67f1b = False
def fn_apps_desktop_src_client_welcome_tsx_cont_fbf4c67f1b(state):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_cont_fbf4c67f1b"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_cont_fbf4c67f1b, unit_fa6768f26563
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_cont_fbf4c67f1b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_desktop_src_client_welcome_tsx_cont_fbf4c67f1b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("container")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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

_linked_fn_apps_desktop_src_client_welcome_tsx_root_8df9c4d9d2 = False
def fn_apps_desktop_src_client_welcome_tsx_root_8df9c4d9d2(state):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_root_8df9c4d9d2"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_root_8df9c4d9d2, unit_fa6768f26563
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_root_8df9c4d9d2:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_desktop_src_client_welcome_tsx_root_8df9c4d9d2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("root")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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

_linked_fn_apps_desktop_src_client_welcome_tsx_t2p__640acca75c = False
def fn_apps_desktop_src_client_welcome_tsx_t2p__640acca75c(state):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__640acca75c"
    global _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__640acca75c, unit_fa6768f26563
    if not _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__640acca75c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_desktop_src_client_welcome_tsx_t2p__640acca75c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l72910_24c1109796_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l72910_24c1109796_1)
                    value_4 = value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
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

def fn_apps_desktop_src_client_welcome_tsx__ini_54f0f471be(state) -> None:
    "Generated function: fn_apps_desktop_src_client_welcome_tsx__ini_54f0f471be"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_apps_desktop_src_client_welcome_tsx__ini_078a6dfd18(state)
                return value_1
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

def fn_apps_desktop_src_client_welcome_tsx_t2p__9abedf9520(state):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__9abedf9520"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_apps_desktop_src_client_welcome_tsx_cont_fbf4c67f1b(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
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

def fn_apps_desktop_src_client_welcome_tsx_t2p__f02481d259(state):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__f02481d259"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_apps_desktop_src_client_welcome_tsx_root_8df9c4d9d2(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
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

def fn_apps_desktop_src_client_welcome_tsx_t2p__bacfff6be0(state):
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__bacfff6be0"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_apps_desktop_src_client_welcome_tsx_t2p__640acca75c(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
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

def fn_apps_desktop_src_client_welcome_tsx_t2p__6deb105091(state) -> None:
    "Generated function: fn_apps_desktop_src_client_welcome_tsx_t2p__6deb105091"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_apps_desktop_src_client_welcome_tsx__ini_54f0f471be(state)
                return value_1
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
