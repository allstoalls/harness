# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_events_ts_t2p_module_d_15b9653fcf = False
def fn_vendor_cordis_src_events_ts_t2p_module_d_15b9653fcf(state):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_module_d_15b9653fcf"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_module_d_15b9653fcf, unit_5b13a77dc822, unit_5eff9a3dc39c, unit_adc6ddd27694, unit_b9f644c79035
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_module_d_15b9653fcf:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from harness._translated.units.vendor.cordis.src import context_e0bdbf8e4b as unit_b9f644c79035
        _linked_fn_vendor_cordis_src_events_ts_t2p_module_d_15b9653fcf = True
    try:
        value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = _Cell(value_5)
        value_7 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_2, value_4, value_6, value_8], 4)
        local_t2p_l13_7c5e0b83ce_9 = _Cell(value_9)
        value_11 = local_t2p_l13_7c5e0b83ce_9
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_module_i_1e64d0a085 = False
def fn_vendor_cordis_src_events_ts_t2p_module_i_1e64d0a085(state):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_module_i_1e64d0a085"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_module_i_1e64d0a085, unit_0dd3dce74113, unit_2ae09099f07c, unit_3ab0ee1a2b48, unit_5f1acd6a945c, unit_b0415463b923
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_module_i_1e64d0a085:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_6 as unit_0dd3dce74113
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_4 as unit_2ae09099f07c
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_b as unit_3ab0ee1a2b48
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_1 as unit_b0415463b923
        _linked_fn_vendor_cordis_src_events_ts_t2p_module_i_1e64d0a085 = True
    try:
        def value_1():
            def invoke():
                return unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_module_r_dd1664d68e(state)
            def clone():
                return value_1()
            return _Function(unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_module_r_dd1664d68e, invoke, clone, state._function_code(unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_module_r_dd1664d68e), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "defineProperty", "@deepseek-ai/cosmokit", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_module_r_dd1664d68e(state)
            def clone():
                return value_5()
            return _Function(unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_module_r_dd1664d68e, invoke, clone, state._function_code(unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_module_r_dd1664d68e), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "isNullable", "@deepseek-ai/cosmokit", value_6, True)
        value_8 = _Cell(value_7)
        def value_9():
            def invoke():
                return unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_module_r_d3d60843b4(state)
            def clone():
                return value_9()
            return _Function(unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_module_r_d3d60843b4, invoke, clone, state._function_code(unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_module_r_d3d60843b4), (state, ))
        value_10 = value_9()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "Context", "./context.ts", value_10, True)
        value_12 = _Cell(value_11)
        def value_13():
            def invoke():
                return unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_module_r_76c319ddd4(state)
            def clone():
                return value_13()
            return _Function(unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_module_r_76c319ddd4, invoke, clone, state._function_code(unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_module_r_76c319ddd4), (state, ))
        value_14 = value_13()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "resolveConfig", "./fiber.ts", value_14, True)
        value_16 = _Cell(value_15)
        def value_17():
            def invoke():
                return unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715(state)
            def clone():
                return value_17()
            return _Function(unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715, invoke, clone, state._function_code(unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "DisposableList", "./utils.ts", value_18, True)
        value_20 = _Cell(value_19)
        def value_21():
            def invoke():
                return unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715(state)
            def clone():
                return value_21()
            return _Function(unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715, invoke, clone, state._function_code(unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715), (state, ))
        value_22 = value_21()
        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "isObject", "./utils.ts", value_22, True)
        value_24 = _Cell(value_23)
        def value_25():
            def invoke():
                return unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715(state)
            def clone():
                return value_25()
            return _Function(unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715, invoke, clone, state._function_code(unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715), (state, ))
        value_26 = value_25()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "symbols", "./utils.ts", value_26, True)
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_4, value_8, value_12, value_16, value_20, value_24, value_28], 7)
        local_t2p_l15_c11a0aeb31_29 = _Cell(value_29)
        value_31 = local_t2p_l15_c11a0aeb31_29
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_94_f66b800578 = False
def fn_vendor_cordis_src_events_ts_t2p_async_94_f66b800578(state, local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_94_f66b800578"
    if not _by_value:
        local_t2p_l140_e536a2cffc_1 = local_t2p_l140_e536a2cffc_1._value if not local_t2p_l140_e536a2cffc_1._state else local_t2p_l140_e536a2cffc_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_f66b800578, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_f66b800578:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_f66b800578 = True
    try:
        value_3 = local_t2p_l140_e536a2cffc_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_e814fc0734 = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_e814fc0734(state, local_t2p_l352_a99d0414e6_0, local_t2p_l353_e7ab0aad91_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_e814fc0734"
    if not _by_value:
        local_t2p_l352_a99d0414e6_0 = local_t2p_l352_a99d0414e6_0._value if not local_t2p_l352_a99d0414e6_0._state else local_t2p_l352_a99d0414e6_0.get()
        local_t2p_l353_e7ab0aad91_1 = local_t2p_l353_e7ab0aad91_1._value if not local_t2p_l353_e7ab0aad91_1._state else local_t2p_l353_e7ab0aad91_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_e814fc0734, unit_340e9d87ecfb, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_e814fc0734:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_a as unit_340e9d87ecfb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_e814fc0734 = True
    try:
        value_3 = local_t2p_l353_e7ab0aad91_1
        value_4 = local_t2p_l353_e7ab0aad91_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "result_11183", value_5, True)
        value_7 = local_t2p_l353_e7ab0aad91_1
        value_8 = local_t2p_l352_a99d0414e6_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_340e9d87ecfb.fn_vendor_cordis_src_events_ts_t2p_async_11_0b8dd4ee0e(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_340e9d87ecfb.fn_vendor_cordis_src_events_ts_t2p_async_11_0b8dd4ee0e, invoke, clone, state._function_code(unit_340e9d87ecfb.fn_vendor_cordis_src_events_ts_t2p_async_11_0b8dd4ee0e), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_1888fbeb1c = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_1888fbeb1c(state, local_t2p_l364_986e6144f4_0, local_t2p_l365_dc11485d25_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_1888fbeb1c"
    if not _by_value:
        local_t2p_l364_986e6144f4_0 = local_t2p_l364_986e6144f4_0._value if not local_t2p_l364_986e6144f4_0._state else local_t2p_l364_986e6144f4_0.get()
        local_t2p_l365_dc11485d25_1 = local_t2p_l365_dc11485d25_1._value if not local_t2p_l365_dc11485d25_1._state else local_t2p_l365_dc11485d25_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_1888fbeb1c, unit_340e9d87ecfb, unit_a28d0c353178, unit_a3f5c78ce292, unit_b23a9ebe5ff3
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_1888fbeb1c:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_a as unit_340e9d87ecfb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_c as unit_b23a9ebe5ff3
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_1888fbeb1c = True
    try:
        value_3 = local_t2p_l365_dc11485d25_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l365_dc11485d25_1
            value_7 = local_t2p_l364_986e6144f4_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_340e9d87ecfb.fn_vendor_cordis_src_events_ts_t2p_async_11_9e90ad5f2a(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_340e9d87ecfb.fn_vendor_cordis_src_events_ts_t2p_async_11_9e90ad5f2a, invoke, clone, state._function_code(unit_340e9d87ecfb.fn_vendor_cordis_src_events_ts_t2p_async_11_9e90ad5f2a), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l365_dc11485d25_1
            value_15 = local_t2p_l364_986e6144f4_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_async_11_543e04406f(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_async_11_543e04406f, invoke, clone, state._function_code(unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_async_11_543e04406f), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_91608a687c = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_91608a687c(state, local_t2p_l384_0b8bfe78f7_0, local_t2p_l385_56d5c46ce1_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_91608a687c"
    if not _by_value:
        local_t2p_l384_0b8bfe78f7_0 = local_t2p_l384_0b8bfe78f7_0._value if not local_t2p_l384_0b8bfe78f7_0._state else local_t2p_l384_0b8bfe78f7_0.get()
        local_t2p_l385_56d5c46ce1_1 = local_t2p_l385_56d5c46ce1_1._value if not local_t2p_l385_56d5c46ce1_1._state else local_t2p_l385_56d5c46ce1_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_91608a687c, unit_a28d0c353178, unit_b0415463b923, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_91608a687c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_1 as unit_b0415463b923
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_91608a687c = True
    try:
        value_3 = local_t2p_l385_56d5c46ce1_1
        value_4 = local_t2p_l385_56d5c46ce1_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:11057:11073:arrayPattern", True)
        value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_5, 1.0, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_6, True)
        value_8 = local_t2p_l385_56d5c46ce1_1
        value_9 = local_t2p_l384_0b8bfe78f7_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_async_11_a8b1a8ddf8(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_async_11_a8b1a8ddf8, invoke, clone, state._function_code(unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_async_11_a8b1a8ddf8), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_147_2451bd785e = False
def fn_vendor_cordis_src_events_ts_t2p_call_147_2451bd785e(state, local_t2p_l677_94601467aa_0, local_t2p_l678_6c87c6a3ff_1, local_t2p_l679_59386d15de_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_147_2451bd785e"
    if not _by_value:
        local_t2p_l677_94601467aa_0 = local_t2p_l677_94601467aa_0._value if not local_t2p_l677_94601467aa_0._state else local_t2p_l677_94601467aa_0.get()
        local_t2p_l678_6c87c6a3ff_1 = local_t2p_l678_6c87c6a3ff_1._value if not local_t2p_l678_6c87c6a3ff_1._state else local_t2p_l678_6c87c6a3ff_1.get()
        local_t2p_l679_59386d15de_2 = local_t2p_l679_59386d15de_2._value if not local_t2p_l679_59386d15de_2._state else local_t2p_l679_59386d15de_2.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_147_2451bd785e, unit_51fda80c043a, unit_97e3fc1394c8
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_147_2451bd785e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_5 as unit_97e3fc1394c8
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_147_2451bd785e = True
    try:
        value_4 = local_t2p_l677_94601467aa_0
        value_5 = local_t2p_l678_6c87c6a3ff_1
        value_6 = local_t2p_l679_59386d15de_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = local_t2p_l679_59386d15de_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 1.0, True)
        value_10 = local_t2p_l679_59386d15de_2
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 2.0, True)
        value_12 = unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_method_1_68cdaa9c34(state, value_4, value_5, value_7, value_9, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_723_83fb2590e2 = False
def fn_vendor_cordis_src_events_ts_t2p_call_723_83fb2590e2(state, local_t2p_l709_b1faa52625_0, local_t2p_l710_4392852b6a_1, local_t2p_l711_e6ca9a797e_2, local_t2p_l712_bf83713cf2_3, local_t2p_l713_5ca124dbfe_4, local_t2p_l714_8cfc59fefb_5, local_t2p_l715_cfe8407563_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_723_83fb2590e2"
    if not _by_value:
        local_t2p_l709_b1faa52625_0 = local_t2p_l709_b1faa52625_0._value if not local_t2p_l709_b1faa52625_0._state else local_t2p_l709_b1faa52625_0.get()
        local_t2p_l710_4392852b6a_1 = local_t2p_l710_4392852b6a_1._value if not local_t2p_l710_4392852b6a_1._state else local_t2p_l710_4392852b6a_1.get()
        local_t2p_l711_e6ca9a797e_2 = local_t2p_l711_e6ca9a797e_2._value if not local_t2p_l711_e6ca9a797e_2._state else local_t2p_l711_e6ca9a797e_2.get()
        local_t2p_l712_bf83713cf2_3 = local_t2p_l712_bf83713cf2_3._value if not local_t2p_l712_bf83713cf2_3._state else local_t2p_l712_bf83713cf2_3.get()
        local_t2p_l713_5ca124dbfe_4 = local_t2p_l713_5ca124dbfe_4._value if not local_t2p_l713_5ca124dbfe_4._state else local_t2p_l713_5ca124dbfe_4.get()
        local_t2p_l715_cfe8407563_6 = local_t2p_l715_cfe8407563_6._value if not local_t2p_l715_cfe8407563_6._state else local_t2p_l715_cfe8407563_6.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_723_83fb2590e2, unit_835ed3e487d3
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_723_83fb2590e2:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_9 as unit_835ed3e487d3
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_723_83fb2590e2 = True
    try:
        value_8 = local_t2p_l709_b1faa52625_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l710_4392852b6a_1
        value_11 = local_t2p_l711_e6ca9a797e_2
        value_12 = local_t2p_l715_cfe8407563_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l712_bf83713cf2_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l713_5ca124dbfe_4
        value_17 = _Cell(value_16)
        value_18 = unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_fn_7231__c9e3d62581(state, value_9, value_10, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_fn_7394__8c643ee1b3 = False
def fn_vendor_cordis_src_events_ts_t2p_fn_7394__8c643ee1b3(state, local_t2p_l791_77a3dcc44d_0, local_t2p_l792_e80decd9ae_1, local_t2p_l793_344a959441_2, local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_fn_7394__8c643ee1b3"
    if not _by_value:
        local_t2p_l791_77a3dcc44d_0 = local_t2p_l791_77a3dcc44d_0._value if not local_t2p_l791_77a3dcc44d_0._state else local_t2p_l791_77a3dcc44d_0.get()
        local_t2p_l795_04ea3e215e_4 = local_t2p_l795_04ea3e215e_4._value if not local_t2p_l795_04ea3e215e_4._state else local_t2p_l795_04ea3e215e_4.get()
        local_t2p_l796_5bc983b448_5 = local_t2p_l796_5bc983b448_5._value if not local_t2p_l796_5bc983b448_5._state else local_t2p_l796_5bc983b448_5.get()
        local_t2p_l797_4bfa0013d6_6 = local_t2p_l797_4bfa0013d6_6._value if not local_t2p_l797_4bfa0013d6_6._state else local_t2p_l797_4bfa0013d6_6.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_fn_7394__8c643ee1b3, unit_3d0c4d3b503e, unit_51fda80c043a, unit_835ed3e487d3, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_fn_7394__8c643ee1b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_9 as unit_835ed3e487d3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_fn_7394__8c643ee1b3 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "cbs", False, True)
        local_t2p_l798_4cfe301086_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_next", False, True)
        local_t2p_l799_63244c57b8_10 = value_10
        value_12 = local_t2p_l798_4cfe301086_8
        value_13 = _Vector([], 0)
        local_t2p_l800_01416cdfca_13 = _Cell(value_13)
        value_15 = local_t2p_l800_01416cdfca_13
        value_16 = local_t2p_l795_04ea3e215e_4
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "_hooks", True)
        value_18 = "internal/update"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_17, value_19, True)
        local_t2p_l801_04995216b3_20 = value_20
        value_22 = local_t2p_l801_04995216b3_20
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_22, True)
        if value_23:
            value_25 = local_t2p_l801_04995216b3_20
            value_24 = value_25
        else:
            value_26 = _Vector([], 0)
            local_t2p_l802_ff0ab0d4d6_26 = _Cell(value_26)
            value_28 = local_t2p_l802_ff0ab0d4d6_26
            value_29 = value_28
            value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_29, True)
            value_24 = value_30
        value_31 = value_24
        value_32 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_15, value_31, True)
        value_33 = local_t2p_l800_01416cdfca_13
        value_34 = value_33
        value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_34, True)
        value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_35, True)
        value_37 = local_t2p_l799_63244c57b8_10
        value_38 = local_t2p_l791_77a3dcc44d_0
        value_39 = _Cell(value_38)
        value_40 = local_t2p_l795_04ea3e215e_4
        value_41 = _Cell(value_40)
        value_42 = local_t2p_l796_5bc983b448_5
        value_43 = _Cell(value_42)
        value_44 = local_t2p_l797_4bfa0013d6_6
        value_45 = _Cell(value_44)
        value_46 = local_t2p_l798_4cfe301086_8
        value_47 = _Cell(value_46)
        value_48 = local_t2p_l799_63244c57b8_10
        value_49 = _Cell(value_48)
        def value_50(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke(argument6, argument7, argument8, argument9):
                return unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_call_750_54f794f10d(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7), _Cell(argument8), _Cell(argument9))
            def clone():
                value_51 = capture0._value if not capture0._state else capture0.get()
                value_52 = _Cell(value_51)
                value_53 = capture1._value if not capture1._state else capture1.get()
                value_54 = _storage._copy_e18b50ad06c684(value_53, True)
                value_55 = _Cell(value_54)
                value_56 = capture2._value if not capture2._state else capture2.get()
                value_57 = _storage._copy_e18b50ad06c684(value_56, True)
                value_58 = _Cell(value_57)
                value_59 = capture3._value if not capture3._state else capture3.get()
                value_60 = _storage._copy_e18b50ad06c684(value_59, True)
                value_61 = _Cell(value_60)
                value_62 = capture4._value if not capture4._state else capture4.get()
                value_63 = _Cell(value_62)
                value_64 = capture5._value if not capture5._state else capture5.get()
                value_65 = _Cell(value_64)
                return value_50(value_52, value_55, value_58, value_61, value_63, value_65)
            return _Function(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_call_750_54f794f10d, invoke, clone, state._function_code(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_call_750_54f794f10d), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_66 = value_50(value_39, value_41, value_43, value_45, value_47, value_49)
        value_67 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "_next", 0.0, "", False, True, value_66, True)
        value_68 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_37, value_67, True)
        value_69 = local_t2p_l799_63244c57b8_10
        value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69, True)
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_72 = _Vector([], 0)
        local_t2p_l803_d977491218_72 = _Cell(value_72)
        value_74 = local_t2p_l803_d977491218_72
        value_75 = value_74
        value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_70, value_71, value_75, "_next", True, True)
        return value_76
        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_77
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_769_6349a1aac3 = False
def fn_vendor_cordis_src_events_ts_t2p_call_769_6349a1aac3(state, local_t2p_l818_9c61db4393_0, local_t2p_l819_ac1b72ef0e_1, local_t2p_l820_155c17c366_2, local_t2p_l821_1fd1a58e33_3, local_t2p_l822_2e65f76d5d_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_769_6349a1aac3"
    if not _by_value:
        local_t2p_l818_9c61db4393_0 = local_t2p_l818_9c61db4393_0._value if not local_t2p_l818_9c61db4393_0._state else local_t2p_l818_9c61db4393_0.get()
        local_t2p_l819_ac1b72ef0e_1 = local_t2p_l819_ac1b72ef0e_1._value if not local_t2p_l819_ac1b72ef0e_1._state else local_t2p_l819_ac1b72ef0e_1.get()
        local_t2p_l820_155c17c366_2 = local_t2p_l820_155c17c366_2._value if not local_t2p_l820_155c17c366_2._state else local_t2p_l820_155c17c366_2.get()
        local_t2p_l822_2e65f76d5d_4 = local_t2p_l822_2e65f76d5d_4._value if not local_t2p_l822_2e65f76d5d_4._state else local_t2p_l822_2e65f76d5d_4.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_769_6349a1aac3, unit_51fda80c043a, unit_b23a9ebe5ff3
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_769_6349a1aac3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_c as unit_b23a9ebe5ff3
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_769_6349a1aac3 = True
    try:
        value_6 = local_t2p_l818_9c61db4393_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l822_2e65f76d5d_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l819_ac1b72ef0e_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l820_155c17c366_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l822_2e65f76d5d_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = local_t2p_l822_2e65f76d5d_4
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 1.0, True)
        value_18 = unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_fn_7692__fc928fe458(state, value_7, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts__initializat_b5791a9ef0 = False
def fn_vendor_cordis_src_events_ts__initializat_b5791a9ef0(state) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts__initializat_b5791a9ef0"
    global _linked_fn_vendor_cordis_src_events_ts__initializat_b5791a9ef0, unit_b0415463b923
    if not _linked_fn_vendor_cordis_src_events_ts__initializat_b5791a9ef0:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_1 as unit_b0415463b923
        _linked_fn_vendor_cordis_src_events_ts__initializat_b5791a9ef0 = True
    try:
        value_1 = unit_b0415463b923.fn_vendor_cordis_src_events_ts__initializat_eea4edd578(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
