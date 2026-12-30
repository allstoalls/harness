# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_events_ts_t2p_call_976_7e7451b1ef = False
def fn_vendor_cordis_src_events_ts_t2p_call_976_7e7451b1ef(state, local_t2p_l169_cfb1510321_0, local_t2p_l170_ee05324780_1, local_t2p_l171_a234491217_2, local_t2p_l172_329f1406cf_3, local_t2p_l173_06567c6827_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_976_7e7451b1ef"
    if not _by_value:
        local_t2p_l169_cfb1510321_0 = local_t2p_l169_cfb1510321_0._value if not local_t2p_l169_cfb1510321_0._state else local_t2p_l169_cfb1510321_0.get()
        local_t2p_l170_ee05324780_1 = local_t2p_l170_ee05324780_1._value if not local_t2p_l170_ee05324780_1._state else local_t2p_l170_ee05324780_1.get()
        local_t2p_l171_a234491217_2 = local_t2p_l171_a234491217_2._value if not local_t2p_l171_a234491217_2._state else local_t2p_l171_a234491217_2.get()
        local_t2p_l173_06567c6827_4 = local_t2p_l173_06567c6827_4._value if not local_t2p_l173_06567c6827_4._state else local_t2p_l173_06567c6827_4.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_976_7e7451b1ef, unit_51fda80c043a, unit_f04bce8feb40
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_976_7e7451b1ef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_f as unit_f04bce8feb40
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_976_7e7451b1ef = True
    try:
        value_6 = local_t2p_l169_cfb1510321_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l173_06567c6827_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l170_ee05324780_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l171_a234491217_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l173_06567c6827_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_fn_9761__9b25759a85(state, value_7, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_94_3ceb7a017b = False
def fn_vendor_cordis_src_events_ts_t2p_async_94_3ceb7a017b(state, local_t2p_l180_1b5db7117d_0, local_t2p_l181_d33c509333_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_94_3ceb7a017b"
    if not _by_value:
        local_t2p_l180_1b5db7117d_0 = local_t2p_l180_1b5db7117d_0._value if not local_t2p_l180_1b5db7117d_0._state else local_t2p_l180_1b5db7117d_0.get()
        local_t2p_l181_d33c509333_1 = local_t2p_l181_d33c509333_1._value if not local_t2p_l181_d33c509333_1._state else local_t2p_l181_d33c509333_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_3ceb7a017b, unit_0dd3dce74113, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_3ceb7a017b:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_6 as unit_0dd3dce74113
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_3ceb7a017b = True
    try:
        value_3 = local_t2p_l181_d33c509333_1
        value_4 = local_t2p_l181_d33c509333_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "results_9580", value_5, True)
        value_7 = local_t2p_l181_d33c509333_1
        value_8 = local_t2p_l180_1b5db7117d_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_async_94_1e19634111(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_async_94_1e19634111, invoke, clone, state._function_code(unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_async_94_1e19634111), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_ar_f35805d76c = False
def fn_vendor_cordis_src_events_ts_t2p_async_ar_f35805d76c(state, local_t2p_l220_e44eb8cb0e_0, local_t2p_l221_d6c300ab65_1, local_t2p_l222_6f0d581dde_2, local_t2p_l223_5ab93ccfa9_3, local_t2p_l224_cf6aece5de_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_ar_f35805d76c"
    if not _by_value:
        local_t2p_l220_e44eb8cb0e_0 = local_t2p_l220_e44eb8cb0e_0._value if not local_t2p_l220_e44eb8cb0e_0._state else local_t2p_l220_e44eb8cb0e_0.get()
        local_t2p_l221_d6c300ab65_1 = local_t2p_l221_d6c300ab65_1._value if not local_t2p_l221_d6c300ab65_1._state else local_t2p_l221_d6c300ab65_1.get()
        local_t2p_l222_6f0d581dde_2 = local_t2p_l222_6f0d581dde_2._value if not local_t2p_l222_6f0d581dde_2._state else local_t2p_l222_6f0d581dde_2.get()
        local_t2p_l223_5ab93ccfa9_3 = local_t2p_l223_5ab93ccfa9_3._value if not local_t2p_l223_5ab93ccfa9_3._state else local_t2p_l223_5ab93ccfa9_3.get()
        local_t2p_l224_cf6aece5de_4 = local_t2p_l224_cf6aece5de_4._value if not local_t2p_l224_cf6aece5de_4._state else local_t2p_l224_cf6aece5de_4.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_ar_f35805d76c, unit_51fda80c043a, unit_930ccb153bdb, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_ar_f35805d76c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_2 as unit_930ccb153bdb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_ar_f35805d76c = True
    try:
        value_6 = local_t2p_l223_5ab93ccfa9_3
        value_7 = local_t2p_l224_cf6aece5de_4
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_6, value_7, True)
        local_t2p_l225_a8efe57cb0_8 = value_8
        value_10 = None
        try:
            try:
                value_12 = local_t2p_l225_a8efe57cb0_8
                value_13 = local_t2p_l224_cf6aece5de_4
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_12, "@t2:async:9632:9636:parameterInput", value_14, True)
                value_16 = local_t2p_l225_a8efe57cb0_8
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_16, "hook_9632", "hook", True, True)
                value_18 = local_t2p_l225_a8efe57cb0_8
                value_19 = local_t2p_l220_e44eb8cb0e_0
                value_20 = _Cell(value_19)
                value_21 = local_t2p_l221_d6c300ab65_1
                value_22 = _Cell(value_21)
                value_23 = local_t2p_l222_6f0d581dde_2
                value_24 = _Cell(value_23)
                def value_25(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_930ccb153bdb.fn_vendor_cordis_src_events_ts_t2p_async_96_b3dc735e8d(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_26 = capture0._value if not capture0._state else capture0.get()
                        value_27 = _Cell(value_26)
                        value_28 = capture1._value if not capture1._state else capture1.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture2._value if not capture2._state else capture2.get()
                        value_31 = _Cell(value_30)
                        return value_25(value_27, value_29, value_31)
                    return _Function(unit_930ccb153bdb.fn_vendor_cordis_src_events_ts_t2p_async_96_b3dc735e8d, invoke, clone, state._function_code(unit_930ccb153bdb.fn_vendor_cordis_src_events_ts_t2p_async_96_b3dc735e8d), (state, capture0, capture1, capture2,))
                value_32 = value_25(value_20, value_22, value_24)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_18, value_32, True)
                raise _Return(value_33)
            except _Thrown as value_11:
                if value_11.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l226_6c9e9c148d_33 = _Cell(value_11.value)
                    value_35 = local_t2p_l225_a8efe57cb0_8
                    value_36 = local_t2p_l226_6c9e9c148d_33._value if not local_t2p_l226_6c9e9c148d_33._state else local_t2p_l226_6c9e9c148d_33.get()
                    value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_35, value_36, True)
                    value_38 = local_t2p_l225_a8efe57cb0_8
                    value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_38, True)
                    raise _Return(value_39)
                else:
                    raise
        except BaseException as value_11:
            value_10 = value_11
        if not isinstance(value_10, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_10):
                    pass
            except BaseException as value_11:
                value_10 = value_11
        if value_10 is not None:
            raise value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_94_60c3ea239c = False
