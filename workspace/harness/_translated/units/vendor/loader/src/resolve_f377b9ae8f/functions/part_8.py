# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_0641c4f43a = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_0641c4f43a(state, local_t2p_l68_7c1e8a52bd_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_0641c4f43a"
    if not _by_value:
        local_t2p_l68_7c1e8a52bd_0 = local_t2p_l68_7c1e8a52bd_0._value if not local_t2p_l68_7c1e8a52bd_0._state else local_t2p_l68_7c1e8a52bd_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_0641c4f43a, unit_6bc072ded3e4, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_0641c4f43a:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_2 as unit_6bc072ded3e4
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_0641c4f43a = True
    try:
        value_2 = local_t2p_l68_7c1e8a52bd_0
        value_3 = True
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_3,))
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l68_7c1e8a52bd_0
        def value_7():
            def invoke(argument0):
                return unit_6bc072ded3e4.fn_vendor_loader_src_resolve_ts_t2p_async_1_4c2925b99b(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_6bc072ded3e4.fn_vendor_loader_src_resolve_ts_t2p_async_1_4c2925b99b, invoke, clone, state._function_code(unit_6bc072ded3e4.fn_vendor_loader_src_resolve_ts_t2p_async_1_4c2925b99b), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_23148989f3 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_23148989f3(state, local_t2p_l106_ce297db04e_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_23148989f3"
    if not _by_value:
        local_t2p_l106_ce297db04e_0 = local_t2p_l106_ce297db04e_0._value if not local_t2p_l106_ce297db04e_0._state else local_t2p_l106_ce297db04e_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_23148989f3, unit_18fc1bd940ca, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_bc0d81d1db26, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_23148989f3:
        from harness._translated.units.vendor.loader.src import resolve_f377b9ae8f as unit_18fc1bd940ca
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_4 as unit_bc0d81d1db26
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_23148989f3 = True
    try:
        value_2 = local_t2p_l106_ce297db04e_0
        value_3 = local_t2p_l106_ce297db04e_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "attempt_2349", True)
        value_5 = state.global_vendor_loader_src_resolve_ts_RENAME_RETR_5b984a2e08
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_5, "RENAME_RETRIES", True)
        value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_4, value_6, "Ge", True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        local_t2p_l107_4e12ac27c8_9 = value_9
        value_11 = local_t2p_l107_4e12ac27c8_9
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
        if value_12:
            value_14 = local_t2p_l107_4e12ac27c8_9
            value_13 = value_14
        else:
            def value_15():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_bc0d81d1db26.fn_vendor_loader_src_resolve_ts_t2p_call_ve_773a9d22f4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_15()
                return _Function(unit_bc0d81d1db26.fn_vendor_loader_src_resolve_ts_t2p_call_ve_773a9d22f4, invoke, clone, state._function_code(unit_bc0d81d1db26.fn_vendor_loader_src_resolve_ts_t2p_call_ve_773a9d22f4), (state, ))
            value_16 = value_15()
            value_17 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_loader_src_resolve_ts:1145", "isTransientRenameError", 1.0, "", True, True, value_16, True)
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_19 = local_t2p_l106_ce297db04e_0
            value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_19, "error_2459", True)
            value_21 = _Cell(value_20)
            value_22 = _Vector([value_21], 1)
            local_t2p_l108_d9cd7b3475_22 = _Cell(value_22)
            value_24 = local_t2p_l108_d9cd7b3475_22
            value_25 = value_24
            value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_17, value_18, value_25, "isTransientRenameError", True, True)
            value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
            value_28 = not (value_27)
            value_29 = value_28
            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
            value_13 = value_30
        value_31 = value_13
        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_31, True)
        value_33 = local_t2p_l106_ce297db04e_0
        def value_34():
            def invoke(argument0):
                return unit_bc0d81d1db26.fn_vendor_loader_src_resolve_ts_t2p_async_1_d04d676bc7(state, _Cell(argument0))
            def clone():
                return value_34()
            return _Function(unit_bc0d81d1db26.fn_vendor_loader_src_resolve_ts_t2p_async_1_d04d676bc7, invoke, clone, state._function_code(unit_bc0d81d1db26.fn_vendor_loader_src_resolve_ts_t2p_async_1_d04d676bc7), (state, ))
        value_35 = value_34()
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_33, value_35, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_d4365568ed = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_d4365568ed(state, local_t2p_l119_ee62bc8e3f_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_d4365568ed"
    if not _by_value:
        local_t2p_l119_ee62bc8e3f_0 = local_t2p_l119_ee62bc8e3f_0._value if not local_t2p_l119_ee62bc8e3f_0._state else local_t2p_l119_ee62bc8e3f_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_d4365568ed, unit_09df672743ae, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_d4365568ed:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_d as unit_09df672743ae
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_d4365568ed = True
    try:
        value_2 = local_t2p_l119_ee62bc8e3f_0
        def value_3():
            def invoke(argument0):
                return unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_1_56862676ed(state, _Cell(argument0))
            def clone():
                return value_3()
            return _Function(unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_1_56862676ed, invoke, clone, state._function_code(unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_1_56862676ed), (state, ))
        value_4 = value_3()
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_2, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_c8b9f7a1ef = False
def fn_vendor_loader_src_resolve_ts_t2p_async_3_c8b9f7a1ef(state, local_t2p_l245_2dbae27358_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_3_c8b9f7a1ef"
    if not _by_value:
        local_t2p_l245_2dbae27358_0 = local_t2p_l245_2dbae27358_0._value if not local_t2p_l245_2dbae27358_0._state else local_t2p_l245_2dbae27358_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_c8b9f7a1ef, unit_6bc072ded3e4, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_c8b9f7a1ef:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_2 as unit_6bc072ded3e4
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_c8b9f7a1ef = True
    try:
        value_2 = local_t2p_l245_2dbae27358_0
        value_3 = local_t2p_l245_2dbae27358_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "scope_3643", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        value_6 = not (value_5)
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_7,))
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_8, True)
        value_10 = local_t2p_l245_2dbae27358_0
        def value_11():
            def invoke(argument0):
                return unit_6bc072ded3e4.fn_vendor_loader_src_resolve_ts_t2p_async_3_c357e23b6e(state, _Cell(argument0))
            def clone():
                return value_11()
            return _Function(unit_6bc072ded3e4.fn_vendor_loader_src_resolve_ts_t2p_async_3_c357e23b6e, invoke, clone, state._function_code(unit_6bc072ded3e4.fn_vendor_loader_src_resolve_ts_t2p_async_3_c357e23b6e), (state, ))
        value_12 = value_11()
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_12, True)
        return None
    except _Return as returned:
        return returned.value
