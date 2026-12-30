# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_platform_ts_t2p__2d9dabc37a = False
def fn_packages_client_web_src_platform_ts_t2p__2d9dabc37a(state) -> None:
    "Generated function: fn_packages_client_web_src_platform_ts_t2p__2d9dabc37a"
    global _linked_fn_packages_client_web_src_platform_ts_t2p__2d9dabc37a, unit_73e301235121, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_platform_ts_t2p__2d9dabc37a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_platform_ts_t2p__2d9dabc37a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_web_src_platform_ts_PLAT_ce1c69a325.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                with _roots.heap.scope_context:
                    try:
                        value_3 = "react"
                        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3,))
                        value_5 = _Cell(value_4)
                        value_6 = "react/jsx-runtime"
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
                        value_8 = _Cell(value_7)
                        value_9 = "react-dom"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        value_11 = _Cell(value_10)
                        value_12 = "react-dom/client"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        value_14 = _Cell(value_13)
                        value_15 = "@deepseek-ai/cordis"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        value_17 = _Cell(value_16)
                        value_18 = "cordis"
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                        value_20 = _Cell(value_19)
                        value_21 = "zod"
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                        value_23 = _Cell(value_22)
                        value_24 = "@tanstack/react-virtual"
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                        value_26 = _Cell(value_25)
                        value_27 = "@deepseek-ai/dsh-client-store"
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                        value_29 = _Cell(value_28)
                        value_30 = "@deepseek-ai/dsh-client-ui-slots"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                        value_32 = _Cell(value_31)
                        value_33 = "@deepseek-ai/dsh-client-ui-primitives"
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                        value_35 = _Cell(value_34)
                        value_36 = "@deepseek-ai/dsh-client-ui-dockkit"
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                        value_38 = _Cell(value_37)
                        value_39 = _Vector([value_5, value_8, value_11, value_14, value_17, value_20, value_23, value_26, value_29, value_32, value_35, value_38], 12)
                        local_t2p_l1_135d58562b_39 = _roots.bind(_Cell(value_39))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = _roots.keep(local_t2p_l1_135d58562b_39)
                    value_42 = value_41
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_45)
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
                value_47 = state.global_packages_client_web_src_platform_ts_STAT_b6aac517fb.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = "__$dsh_client_module_manifest"
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_48, value_51)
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
                value_53 = state.global_packages_client_web_src_platform_ts_PREL_f9b5fb20de.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                with _roots.heap.scope_context:
                    try:
                        value_55 = _Vector([], 0)
                        local_t2p_l2_2f5406a576_55 = _roots.bind(_Cell(value_55))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_57 = _roots.keep(local_t2p_l2_2f5406a576_55)
                    value_58 = value_57
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_54, value_61)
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

def fn_packages_client_web_src_platform_ts_t2p__87105e9e1c(state):
    "Generated function: fn_packages_client_web_src_platform_ts_t2p__87105e9e1c"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l3_4724bf89c3_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l3_4724bf89c3_1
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

_linked_fn_packages_client_web_src_platform_ts_t2p__3fb0c719d2 = False
def fn_packages_client_web_src_platform_ts_t2p__3fb0c719d2(state) -> None:
    "Generated function: fn_packages_client_web_src_platform_ts_t2p__3fb0c719d2"
    global _linked_fn_packages_client_web_src_platform_ts_t2p__3fb0c719d2, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_platform_ts_t2p__3fb0c719d2:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_platform_ts_t2p__3fb0c719d2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7.get()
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
                value_4 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7.get()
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
                value_7 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7.get()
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