def fn_vendor_cordis_src_events_ts_t2p_async_94_60c3ea239c(state, local_t2p_l227_2d4d13c241_0, local_t2p_l228_6a7fb1bc94_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_94_60c3ea239c"
    if not _by_value:
        local_t2p_l227_2d4d13c241_0 = local_t2p_l227_2d4d13c241_0._value if not local_t2p_l227_2d4d13c241_0._state else local_t2p_l227_2d4d13c241_0.get()
        local_t2p_l228_6a7fb1bc94_1 = local_t2p_l228_6a7fb1bc94_1._value if not local_t2p_l228_6a7fb1bc94_1._state else local_t2p_l228_6a7fb1bc94_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_60c3ea239c, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f25d3cf476a5
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_60c3ea239c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_0 as unit_f25d3cf476a5
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_60c3ea239c = True
    try:
        value_3 = local_t2p_l228_6a7fb1bc94_1
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
        local_t2p_l229_5aaa784563_4 = value_4
        value_6 = local_t2p_l229_5aaa784563_4
        value_7 = "allSettled"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l230_8e22a7c75d_9 = value_9
        value_11 = local_t2p_l229_5aaa784563_4
        value_12 = local_t2p_l230_8e22a7c75d_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l231_a364d5672e_13 = value_13
        value_15 = local_t2p_l231_a364d5672e_13
        value_16 = local_t2p_l229_5aaa784563_4
        value_17 = local_t2p_l230_8e22a7c75d_9
        value_18 = local_t2p_l228_6a7fb1bc94_1
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_18, "hooks_9523", True)
        local_t2p_l232_30d45adcf1_19 = value_19
        value_21 = local_t2p_l232_30d45adcf1_19
        value_22 = "map"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_21, value_23, True)
        local_t2p_l233_e0ea624ee3_24 = value_24
        value_26 = local_t2p_l232_30d45adcf1_19
        value_27 = local_t2p_l233_e0ea624ee3_24
        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_27, True)
        local_t2p_l234_99f8724dff_28 = value_28
        value_30 = local_t2p_l234_99f8724dff_28
        value_31 = local_t2p_l232_30d45adcf1_19
        value_32 = local_t2p_l233_e0ea624ee3_24
        value_33 = local_t2p_l228_6a7fb1bc94_1
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_33, "args_9488", True)
        value_35 = _Cell(value_34)
        value_36 = local_t2p_l228_6a7fb1bc94_1
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_36, "thisArg_9514", True)
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l227_2d4d13c241_0
        value_40 = _Cell(value_39)
        def value_41(capture0, capture1, capture2):
            def invoke(argument3, argument4):
                return fn_vendor_cordis_src_events_ts_t2p_async_ar_f35805d76c(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
            def clone():
                value_42 = capture0._value if not capture0._state else capture0.get()
                value_43 = _Cell(value_42)
                value_44 = capture1._value if not capture1._state else capture1.get()
                value_45 = _Cell(value_44)
                value_46 = capture2._value if not capture2._state else capture2.get()
                value_47 = _Cell(value_46)
                return value_41(value_43, value_45, value_47)
            return _Function(fn_vendor_cordis_src_events_ts_t2p_async_ar_f35805d76c, invoke, clone, state._function_code(fn_vendor_cordis_src_events_ts_t2p_async_ar_f35805d76c), (state, capture0, capture1, capture2,))
        value_48 = value_41(value_35, value_38, value_40)
        value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "", 1.0, value_48, True)
        value_50 = _Cell(value_49)
        value_51 = _Vector([value_50], 1)
        local_t2p_l235_26c22d455c_51 = _Cell(value_51)
        value_53 = local_t2p_l235_26c22d455c_51
        value_54 = value_53
        value_55 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_30, value_31, value_32, value_54, True)
        value_56 = value_55
        value_57 = _Cell(value_56)
        value_58 = _Vector([value_57], 1)
        local_t2p_l236_fe30b3e5b5_58 = _Cell(value_58)
        value_60 = local_t2p_l236_fe30b3e5b5_58
        value_61 = value_60
        value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_61, True)
        value_63 = value_62
        value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_63, True)
        value_65 = local_t2p_l228_6a7fb1bc94_1
        value_66 = local_t2p_l227_2d4d13c241_0
        value_67 = _Cell(value_66)
        def value_68(capture0):
            def invoke(argument1):
                return unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_async_94_7bcaca7774(state, capture0, _Cell(argument1))
            def clone():
                value_69 = capture0._value if not capture0._state else capture0.get()
                value_70 = _Cell(value_69)
                return value_68(value_70)
            return _Function(unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_async_94_7bcaca7774, invoke, clone, state._function_code(unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_async_94_7bcaca7774), (state, capture0,))
        value_71 = value_68(value_67)
        value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_65, value_71, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_ce2de8fbfe = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_ce2de8fbfe(state, local_t2p_l370_2b87c65c33_0, local_t2p_l371_6ecd3c440e_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_ce2de8fbfe"
    if not _by_value:
        local_t2p_l370_2b87c65c33_0 = local_t2p_l370_2b87c65c33_0._value if not local_t2p_l370_2b87c65c33_0._state else local_t2p_l370_2b87c65c33_0.get()
        local_t2p_l371_6ecd3c440e_1 = local_t2p_l371_6ecd3c440e_1._value if not local_t2p_l371_6ecd3c440e_1._state else local_t2p_l371_6ecd3c440e_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_ce2de8fbfe, unit_3ab0ee1a2b48, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_ce2de8fbfe:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_b as unit_3ab0ee1a2b48
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_ce2de8fbfe = True
    try:
        value_3 = local_t2p_l371_6ecd3c440e_1
        value_4 = local_t2p_l371_6ecd3c440e_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "hook_11121", value_5, True)
        value_7 = local_t2p_l371_6ecd3c440e_1
        value_8 = local_t2p_l370_2b87c65c33_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_async_11_513b1ce7f0(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_async_11_513b1ce7f0, invoke, clone, state._function_code(unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_async_11_513b1ce7f0), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_46916f6a45 = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_46916f6a45(state, local_t2p_l390_a7b6cdc305_0, local_t2p_l391_0a6d4143c5_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_46916f6a45"
    if not _by_value:
        local_t2p_l390_a7b6cdc305_0 = local_t2p_l390_a7b6cdc305_0._value if not local_t2p_l390_a7b6cdc305_0._state else local_t2p_l390_a7b6cdc305_0.get()
        local_t2p_l391_0a6d4143c5_1 = local_t2p_l391_0a6d4143c5_1._value if not local_t2p_l391_0a6d4143c5_1._state else local_t2p_l391_0a6d4143c5_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_46916f6a45, unit_73e301235121, unit_98b689c1db8d, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_46916f6a45:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_3 as unit_98b689c1db8d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_46916f6a45 = True
    try:
        value_3 = local_t2p_l391_0a6d4143c5_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "@t2:async:11057:11073:arrayPattern", True)
        value_5 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_4, 2.0, True)
        value_6 = local_t2p_l391_0a6d4143c5_1
        value_7 = local_t2p_l390_a7b6cdc305_0
        value_8 = _Cell(value_7)
        def value_9(capture0):
            def invoke(argument1):
                return unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_11_b1fb071eb1(state, capture0, _Cell(argument1))
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _Cell(value_10)
                return value_9(value_11)
            return _Function(unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_11_b1fb071eb1, invoke, clone, state._function_code(unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_11_b1fb071eb1), (state, capture0,))
        value_12 = value_9(value_8)
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_6, value_12, 0.0, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_125_c2c81ba85b = False
def fn_vendor_cordis_src_events_ts_t2p_call_125_c2c81ba85b(state, local_t2p_l454_5c168e2a85_0, local_t2p_l455_0676711305_1, local_t2p_l456_b9221b7e47_2, local_t2p_l457_5c93c63624_3, local_t2p_l458_738c2d6f83_4, local_t2p_l459_f025a8fe43_5, local_t2p_l460_9b507ad7c4_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_125_c2c81ba85b"
    if not _by_value:
        local_t2p_l454_5c168e2a85_0 = local_t2p_l454_5c168e2a85_0._value if not local_t2p_l454_5c168e2a85_0._state else local_t2p_l454_5c168e2a85_0.get()
        local_t2p_l455_0676711305_1 = local_t2p_l455_0676711305_1._value if not local_t2p_l455_0676711305_1._state else local_t2p_l455_0676711305_1.get()
        local_t2p_l456_b9221b7e47_2 = local_t2p_l456_b9221b7e47_2._value if not local_t2p_l456_b9221b7e47_2._state else local_t2p_l456_b9221b7e47_2.get()
        local_t2p_l457_5c93c63624_3 = local_t2p_l457_5c93c63624_3._value if not local_t2p_l457_5c93c63624_3._state else local_t2p_l457_5c93c63624_3.get()
        local_t2p_l458_738c2d6f83_4 = local_t2p_l458_738c2d6f83_4._value if not local_t2p_l458_738c2d6f83_4._state else local_t2p_l458_738c2d6f83_4.get()
        local_t2p_l460_9b507ad7c4_6 = local_t2p_l460_9b507ad7c4_6._value if not local_t2p_l460_9b507ad7c4_6._state else local_t2p_l460_9b507ad7c4_6.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_125_c2c81ba85b, unit_97e3fc1394c8
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_125_c2c81ba85b:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_5 as unit_97e3fc1394c8
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_125_c2c81ba85b = True
    try:
        value_8 = local_t2p_l454_5c168e2a85_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l455_0676711305_1
        value_11 = local_t2p_l456_b9221b7e47_2
        value_12 = local_t2p_l460_9b507ad7c4_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l457_5c93c63624_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l458_738c2d6f83_4
        value_17 = _Cell(value_16)
        value_18 = unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_fn_12537_6ae85162a5(state, value_9, value_10, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_707_e6263ac987 = False
def fn_vendor_cordis_src_events_ts_t2p_call_707_e6263ac987(state, local_t2p_l694_4663863b8a_0, local_t2p_l695_c036deef79_1, local_t2p_l696_cdc11a75b6_2, local_t2p_l697_7c5a81d2ed_3, local_t2p_l698_842daee19c_4, local_t2p_l699_7be156771c_5, local_t2p_l700_7aaa304b72_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_707_e6263ac987"
    if not _by_value:
        local_t2p_l694_4663863b8a_0 = local_t2p_l694_4663863b8a_0._value if not local_t2p_l694_4663863b8a_0._state else local_t2p_l694_4663863b8a_0.get()
        local_t2p_l695_c036deef79_1 = local_t2p_l695_c036deef79_1._value if not local_t2p_l695_c036deef79_1._state else local_t2p_l695_c036deef79_1.get()
        local_t2p_l696_cdc11a75b6_2 = local_t2p_l696_cdc11a75b6_2._value if not local_t2p_l696_cdc11a75b6_2._state else local_t2p_l696_cdc11a75b6_2.get()
        local_t2p_l697_7c5a81d2ed_3 = local_t2p_l697_7c5a81d2ed_3._value if not local_t2p_l697_7c5a81d2ed_3._state else local_t2p_l697_7c5a81d2ed_3.get()
        local_t2p_l698_842daee19c_4 = local_t2p_l698_842daee19c_4._value if not local_t2p_l698_842daee19c_4._state else local_t2p_l698_842daee19c_4.get()
        local_t2p_l699_7be156771c_5 = local_t2p_l699_7be156771c_5._value if not local_t2p_l699_7be156771c_5._state else local_t2p_l699_7be156771c_5.get()
        local_t2p_l700_7aaa304b72_6 = local_t2p_l700_7aaa304b72_6._value if not local_t2p_l700_7aaa304b72_6._state else local_t2p_l700_7aaa304b72_6.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_707_e6263ac987, unit_51fda80c043a, unit_97e3fc1394c8
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_707_e6263ac987:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_5 as unit_97e3fc1394c8
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_707_e6263ac987 = True
    try:
        value_8 = local_t2p_l694_4663863b8a_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l695_c036deef79_1
        value_11 = local_t2p_l696_cdc11a75b6_2
        value_12 = local_t2p_l700_7aaa304b72_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l697_7c5a81d2ed_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l698_842daee19c_4
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l699_7be156771c_5
        value_19 = local_t2p_l700_7aaa304b72_6
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = local_t2p_l700_7aaa304b72_6
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 1.0, True)
        value_23 = unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_fn_7074__386000e3d3(state, value_9, value_10, value_11, value_13, value_15, value_17, value_18, value_20, value_22, True)
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_fn_7231__c9e3d62581 = False
def fn_vendor_cordis_src_events_ts_t2p_fn_7231__c9e3d62581(state, local_t2p_l701_5f794eb7c4_0, local_t2p_l702_aeca9e656a_1, local_t2p_l703_80f3c30de0_2, local_t2p_l704_98633b8250_3, local_t2p_l705_e7f5534963_4, local_t2p_l706_09657225a7_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_fn_7231__c9e3d62581"
    if not _by_value:
        local_t2p_l702_aeca9e656a_1 = local_t2p_l702_aeca9e656a_1._value if not local_t2p_l702_aeca9e656a_1._state else local_t2p_l702_aeca9e656a_1.get()
        local_t2p_l703_80f3c30de0_2 = local_t2p_l703_80f3c30de0_2._value if not local_t2p_l703_80f3c30de0_2._state else local_t2p_l703_80f3c30de0_2.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_fn_7231__c9e3d62581, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_fn_7231__c9e3d62581:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_events_ts_t2p_fn_7231__c9e3d62581 = True
    try:
        value_7 = True
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_7,))
        local_t2p_l707_808941561b_8 = value_8
        value_10 = local_t2p_l702_aeca9e656a_1
        value_11 = local_t2p_l707_808941561b_8
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_10, value_11, True)
        value_13 = local_t2p_l707_808941561b_8
        value_14 = value_13
        value_15 = value_14
        value_16 = local_t2p_l703_80f3c30de0_2
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16, True)
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_19 = _Vector([], 0)
        local_t2p_l708_5e30f2c0b4_19 = _Cell(value_19)
        value_21 = local_t2p_l708_5e30f2c0b4_19
        value_22 = value_21
        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_17, value_18, value_22, "dispose", True, True)
        return value_23
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_24
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_750_54f794f10d = False
def fn_vendor_cordis_src_events_ts_t2p_call_750_54f794f10d(state, local_t2p_l781_c47e86511d_0, local_t2p_l782_9fb05ece17_1, local_t2p_l783_2669cbf378_2, local_t2p_l784_c1f4f6aa18_3, local_t2p_l785_e1d90031cb_4, local_t2p_l786_6ad99cade3_5, local_t2p_l787_046bc2e8f1_6, local_t2p_l788_cc7389185a_7, local_t2p_l789_b9b5eeef75_8, local_t2p_l790_c854a6275b_9, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_750_54f794f10d"
    if not _by_value:
        local_t2p_l781_c47e86511d_0 = local_t2p_l781_c47e86511d_0._value if not local_t2p_l781_c47e86511d_0._state else local_t2p_l781_c47e86511d_0.get()
        local_t2p_l782_9fb05ece17_1 = local_t2p_l782_9fb05ece17_1._value if not local_t2p_l782_9fb05ece17_1._state else local_t2p_l782_9fb05ece17_1.get()
        local_t2p_l783_2669cbf378_2 = local_t2p_l783_2669cbf378_2._value if not local_t2p_l783_2669cbf378_2._state else local_t2p_l783_2669cbf378_2.get()
        local_t2p_l784_c1f4f6aa18_3 = local_t2p_l784_c1f4f6aa18_3._value if not local_t2p_l784_c1f4f6aa18_3._state else local_t2p_l784_c1f4f6aa18_3.get()
        local_t2p_l785_e1d90031cb_4 = local_t2p_l785_e1d90031cb_4._value if not local_t2p_l785_e1d90031cb_4._state else local_t2p_l785_e1d90031cb_4.get()
        local_t2p_l786_6ad99cade3_5 = local_t2p_l786_6ad99cade3_5._value if not local_t2p_l786_6ad99cade3_5._state else local_t2p_l786_6ad99cade3_5.get()
        local_t2p_l787_046bc2e8f1_6 = local_t2p_l787_046bc2e8f1_6._value if not local_t2p_l787_046bc2e8f1_6._state else local_t2p_l787_046bc2e8f1_6.get()
        local_t2p_l788_cc7389185a_7 = local_t2p_l788_cc7389185a_7._value if not local_t2p_l788_cc7389185a_7._state else local_t2p_l788_cc7389185a_7.get()
        local_t2p_l790_c854a6275b_9 = local_t2p_l790_c854a6275b_9._value if not local_t2p_l790_c854a6275b_9._state else local_t2p_l790_c854a6275b_9.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_750_54f794f10d, unit_97e3fc1394c8
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_750_54f794f10d:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_5 as unit_97e3fc1394c8
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_750_54f794f10d = True
    try:
        value_11 = local_t2p_l781_c47e86511d_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l782_9fb05ece17_1
        value_14 = local_t2p_l783_2669cbf378_2
        value_15 = local_t2p_l784_c1f4f6aa18_3
        value_16 = local_t2p_l785_e1d90031cb_4
        value_17 = local_t2p_l786_6ad99cade3_5
        value_18 = local_t2p_l790_c854a6275b_9
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l787_046bc2e8f1_6
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l788_cc7389185a_7
        value_23 = _Cell(value_22)
        value_24 = unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_fn_7500__b31b0af484(state, value_12, value_13, value_14, value_15, value_16, value_17, value_19, value_21, value_23, True)
        return value_24
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_EventsServic_de278f46fc = False
def fn_vendor_cordis_src_events_ts_EventsServic_de278f46fc(state):
    "Generated function: fn_vendor_cordis_src_events_ts_EventsServic_de278f46fc"
    global _linked_fn_vendor_cordis_src_events_ts_EventsServic_de278f46fc, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_EventsServic_de278f46fc:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_EventsServic_de278f46fc = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "EventsService", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
