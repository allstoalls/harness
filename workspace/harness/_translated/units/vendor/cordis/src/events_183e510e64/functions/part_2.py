# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_events_ts_t2p_async_96_d797fbf46f = False
def fn_vendor_cordis_src_events_ts_t2p_async_96_d797fbf46f(state, local_t2p_l200_41909c15b8_0, local_t2p_l201_6cec617665_1, local_t2p_l202_29620d5fd4_2, local_t2p_l203_4e0e49947a_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_96_d797fbf46f"
    if not _by_value:
        local_t2p_l200_41909c15b8_0 = local_t2p_l200_41909c15b8_0._value if not local_t2p_l200_41909c15b8_0._state else local_t2p_l200_41909c15b8_0.get()
        local_t2p_l201_6cec617665_1 = local_t2p_l201_6cec617665_1._value if not local_t2p_l201_6cec617665_1._state else local_t2p_l201_6cec617665_1.get()
        local_t2p_l202_29620d5fd4_2 = local_t2p_l202_29620d5fd4_2._value if not local_t2p_l202_29620d5fd4_2._state else local_t2p_l202_29620d5fd4_2.get()
        local_t2p_l203_4e0e49947a_3 = local_t2p_l203_4e0e49947a_3._value if not local_t2p_l203_4e0e49947a_3._state else local_t2p_l203_4e0e49947a_3.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_96_d797fbf46f, unit_1b02ac5f846c, unit_a28d0c353178, unit_a3f5c78ce292, unit_f25d3cf476a5
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_96_d797fbf46f:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_d as unit_1b02ac5f846c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_0 as unit_f25d3cf476a5
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_96_d797fbf46f = True
    try:
        value_5 = local_t2p_l203_4e0e49947a_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        if value_7:
            value_8 = local_t2p_l203_4e0e49947a_3
            value_9 = local_t2p_l200_41909c15b8_0
            value_10 = _Cell(value_9)
            value_11 = local_t2p_l201_6cec617665_1
            value_12 = _Cell(value_11)
            value_13 = local_t2p_l202_29620d5fd4_2
            value_14 = _Cell(value_13)
            def value_15(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_async_96_db8d42c8e3(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_16 = capture0._value if not capture0._state else capture0.get()
                    value_17 = _Cell(value_16)
                    value_18 = capture1._value if not capture1._state else capture1.get()
                    value_19 = _Cell(value_18)
                    value_20 = capture2._value if not capture2._state else capture2.get()
                    value_21 = _Cell(value_20)
                    return value_15(value_17, value_19, value_21)
                return _Function(unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_async_96_db8d42c8e3, invoke, clone, state._function_code(unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_async_96_db8d42c8e3), (state, capture0, capture1, capture2,))
            value_22 = value_15(value_10, value_12, value_14)
            value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_22, True)
        else:
            value_24 = local_t2p_l203_4e0e49947a_3
            value_25 = local_t2p_l200_41909c15b8_0
            value_26 = _Cell(value_25)
            value_27 = local_t2p_l201_6cec617665_1
            value_28 = _Cell(value_27)
            value_29 = local_t2p_l202_29620d5fd4_2
            value_30 = _Cell(value_29)
            def value_31(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_1b02ac5f846c.fn_vendor_cordis_src_events_ts_t2p_async_96_7ec1252322(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_32 = capture0._value if not capture0._state else capture0.get()
                    value_33 = _Cell(value_32)
                    value_34 = capture1._value if not capture1._state else capture1.get()
                    value_35 = _Cell(value_34)
                    value_36 = capture2._value if not capture2._state else capture2.get()
                    value_37 = _Cell(value_36)
                    return value_31(value_33, value_35, value_37)
                return _Function(unit_1b02ac5f846c.fn_vendor_cordis_src_events_ts_t2p_async_96_7ec1252322, invoke, clone, state._function_code(unit_1b02ac5f846c.fn_vendor_cordis_src_events_ts_t2p_async_96_7ec1252322), (state, capture0, capture1, capture2,))
            value_38 = value_31(value_26, value_28, value_30)
            value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_24, value_38, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_96_b3dc735e8d = False
def fn_vendor_cordis_src_events_ts_t2p_async_96_b3dc735e8d(state, local_t2p_l216_8c17a7d239_0, local_t2p_l217_b4ca42f6f8_1, local_t2p_l218_d0778f7314_2, local_t2p_l219_02df5149c4_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_96_b3dc735e8d"
    if not _by_value:
        local_t2p_l216_8c17a7d239_0 = local_t2p_l216_8c17a7d239_0._value if not local_t2p_l216_8c17a7d239_0._state else local_t2p_l216_8c17a7d239_0.get()
        local_t2p_l217_b4ca42f6f8_1 = local_t2p_l217_b4ca42f6f8_1._value if not local_t2p_l217_b4ca42f6f8_1._state else local_t2p_l217_b4ca42f6f8_1.get()
        local_t2p_l218_d0778f7314_2 = local_t2p_l218_d0778f7314_2._value if not local_t2p_l218_d0778f7314_2._state else local_t2p_l218_d0778f7314_2.get()
        local_t2p_l219_02df5149c4_3 = local_t2p_l219_02df5149c4_3._value if not local_t2p_l219_02df5149c4_3._state else local_t2p_l219_02df5149c4_3.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_96_b3dc735e8d, unit_98b689c1db8d, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_96_b3dc735e8d:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_3 as unit_98b689c1db8d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_96_b3dc735e8d = True
    try:
        value_5 = local_t2p_l219_02df5149c4_3
        value_6 = local_t2p_l219_02df5149c4_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "@t2:async:9632:9636:parameterInput", True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_7, True)
        value_9 = local_t2p_l219_02df5149c4_3
        value_10 = local_t2p_l216_8c17a7d239_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l217_b4ca42f6f8_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l218_d0778f7314_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_96_f78e81b760(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _Cell(value_17)
                value_19 = capture1._value if not capture1._state else capture1.get()
                value_20 = _Cell(value_19)
                value_21 = capture2._value if not capture2._state else capture2.get()
                value_22 = _Cell(value_21)
                return value_16(value_18, value_20, value_22)
            return _Function(unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_96_f78e81b760, invoke, clone, state._function_code(unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_96_f78e81b760), (state, capture0, capture1, capture2,))
        value_23 = value_16(value_11, value_13, value_15)
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_23, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_94_2255c66ffe = False
def fn_vendor_cordis_src_events_ts_t2p_async_94_2255c66ffe(state, local_t2p_l249_fdaedc4341_0, local_t2p_l250_56655f14ae_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_94_2255c66ffe"
    if not _by_value:
        local_t2p_l249_fdaedc4341_0 = local_t2p_l249_fdaedc4341_0._value if not local_t2p_l249_fdaedc4341_0._state else local_t2p_l249_fdaedc4341_0.get()
        local_t2p_l250_56655f14ae_1 = local_t2p_l250_56655f14ae_1._value if not local_t2p_l250_56655f14ae_1._state else local_t2p_l250_56655f14ae_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_2255c66ffe, unit_73e301235121, unit_835ed3e487d3, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_2255c66ffe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_9 as unit_835ed3e487d3
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_2255c66ffe = True
    try:
        value_3 = local_t2p_l250_56655f14ae_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "@t2:async:9513:9535:arrayPattern", True)
        value_5 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_4, 3.0, True)
        value_6 = local_t2p_l250_56655f14ae_1
        value_7 = local_t2p_l249_fdaedc4341_0
        value_8 = _Cell(value_7)
        def value_9(capture0):
            def invoke(argument1):
                return unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_async_94_60c3ea239c(state, capture0, _Cell(argument1))
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _Cell(value_10)
                return value_9(value_11)
            return _Function(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_async_94_60c3ea239c, invoke, clone, state._function_code(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_async_94_60c3ea239c), (state, capture0,))
        value_12 = value_9(value_8)
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_6, value_12, 0.0, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_94_8ae02b1009 = False
def fn_vendor_cordis_src_events_ts_t2p_async_94_8ae02b1009(state, local_t2p_l255_f3b5395029_0, local_t2p_l256_f6bd75e590_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_94_8ae02b1009"
    if not _by_value:
        local_t2p_l255_f3b5395029_0 = local_t2p_l255_f3b5395029_0._value if not local_t2p_l255_f3b5395029_0._state else local_t2p_l255_f3b5395029_0.get()
        local_t2p_l256_f6bd75e590_1 = local_t2p_l256_f6bd75e590_1._value if not local_t2p_l256_f6bd75e590_1._state else local_t2p_l256_f6bd75e590_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_8ae02b1009, unit_340e9d87ecfb, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_8ae02b1009:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_a as unit_340e9d87ecfb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_8ae02b1009 = True
    try:
        value_3 = local_t2p_l256_f6bd75e590_1
        value_4 = local_t2p_l256_f6bd75e590_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        local_t2p_l257_5f50f1db47_5 = value_5
        value_7 = local_t2p_l257_5f50f1db47_5
        value_8 = "_resolve"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l258_e93f55970c_10 = value_10
        value_12 = local_t2p_l257_5f50f1db47_5
        value_13 = local_t2p_l258_e93f55970c_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l259_a965fa378c_14 = value_14
        value_16 = local_t2p_l259_a965fa378c_14
        value_17 = local_t2p_l257_5f50f1db47_5
        value_18 = local_t2p_l258_e93f55970c_10
        value_19 = "parallel"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l256_f6bd75e590_1
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, "args_9488", True)
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_21, value_24], 2)
        local_t2p_l260_14554628c3_25 = _Cell(value_25)
        value_27 = local_t2p_l260_14554628c3_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_28, True)
        value_30 = value_29
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_30, True)
        value_32 = local_t2p_l256_f6bd75e590_1
        value_33 = local_t2p_l255_f3b5395029_0
        value_34 = _Cell(value_33)
        def value_35(capture0):
            def invoke(argument1):
                return unit_340e9d87ecfb.fn_vendor_cordis_src_events_ts_t2p_async_94_131b64367f(state, capture0, _Cell(argument1))
            def clone():
                value_36 = capture0._value if not capture0._state else capture0.get()
                value_37 = _Cell(value_36)
                return value_35(value_37)
            return _Function(unit_340e9d87ecfb.fn_vendor_cordis_src_events_ts_t2p_async_94_131b64367f, invoke, clone, state._function_code(unit_340e9d87ecfb.fn_vendor_cordis_src_events_ts_t2p_async_94_131b64367f), (state, capture0,))
        value_38 = value_35(value_34)
        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_32, value_38, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_669_6d29e8f0dd = False
