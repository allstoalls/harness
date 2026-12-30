# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_events_ts_t2p_call_ven_0ed77623c6 = False
def fn_vendor_cordis_src_events_ts_t2p_call_ven_0ed77623c6(state, local_t2p_l141_870182163f_0, local_t2p_l142_7614050236_1, local_t2p_l143_6d81c35155_2, local_t2p_l144_afba9a0f90_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_ven_0ed77623c6"
    if not _by_value:
        local_t2p_l141_870182163f_0 = local_t2p_l141_870182163f_0._value if not local_t2p_l141_870182163f_0._state else local_t2p_l141_870182163f_0.get()
        local_t2p_l142_7614050236_1 = local_t2p_l142_7614050236_1._value if not local_t2p_l142_7614050236_1._state else local_t2p_l142_7614050236_1.get()
        local_t2p_l144_afba9a0f90_3 = local_t2p_l144_afba9a0f90_3._value if not local_t2p_l144_afba9a0f90_3._state else local_t2p_l144_afba9a0f90_3.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_ven_0ed77623c6, unit_51fda80c043a, unit_98b689c1db8d
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_ven_0ed77623c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_3 as unit_98b689c1db8d
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_ven_0ed77623c6 = True
    try:
        value_5 = local_t2p_l142_7614050236_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l144_afba9a0f90_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l141_870182163f_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l144_afba9a0f90_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l144_afba9a0f90_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_aggregate_30_4d4d040ee5(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_94_7bcaca7774 = False
def fn_vendor_cordis_src_events_ts_t2p_async_94_7bcaca7774(state, local_t2p_l182_cadb927072_0, local_t2p_l183_c8ce4b4dfb_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_94_7bcaca7774"
    if not _by_value:
        local_t2p_l182_cadb927072_0 = local_t2p_l182_cadb927072_0._value if not local_t2p_l182_cadb927072_0._state else local_t2p_l182_cadb927072_0.get()
        local_t2p_l183_c8ce4b4dfb_1 = local_t2p_l183_c8ce4b4dfb_1._value if not local_t2p_l183_c8ce4b4dfb_1._state else local_t2p_l183_c8ce4b4dfb_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_7bcaca7774, unit_835ed3e487d3, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_7bcaca7774:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_9 as unit_835ed3e487d3
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_7bcaca7774 = True
    try:
        value_3 = local_t2p_l183_c8ce4b4dfb_1
        value_4 = local_t2p_l183_c8ce4b4dfb_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l182_cadb927072_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_async_94_3ceb7a017b(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_async_94_3ceb7a017b, invoke, clone, state._function_code(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_async_94_3ceb7a017b), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_96_db8d42c8e3 = False
def fn_vendor_cordis_src_events_ts_t2p_async_96_db8d42c8e3(state, local_t2p_l192_b4c235048b_0, local_t2p_l193_447a231ebb_1, local_t2p_l194_cfeac37c04_2, local_t2p_l195_c327a541d6_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_96_db8d42c8e3"
    if not _by_value:
        local_t2p_l192_b4c235048b_0 = local_t2p_l192_b4c235048b_0._value if not local_t2p_l192_b4c235048b_0._state else local_t2p_l192_b4c235048b_0.get()
        local_t2p_l193_447a231ebb_1 = local_t2p_l193_447a231ebb_1._value if not local_t2p_l193_447a231ebb_1._state else local_t2p_l193_447a231ebb_1.get()
        local_t2p_l194_cfeac37c04_2 = local_t2p_l194_cfeac37c04_2._value if not local_t2p_l194_cfeac37c04_2._state else local_t2p_l194_cfeac37c04_2.get()
        local_t2p_l195_c327a541d6_3 = local_t2p_l195_c327a541d6_3._value if not local_t2p_l195_c327a541d6_3._state else local_t2p_l195_c327a541d6_3.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_96_db8d42c8e3, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b23a9ebe5ff3, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_96_db8d42c8e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_c as unit_b23a9ebe5ff3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_96_db8d42c8e3 = True
    try:
        value_5 = local_t2p_l195_c327a541d6_3
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l196_c7afb23433_6 = value_6
        value_8 = local_t2p_l196_c7afb23433_6
        value_9 = "apply"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l197_205f8a75d2_11 = value_11
        value_13 = local_t2p_l196_c7afb23433_6
        value_14 = local_t2p_l197_205f8a75d2_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l198_da5bf2b888_15 = value_15
        value_17 = local_t2p_l198_da5bf2b888_15
        value_18 = local_t2p_l196_c7afb23433_6
        value_19 = local_t2p_l197_205f8a75d2_11
        value_20 = local_t2p_l195_c327a541d6_3
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_20, "hook_9632", True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "callback", True)
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l193_447a231ebb_1
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24, True)
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l192_b4c235048b_0
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27, True)
        value_29 = _Cell(value_28)
        value_30 = _Vector([value_23, value_26, value_29], 3)
        local_t2p_l199_7c77063e68_30 = _Cell(value_30)
        value_32 = local_t2p_l199_7c77063e68_30
        value_33 = value_32
        value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_33, True)
        value_35 = value_34
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_35, True)
        value_37 = local_t2p_l195_c327a541d6_3
        value_38 = local_t2p_l192_b4c235048b_0
        value_39 = _Cell(value_38)
        value_40 = local_t2p_l193_447a231ebb_1
        value_41 = _Cell(value_40)
        value_42 = local_t2p_l194_cfeac37c04_2
        value_43 = _Cell(value_42)
        def value_44(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_async_96_19017019f7(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_45 = capture0._value if not capture0._state else capture0.get()
                value_46 = _Cell(value_45)
                value_47 = capture1._value if not capture1._state else capture1.get()
                value_48 = _Cell(value_47)
                value_49 = capture2._value if not capture2._state else capture2.get()
                value_50 = _Cell(value_49)
                return value_44(value_46, value_48, value_50)
            return _Function(unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_async_96_19017019f7, invoke, clone, state._function_code(unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_async_96_19017019f7), (state, capture0, capture1, capture2,))
        value_51 = value_44(value_39, value_41, value_43)
        value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_37, value_51, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_94_a21df3dd7e = False
def fn_vendor_cordis_src_events_ts_t2p_async_94_a21df3dd7e(state, local_t2p_l239_4a1fc9c484_0, local_t2p_l240_b2de68daa3_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_94_a21df3dd7e"
    if not _by_value:
        local_t2p_l239_4a1fc9c484_0 = local_t2p_l239_4a1fc9c484_0._value if not local_t2p_l239_4a1fc9c484_0._state else local_t2p_l239_4a1fc9c484_0.get()
        local_t2p_l240_b2de68daa3_1 = local_t2p_l240_b2de68daa3_1._value if not local_t2p_l240_b2de68daa3_1._state else local_t2p_l240_b2de68daa3_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_a21df3dd7e, unit_a28d0c353178, unit_ae8ac099c20e, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_a21df3dd7e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_8 as unit_ae8ac099c20e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_a21df3dd7e = True
    try:
        value_3 = local_t2p_l240_b2de68daa3_1
        value_4 = local_t2p_l240_b2de68daa3_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:9513:9535:arrayPattern", True)
        value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_5, 2.0, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_6, True)
        value_8 = local_t2p_l240_b2de68daa3_1
        value_9 = local_t2p_l239_4a1fc9c484_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return unit_ae8ac099c20e.fn_vendor_cordis_src_events_ts_t2p_async_94_240a3779bb(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(unit_ae8ac099c20e.fn_vendor_cordis_src_events_ts_t2p_async_94_240a3779bb, invoke, clone, state._function_code(unit_ae8ac099c20e.fn_vendor_cordis_src_events_ts_t2p_async_94_240a3779bb), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_4fe1b1138b = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_4fe1b1138b(state, local_t2p_l343_a5205c3b57_0, local_t2p_l344_14dfc5db96_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_4fe1b1138b"
    if not _by_value:
        local_t2p_l344_14dfc5db96_1 = local_t2p_l344_14dfc5db96_1._value if not local_t2p_l344_14dfc5db96_1._state else local_t2p_l344_14dfc5db96_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_4fe1b1138b, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_4fe1b1138b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_4fe1b1138b = True
    try:
        value_3 = local_t2p_l344_14dfc5db96_1
        value_4 = local_t2p_l344_14dfc5db96_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_c1e786ee61 = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_c1e786ee61(state, local_t2p_l378_4cbf8bf8ea_0, local_t2p_l379_bc5cb47596_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_c1e786ee61"
    if not _by_value:
        local_t2p_l378_4cbf8bf8ea_0 = local_t2p_l378_4cbf8bf8ea_0._value if not local_t2p_l378_4cbf8bf8ea_0._state else local_t2p_l378_4cbf8bf8ea_0.get()
        local_t2p_l379_bc5cb47596_1 = local_t2p_l379_bc5cb47596_1._value if not local_t2p_l379_bc5cb47596_1._state else local_t2p_l379_bc5cb47596_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_c1e786ee61, unit_340e9d87ecfb, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_c1e786ee61:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_a as unit_340e9d87ecfb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_c1e786ee61 = True
    try:
        value_3 = local_t2p_l379_bc5cb47596_1
        value_4 = local_t2p_l379_bc5cb47596_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "hooks_11067", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l379_bc5cb47596_1
        value_8 = local_t2p_l378_4cbf8bf8ea_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_340e9d87ecfb.fn_vendor_cordis_src_events_ts_t2p_async_11_723b61724d(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_340e9d87ecfb.fn_vendor_cordis_src_events_ts_t2p_async_11_723b61724d, invoke, clone, state._function_code(unit_340e9d87ecfb.fn_vendor_cordis_src_events_ts_t2p_async_11_723b61724d), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value