_linked_fn_packages_client_web_src_platform_ts_t2p__ac0874b723 = False
def fn_packages_client_web_src_platform_ts_t2p__ac0874b723(state):
    "Generated function: fn_packages_client_web_src_platform_ts_t2p__ac0874b723"
    global _linked_fn_packages_client_web_src_platform_ts_t2p__ac0874b723, unit_5f1acd6a945c
    if not _linked_fn_packages_client_web_src_platform_ts_t2p__ac0874b723:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_packages_client_web_src_platform_ts_t2p__ac0874b723 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("PLATFORM_MODULES")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("PLATFORM_MODULES_765")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn_packages_client_web_src_platform_ts_t2p__b023525055(state)
                    def clone():
                        return value_5()
                    return _Function(fn_packages_client_web_src_platform_ts_t2p__b023525055, invoke, clone, state._function_code(fn_packages_client_web_src_platform_ts_t2p__b023525055), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("STATIC_MODULE_MANIFEST_EXPORT")
                _stmt_stack[-1].append(value_10)
                value_11 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("STATIC_MODULE_MANIFEST_EXPORT_1354")
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke():
                        return fn_packages_client_web_src_platform_ts_t2p__2969ebce92(state)
                    def clone():
                        return value_14()
                    return _Function(fn_packages_client_web_src_platform_ts_t2p__2969ebce92, invoke, clone, state._function_code(fn_packages_client_web_src_platform_ts_t2p__2969ebce92), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_10, value_12, value_13, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("PRELOADED_CLIENT_EXTERNALS")
                _stmt_stack[-1].append(value_19)
                value_20 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("PRELOADED_CLIENT_EXTERNALS_1525")
                _stmt_stack[-1].append(value_22)
                def value_23():
                    def invoke():
                        return fn_packages_client_web_src_platform_ts_t2p__da11d54b48(state)
                    def clone():
                        return value_23()
                    return _Function(fn_packages_client_web_src_platform_ts_t2p__da11d54b48, invoke, clone, state._function_code(fn_packages_client_web_src_platform_ts_t2p__da11d54b48), (state, ))
                value_24 = _roots.keep(value_23())
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_19, value_21, value_22, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _roots.keep(_Vector([value_9, value_18, value_27], 3))
                local_t2p_l4_683efe3e44_28 = _roots.bind(_Cell(value_28))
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
                value_30 = local_t2p_l4_683efe3e44_28
                _roots.operands[0].append(value_30)
                return value_30
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_web_src_platform_ts_t2p__4dc719b259(state):
    "Generated function: fn_packages_client_web_src_platform_ts_t2p__4dc719b259"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l5_b0cb50bf84_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l5_b0cb50bf84_1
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

def fn_packages_client_web_src_platform_ts_t2p__3218333f19(state):
    "Generated function: fn_packages_client_web_src_platform_ts_t2p__3218333f19"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_packages_client_web_src_platform_ts_t2p__b023525055(state):
    "Generated function: fn_packages_client_web_src_platform_ts_t2p__b023525055"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_web_src_platform_ts_PLAT_ce1c69a325.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_packages_client_web_src_platform_ts_t2p__2969ebce92(state):
    "Generated function: fn_packages_client_web_src_platform_ts_t2p__2969ebce92"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_web_src_platform_ts_STAT_b6aac517fb.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_packages_client_web_src_platform_ts_t2p__da11d54b48(state):
    "Generated function: fn_packages_client_web_src_platform_ts_t2p__da11d54b48"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_web_src_platform_ts_PREL_f9b5fb20de.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_web_src_platform_ts__ini_a5a8a71e3d = False
def fn_packages_client_web_src_platform_ts__ini_a5a8a71e3d(state) -> None:
    "Generated function: fn_packages_client_web_src_platform_ts__ini_a5a8a71e3d"
    global _linked_fn_packages_client_web_src_platform_ts__ini_a5a8a71e3d, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_platform_ts__ini_a5a8a71e3d:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_platform_ts__ini_a5a8a71e3d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_packages_client_web_src_platform_ts_t2p__87105e9e1c(state)
                    def clone():
                        return value_3()
                    return _Function(fn_packages_client_web_src_platform_ts_t2p__87105e9e1c, invoke, clone, state._function_code(fn_packages_client_web_src_platform_ts_t2p__87105e9e1c), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_packages_client_web_src_platform_ts_t2p__2d9dabc37a(state)
                    def clone():
                        return value_6()
                    return _Function(fn_packages_client_web_src_platform_ts_t2p__2d9dabc37a, invoke, clone, state._function_code(fn_packages_client_web_src_platform_ts_t2p__2d9dabc37a), (state, ))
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
                value_10 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_packages_client_web_src_platform_ts_t2p__ac0874b723(state)
                    def clone():
                        return value_12()
                    return _Function(fn_packages_client_web_src_platform_ts_t2p__ac0874b723, invoke, clone, state._function_code(fn_packages_client_web_src_platform_ts_t2p__ac0874b723), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_packages_client_web_src_platform_ts_t2p__4dc719b259(state)
                    def clone():
                        return value_15()
                    return _Function(fn_packages_client_web_src_platform_ts_t2p__4dc719b259, invoke, clone, state._function_code(fn_packages_client_web_src_platform_ts_t2p__4dc719b259), (state, ))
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
            _stmt_stack.append([])
            try:
                value_19 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("packages/client/web/src/platform.ts")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_20, value_21)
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

_linked_fn_packages_client_web_src_platform_ts_PLAT_e52f8948de = False
def fn_packages_client_web_src_platform_ts_PLAT_e52f8948de(state):
    "Generated function: fn_packages_client_web_src_platform_ts_PLAT_e52f8948de"
    global _linked_fn_packages_client_web_src_platform_ts_PLAT_e52f8948de, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_platform_ts_PLAT_e52f8948de:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_platform_ts_PLAT_e52f8948de = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("PLATFORM_MODULES")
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

_linked_fn_packages_client_web_src_platform_ts_STAT_4fe2f41f37 = False
def fn_packages_client_web_src_platform_ts_STAT_4fe2f41f37(state):
    "Generated function: fn_packages_client_web_src_platform_ts_STAT_4fe2f41f37"
    global _linked_fn_packages_client_web_src_platform_ts_STAT_4fe2f41f37, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_platform_ts_STAT_4fe2f41f37:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_platform_ts_STAT_4fe2f41f37 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("STATIC_MODULE_MANIFEST_EXPORT")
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

_linked_fn_packages_client_web_src_platform_ts_PREL_6979f522af = False
def fn_packages_client_web_src_platform_ts_PREL_6979f522af(state):
    "Generated function: fn_packages_client_web_src_platform_ts_PREL_6979f522af"
    global _linked_fn_packages_client_web_src_platform_ts_PREL_6979f522af, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_platform_ts_PREL_6979f522af:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_platform_ts_PREL_6979f522af = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("PRELOADED_CLIENT_EXTERNALS")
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

_linked_fn_packages_client_web_src_platform_ts_t2p__48ad138162 = False
def fn_packages_client_web_src_platform_ts_t2p__48ad138162(state):
    "Generated function: fn_packages_client_web_src_platform_ts_t2p__48ad138162"
    global _linked_fn_packages_client_web_src_platform_ts_t2p__48ad138162, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_platform_ts_t2p__48ad138162:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_platform_ts_t2p__48ad138162 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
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

def fn_packages_client_web_src_platform_ts__ini_f39e570753(state) -> None:
    "Generated function: fn_packages_client_web_src_platform_ts__ini_f39e570753"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_web_src_platform_ts__ini_a5a8a71e3d(state)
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