def fn_vendor_cordis_src_events_ts_t2p_call_669_6d29e8f0dd(state, local_t2p_l757_7ae637eae5_0, local_t2p_l758_dbb6fcd482_1, local_t2p_l759_cb36c8a1f3_2, local_t2p_l760_affd952862_3, local_t2p_l761_f1fa3d661f_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_669_6d29e8f0dd"
    if not _by_value:
        local_t2p_l757_7ae637eae5_0 = local_t2p_l757_7ae637eae5_0._value if not local_t2p_l757_7ae637eae5_0._state else local_t2p_l757_7ae637eae5_0.get()
        local_t2p_l758_dbb6fcd482_1 = local_t2p_l758_dbb6fcd482_1._value if not local_t2p_l758_dbb6fcd482_1._state else local_t2p_l758_dbb6fcd482_1.get()
        local_t2p_l759_cb36c8a1f3_2 = local_t2p_l759_cb36c8a1f3_2._value if not local_t2p_l759_cb36c8a1f3_2._state else local_t2p_l759_cb36c8a1f3_2.get()
        local_t2p_l760_affd952862_3 = local_t2p_l760_affd952862_3._value if not local_t2p_l760_affd952862_3._state else local_t2p_l760_affd952862_3.get()
        local_t2p_l761_f1fa3d661f_4 = local_t2p_l761_f1fa3d661f_4._value if not local_t2p_l761_f1fa3d661f_4._state else local_t2p_l761_f1fa3d661f_4.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_669_6d29e8f0dd, unit_51fda80c043a, unit_6c6a998cfa17
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_669_6d29e8f0dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_e as unit_6c6a998cfa17
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_669_6d29e8f0dd = True
    try:
        value_6 = local_t2p_l757_7ae637eae5_0
        value_7 = local_t2p_l761_f1fa3d661f_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l758_dbb6fcd482_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l759_cb36c8a1f3_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l760_affd952862_3
        value_14 = local_t2p_l761_f1fa3d661f_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = local_t2p_l761_f1fa3d661f_4
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 1.0, True)
        value_18 = local_t2p_l761_f1fa3d661f_4
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 2.0, True)
        value_20 = unit_6c6a998cfa17.fn_vendor_cordis_src_events_ts_t2p_fn_6694__7da9c95429(state, value_6, value_8, value_10, value_12, value_13, value_15, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value
