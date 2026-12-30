# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_c889248f84 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_c889248f84(state, local_t2p_l72_8a8b358134_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_c889248f84"
    if not _by_value:
        local_t2p_l72_8a8b358134_0 = local_t2p_l72_8a8b358134_0._value if not local_t2p_l72_8a8b358134_0._state else local_t2p_l72_8a8b358134_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_c889248f84, unit_8bf36bae8f24, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_c889248f84:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_b as unit_8bf36bae8f24
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_c889248f84 = True
    try:
        value_2 = local_t2p_l72_8a8b358134_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIteration_562_c18f2f14eb(state, value_2, "attempt_2349", True)
        value_4 = local_t2p_l72_8a8b358134_0
        def value_5():
            def invoke(argument0):
                return unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_1_8d96abbb41(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_1_8d96abbb41, invoke, clone, state._function_code(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_1_8d96abbb41), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_call_25_7b5a8b5719 = False
def fn_vendor_loader_src_resolve_ts_t2p_call_25_7b5a8b5719(state, local_t2p_l86_e42fdd540d_0, local_t2p_l87_b8501ed3b0_1, local_t2p_l88_53a4f681e3_2, local_t2p_l89_8ab40717a2_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_call_25_7b5a8b5719"
    if not _by_value:
        local_t2p_l86_e42fdd540d_0 = local_t2p_l86_e42fdd540d_0._value if not local_t2p_l86_e42fdd540d_0._state else local_t2p_l86_e42fdd540d_0.get()
        local_t2p_l87_b8501ed3b0_1 = local_t2p_l87_b8501ed3b0_1._value if not local_t2p_l87_b8501ed3b0_1._state else local_t2p_l87_b8501ed3b0_1.get()
        local_t2p_l89_8ab40717a2_3 = local_t2p_l89_8ab40717a2_3._value if not local_t2p_l89_8ab40717a2_3._state else local_t2p_l89_8ab40717a2_3.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_call_25_7b5a8b5719, unit_5301c8d9a58b
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_call_25_7b5a8b5719:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_c as unit_5301c8d9a58b
        _linked_fn_vendor_loader_src_resolve_ts_t2p_call_25_7b5a8b5719 = True
    try:
        value_5 = local_t2p_l89_8ab40717a2_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l86_e42fdd540d_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l87_b8501ed3b0_1
        value_10 = _Cell(value_9)
        value_11 = unit_5301c8d9a58b.fn_vendor_loader_src_resolve_ts_t2p_fn_2598_fb4f2a6c13(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_9c11bc1df4 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_9c11bc1df4(state, local_t2p_l125_dfc203f750_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_9c11bc1df4"
    if not _by_value:
        local_t2p_l125_dfc203f750_0 = local_t2p_l125_dfc203f750_0._value if not local_t2p_l125_dfc203f750_0._state else local_t2p_l125_dfc203f750_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_9c11bc1df4, unit_a28d0c353178, unit_c6d0a8d45985, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_9c11bc1df4:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_f as unit_c6d0a8d45985
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_9c11bc1df4 = True
    try:
        value_2 = local_t2p_l125_dfc203f750_0
        value_3 = 0.0
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_3,))
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l125_dfc203f750_0
        def value_7():
            def invoke(argument0):
                return unit_c6d0a8d45985.fn_vendor_loader_src_resolve_ts_t2p_async_1_bb101bd07c(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_c6d0a8d45985.fn_vendor_loader_src_resolve_ts_t2p_async_1_bb101bd07c, invoke, clone, state._function_code(unit_c6d0a8d45985.fn_vendor_loader_src_resolve_ts_t2p_async_1_bb101bd07c), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_c221e57324 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_c221e57324(state, local_t2p_l219_02df5149c4_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_c221e57324"
    if not _by_value:
        local_t2p_l219_02df5149c4_0 = local_t2p_l219_02df5149c4_0._value if not local_t2p_l219_02df5149c4_0._state else local_t2p_l219_02df5149c4_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_c221e57324, unit_09df672743ae, unit_a28d0c353178, unit_c6d0a8d45985
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_c221e57324:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_d as unit_09df672743ae
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_f as unit_c6d0a8d45985
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_c221e57324 = True
    try:
        value_2 = local_t2p_l219_02df5149c4_0
        def value_3():
            def invoke(argument0):
                return unit_c6d0a8d45985.fn_vendor_loader_src_resolve_ts_t2p_async_2_9095ffd499(state, _Cell(argument0))
            def clone():
                return value_3()
            return _Function(unit_c6d0a8d45985.fn_vendor_loader_src_resolve_ts_t2p_async_2_9095ffd499, invoke, clone, state._function_code(unit_c6d0a8d45985.fn_vendor_loader_src_resolve_ts_t2p_async_2_9095ffd499), (state, ))
        value_4 = value_3()
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_20221___53d7919f0e(state, value_2, value_4, True)
        value_6 = local_t2p_l219_02df5149c4_0
        def value_7():
            def invoke(argument0):
                return unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_2_5c332f0611(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_2_5c332f0611, invoke, clone, state._function_code(unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_2_5c332f0611), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_13f7adc542 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_13f7adc542(state, local_t2p_l226_6c9e9c148d_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_13f7adc542"
    if not _by_value:
        local_t2p_l226_6c9e9c148d_0 = local_t2p_l226_6c9e9c148d_0._value if not local_t2p_l226_6c9e9c148d_0._state else local_t2p_l226_6c9e9c148d_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_13f7adc542, unit_7dcb9486d749, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_13f7adc542:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_0 as unit_7dcb9486d749
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_13f7adc542 = True
    try:
        value_2 = local_t2p_l226_6c9e9c148d_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_2, "dir_2794", "dir", False, True)
        value_4 = local_t2p_l226_6c9e9c148d_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_4, "helperUrl_3136", "helperUrl", False, True)
        value_6 = local_t2p_l226_6c9e9c148d_0
        def value_7():
            def invoke(argument0):
                return unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_2_dad4373882(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_2_dad4373882, invoke, clone, state._function_code(unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_2_dad4373882), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_be8c6678e2 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_3_be8c6678e2(state, local_t2p_l255_f3b5395029_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_3_be8c6678e2"
    if not _by_value:
        local_t2p_l255_f3b5395029_0 = local_t2p_l255_f3b5395029_0._value if not local_t2p_l255_f3b5395029_0._state else local_t2p_l255_f3b5395029_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_be8c6678e2, unit_46acd96066bc, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_be8c6678e2:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_9 as unit_46acd96066bc
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_be8c6678e2 = True
    try:
        value_2 = local_t2p_l255_f3b5395029_0
        value_3 = local_t2p_l255_f3b5395029_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "@t2:async:3604:3631:parameterInput", True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l255_f3b5395029_0
        def value_7():
            def invoke(argument0):
                return unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_3_e5f3430c74(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_3_e5f3430c74, invoke, clone, state._function_code(unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_3_e5f3430c74), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts__initializa_3e147b1417 = False
def fn_vendor_loader_src_resolve_ts__initializa_3e147b1417(state) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts__initializa_3e147b1417"
    global _linked_fn_vendor_loader_src_resolve_ts__initializa_3e147b1417, unit_1353e05fb7b6, unit_18fc1bd940ca, unit_5f1acd6a945c, unit_c6d0a8d45985, unit_d8d0bbb06088, unit_fa6768f26563, unit_fabee925a72d
    if not _linked_fn_vendor_loader_src_resolve_ts__initializa_3e147b1417:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_e as unit_1353e05fb7b6
        from harness._translated.units.vendor.loader.src import resolve_f377b9ae8f as unit_18fc1bd940ca
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_f as unit_c6d0a8d45985
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_7 as unit_fabee925a72d
        _linked_fn_vendor_loader_src_resolve_ts__initializa_3e147b1417 = True
    try:
        value_1 = state.global_vendor_loader_src_resolve_ts_t2p_module__b8311084c8
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_fabee925a72d.fn_vendor_loader_src_resolve_ts_t2p_module__55278d54d9(state)
            def clone():
                return value_2()
            return _Function(unit_fabee925a72d.fn_vendor_loader_src_resolve_ts_t2p_module__55278d54d9, invoke, clone, state._function_code(unit_fabee925a72d.fn_vendor_loader_src_resolve_ts_t2p_module__55278d54d9), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return unit_c6d0a8d45985.fn_vendor_loader_src_resolve_ts_t2p_module__3d2e714c3c(state)
            def clone():
                return value_4()
            return _Function(unit_c6d0a8d45985.fn_vendor_loader_src_resolve_ts_t2p_module__3d2e714c3c, invoke, clone, state._function_code(unit_c6d0a8d45985.fn_vendor_loader_src_resolve_ts_t2p_module__3d2e714c3c), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_vendor_loader_src_resolve_ts_t2p_module__b8311084c8
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return unit_1353e05fb7b6.fn_vendor_loader_src_resolve_ts_t2p_module__5afd178ca5(state)
            def clone():
                return value_8()
            return _Function(unit_1353e05fb7b6.fn_vendor_loader_src_resolve_ts_t2p_module__5afd178ca5, invoke, clone, state._function_code(unit_1353e05fb7b6.fn_vendor_loader_src_resolve_ts_t2p_module__5afd178ca5), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return unit_fabee925a72d.fn_vendor_loader_src_resolve_ts_t2p_module__cd2dd1c726(state)
            def clone():
                return value_10()
            return _Function(unit_fabee925a72d.fn_vendor_loader_src_resolve_ts_t2p_module__cd2dd1c726, invoke, clone, state._function_code(unit_fabee925a72d.fn_vendor_loader_src_resolve_ts_t2p_module__cd2dd1c726), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_vendor_loader_src_resolve_ts_t2p_module__b8311084c8
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "vendor/loader/src/resolve.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_module__25990eeb03 = False
def fn_vendor_loader_src_resolve_ts_t2p_module__25990eeb03(state):
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_module__25990eeb03"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_module__25990eeb03, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_module__25990eeb03:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_resolve_ts_t2p_module__25990eeb03 = True
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value
