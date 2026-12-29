# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_resolve_ts_t2p_module__84ccbdea92 = False
def fn_vendor_loader_src_resolve_ts_t2p_module__84ccbdea92(state):
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_module__84ccbdea92"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_module__84ccbdea92, unit_8cf71d0a5c1d
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_module__84ccbdea92:
        from harness._translated.units.compiler import vite_external_9aeb8d59b4d483ca6298e9a450fbf37dfd2b4c63990135ab1d040d76314087ec_b397ea5dd3 as unit_8cf71d0a5c1d
        _linked_fn_vendor_loader_src_resolve_ts_t2p_module__84ccbdea92 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_______harness_draftmap_5fe3743e_20261227_9084d1a4bf.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_0641c4f43a = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_0641c4f43a(state, local_t2p_l68_7c1e8a52bd_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_0641c4f43a"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_0641c4f43a, unit_6bc072ded3e4, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_0641c4f43a:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_2 as unit_6bc072ded3e4
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_0641c4f43a = True
    with state._heap.frame(state, (local_t2p_l68_7c1e8a52bd_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l68_7c1e8a52bd_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = True
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_4,))
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_6)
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
                value_8 = local_t2p_l68_7c1e8a52bd_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke(argument0):
                        return unit_6bc072ded3e4.fn_vendor_loader_src_resolve_ts_t2p_async_1_4c2925b99b(state, _Cell(argument0))
                    def clone():
                        return value_10()
                    return _Function(unit_6bc072ded3e4.fn_vendor_loader_src_resolve_ts_t2p_async_1_4c2925b99b, invoke, clone, state._function_code(unit_6bc072ded3e4.fn_vendor_loader_src_resolve_ts_t2p_async_1_4c2925b99b), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_12)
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_23148989f3 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_23148989f3(state, local_t2p_l106_ce297db04e_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_23148989f3"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_23148989f3, unit_18fc1bd940ca, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_bc0d81d1db26, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_23148989f3:
        from harness._translated.units.vendor.loader.src import resolve_f377b9ae8f as unit_18fc1bd940ca
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_4 as unit_bc0d81d1db26
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_23148989f3 = True
    with state._heap.frame(state, (local_t2p_l106_ce297db04e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l106_ce297db04e_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l106_ce297db04e_0.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell("attempt_2349")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = state.global_vendor_loader_src_resolve_ts_RENAME_RETR_5b984a2e08.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("RENAME_RETRIES")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("Ge")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRelational_367211____fb2c8eb75e(state, value_8, value_13, value_14)
                        value_16 = value_15
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l107_4e12ac27c8_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l107_4e12ac27c8_17)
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
                    value_19 = local_t2p_l107_4e12ac27c8_17
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_20)
                    if value_21:
                        value_23 = local_t2p_l107_4e12ac27c8_17
                        value_22 = value_23
                    else:
                        value_24 = _Cell("vendor_loader_src_resolve_ts:1145")
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("isTransientRenameError")
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(1.0)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("")
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(True)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(True)
                        _stmt_stack[-1].append(value_29)
                        def value_30():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_bc0d81d1db26.fn_vendor_loader_src_resolve_ts_t2p_call_ve_773a9d22f4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_30()
                            return _Function(unit_bc0d81d1db26.fn_vendor_loader_src_resolve_ts_t2p_call_ve_773a9d22f4, invoke, clone, state._function_code(unit_bc0d81d1db26.fn_vendor_loader_src_resolve_ts_t2p_call_ve_773a9d22f4), (state, ))
                        value_31 = _roots.keep(value_30())
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_24, value_25, value_26, value_27, value_28, value_29, value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_37 = local_t2p_l106_ce297db04e_0.get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell("error_2459")
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_38, value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _roots.keep(_Vector([value_41], 1))
                                local_t2p_l108_d9cd7b3475_42 = _roots.bind(_Cell(value_42))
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
                            value_44 = _roots.keep(local_t2p_l108_d9cd7b3475_42)
                            value_45 = value_44
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell("isTransientRenameError")
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(True)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_34, value_36, value_46, value_47, value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_50)
                        value_52 = not (value_51)
                        value_53 = value_52
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_53,))
                        _stmt_stack[-1].append(value_54)
                        value_22 = value_54
                    value_55 = _roots.keep(value_22)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_56)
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
                value_58 = local_t2p_l106_ce297db04e_0.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                def value_60():
                    def invoke(argument0):
                        return unit_bc0d81d1db26.fn_vendor_loader_src_resolve_ts_t2p_async_1_d04d676bc7(state, _Cell(argument0))
                    def clone():
                        return value_60()
                    return _Function(unit_bc0d81d1db26.fn_vendor_loader_src_resolve_ts_t2p_async_1_d04d676bc7, invoke, clone, state._function_code(unit_bc0d81d1db26.fn_vendor_loader_src_resolve_ts_t2p_async_1_d04d676bc7), (state, ))
                value_61 = _roots.keep(value_60())
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_59, value_62)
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_d4365568ed = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_d4365568ed(state, local_t2p_l119_ee62bc8e3f_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_d4365568ed"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_d4365568ed, unit_09df672743ae, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_d4365568ed:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_d as unit_09df672743ae
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_d4365568ed = True
    with state._heap.frame(state, (local_t2p_l119_ee62bc8e3f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l119_ee62bc8e3f_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_1_56862676ed(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_1_56862676ed, invoke, clone, state._function_code(unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_1_56862676ed), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_6)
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_c8b9f7a1ef = False
def fn_vendor_loader_src_resolve_ts_t2p_async_3_c8b9f7a1ef(state, local_t2p_l245_2dbae27358_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_3_c8b9f7a1ef"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_c8b9f7a1ef, unit_6bc072ded3e4, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_c8b9f7a1ef:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_2 as unit_6bc072ded3e4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_c8b9f7a1ef = True
    with state._heap.frame(state, (local_t2p_l245_2dbae27358_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l245_2dbae27358_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l245_2dbae27358_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("scope_3643")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_8)
                value_10 = not (value_9)
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_13)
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
                value_15 = local_t2p_l245_2dbae27358_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke(argument0):
                        return unit_6bc072ded3e4.fn_vendor_loader_src_resolve_ts_t2p_async_3_c357e23b6e(state, _Cell(argument0))
                    def clone():
                        return value_17()
                    return _Function(unit_6bc072ded3e4.fn_vendor_loader_src_resolve_ts_t2p_async_3_c357e23b6e, invoke, clone, state._function_code(unit_6bc072ded3e4.fn_vendor_loader_src_resolve_ts_t2p_async_3_c357e23b6e), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_16, value_19)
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
