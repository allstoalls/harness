# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_t2p_top_2321__b022e44a5a = False
def fn_vendor_cordis_src_fiber_ts_t2p_top_2321__b022e44a5a(state) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_top_2321__b022e44a5a"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_top_2321__b022e44a5a, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_adc6ddd27694, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_top_2321__b022e44a5a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_top_2321__b022e44a5a = True
    try:
        value_1 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l1_135d58562b_1 = value_1
        value_3 = local_t2p_l1_135d58562b_1
        value_4 = "defineProperty"
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_4,))
        value_6 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_3, value_5, True)
        local_t2p_l2_2f5406a576_6 = value_6
        value_8 = local_t2p_l1_135d58562b_1
        value_9 = local_t2p_l2_2f5406a576_6
        value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_8, value_9, True)
        local_t2p_l3_4724bf89c3_10 = value_10
        value_12 = local_t2p_l3_4724bf89c3_10
        value_13 = local_t2p_l1_135d58562b_1
        value_14 = local_t2p_l2_2f5406a576_6
        value_15 = state.global_vendor_cordis_src_fiber_ts_ValidationErr_64ec992c04
        value_15 = value_15._value if not value_15._state else value_15.get()
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_15, "ValidationError", True)
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "prototype", True)
        value_18 = _Cell(value_17)
        value_19 = state.global_vendor_cordis_src_fiber_ts_kValidationEr_f38983d647
        value_19 = value_19._value if not value_19._state else value_19.get()
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_19, "kValidationError", True)
        value_21 = _Cell(value_20)
        value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l4_683efe3e44_22 = value_22
        value_24 = local_t2p_l4_683efe3e44_22
        value_25 = True
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
        value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_24, "value", value_26, True)
        value_28 = local_t2p_l4_683efe3e44_22
        value_29 = value_28
        value_30 = _Cell(value_29)
        value_31 = _Vector([value_18, value_21, value_30], 3)
        local_t2p_l5_b0cb50bf84_31 = _Cell(value_31)
        value_33 = local_t2p_l5_b0cb50bf84_31
        value_34 = value_33
        value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_12, value_13, value_14, value_34, True)
        value_36 = value_35
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1342_9dee1feb74 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1342_9dee1feb74(state, local_t2p_l276_55f02fefb6_0, local_t2p_l277_0aa4415d08_1, local_t2p_l278_ed361bf816_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1342_9dee1feb74"
    if not _by_value:
        local_t2p_l276_55f02fefb6_0 = local_t2p_l276_55f02fefb6_0._value if not local_t2p_l276_55f02fefb6_0._state else local_t2p_l276_55f02fefb6_0.get()
        local_t2p_l277_0aa4415d08_1 = local_t2p_l277_0aa4415d08_1._value if not local_t2p_l277_0aa4415d08_1._state else local_t2p_l277_0aa4415d08_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1342_9dee1feb74, unit_46d50e75275d
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1342_9dee1feb74:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1342_9dee1feb74 = True
    try:
        value_4 = local_t2p_l276_55f02fefb6_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l277_0aa4415d08_1
        value_7 = unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_method_13_7069bcb447(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_510913f860 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_189_510913f860(state, local_t2p_l747_6887dac200_0, local_t2p_l748_c69dc87999_1, local_t2p_l749_43b5bcfde9_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_189_510913f860"
    if not _by_value:
        local_t2p_l747_6887dac200_0 = local_t2p_l747_6887dac200_0._value if not local_t2p_l747_6887dac200_0._state else local_t2p_l747_6887dac200_0.get()
        local_t2p_l748_c69dc87999_1 = local_t2p_l748_c69dc87999_1._value if not local_t2p_l748_c69dc87999_1._state else local_t2p_l748_c69dc87999_1.get()
        local_t2p_l749_43b5bcfde9_2 = local_t2p_l749_43b5bcfde9_2._value if not local_t2p_l749_43b5bcfde9_2._state else local_t2p_l749_43b5bcfde9_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_510913f860, unit_065c0f55de4e, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_510913f860:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_510913f860 = True
    try:
        value_4 = local_t2p_l749_43b5bcfde9_2
        value_5 = local_t2p_l747_6887dac200_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l748_c69dc87999_1
        value_8 = _Cell(value_7)
        def value_9(capture0, capture1):
            def invoke(argument2):
                return unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_189_65c70ef696(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _Cell(value_10)
                value_12 = capture1._value if not capture1._state else capture1.get()
                value_13 = _Cell(value_12)
                return value_9(value_11, value_13)
            return _Function(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_189_65c70ef696, invoke, clone, state._function_code(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_189_65c70ef696), (state, capture0, capture1,))
        value_14 = value_9(value_6, value_8)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2556_49767eae24 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2556_49767eae24(state, local_t2p_l1311_97e8d11cca_0, local_t2p_l1312_27ee713011_1, local_t2p_l1313_2e9ecc8816_2, local_t2p_l1314_037bf3f312_3, local_t2p_l1315_6d85839cc5_4, local_t2p_l1316_94b83c0777_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2556_49767eae24"
    if not _by_value:
        local_t2p_l1311_97e8d11cca_0 = local_t2p_l1311_97e8d11cca_0._value if not local_t2p_l1311_97e8d11cca_0._state else local_t2p_l1311_97e8d11cca_0.get()
        local_t2p_l1312_27ee713011_1 = local_t2p_l1312_27ee713011_1._value if not local_t2p_l1312_27ee713011_1._state else local_t2p_l1312_27ee713011_1.get()
        local_t2p_l1313_2e9ecc8816_2 = local_t2p_l1313_2e9ecc8816_2._value if not local_t2p_l1313_2e9ecc8816_2._state else local_t2p_l1313_2e9ecc8816_2.get()
        local_t2p_l1314_037bf3f312_3 = local_t2p_l1314_037bf3f312_3._value if not local_t2p_l1314_037bf3f312_3._state else local_t2p_l1314_037bf3f312_3.get()
        local_t2p_l1316_94b83c0777_5 = local_t2p_l1316_94b83c0777_5._value if not local_t2p_l1316_94b83c0777_5._state else local_t2p_l1316_94b83c0777_5.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2556_49767eae24, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2556_49767eae24:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2556_49767eae24 = True
    try:
        value_7 = local_t2p_l1311_97e8d11cca_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1312_27ee713011_1
        value_10 = local_t2p_l1316_94b83c0777_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1313_2e9ecc8816_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1314_037bf3f312_3
        value_15 = _Cell(value_14)
        value_16 = unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_fn_25563__1045146efa(state, value_8, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_cd93ed8953 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_cd93ed8953(state, local_t2p_l1429_2adeb15a29_0, local_t2p_l1430_1111e09a5c_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_cd93ed8953"
    if not _by_value:
        local_t2p_l1429_2adeb15a29_0 = local_t2p_l1429_2adeb15a29_0._value if not local_t2p_l1429_2adeb15a29_0._state else local_t2p_l1429_2adeb15a29_0.get()
        local_t2p_l1430_1111e09a5c_1 = local_t2p_l1430_1111e09a5c_1._value if not local_t2p_l1430_1111e09a5c_1._state else local_t2p_l1430_1111e09a5c_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_cd93ed8953, unit_514c3ba0a3be, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_cd93ed8953:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_cd93ed8953 = True
    try:
        value_3 = local_t2p_l1430_1111e09a5c_1
        value_4 = local_t2p_l1430_1111e09a5c_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "impl_25665", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "ctx", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "fiber", True)
        value_8 = local_t2p_l1430_1111e09a5c_1
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_8, True)
        value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_7, value_9, True)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_12, True)
        value_14 = local_t2p_l1430_1111e09a5c_1
        value_15 = local_t2p_l1429_2adeb15a29_0
        value_16 = _Cell(value_15)
        def value_17(capture0):
            def invoke(argument1):
                return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_c879c47f68(state, capture0, _Cell(argument1))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _Cell(value_18)
                return value_17(value_19)
            return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_c879c47f68, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_c879c47f68), (state, capture0,))
        value_20 = value_17(value_16)
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_291f68de27 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_291f68de27(state, local_t2p_l1431_9c67c33386_0, local_t2p_l1432_f66f0d12da_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_291f68de27"
    if not _by_value:
        local_t2p_l1431_9c67c33386_0 = local_t2p_l1431_9c67c33386_0._value if not local_t2p_l1431_9c67c33386_0._state else local_t2p_l1431_9c67c33386_0.get()
        local_t2p_l1432_f66f0d12da_1 = local_t2p_l1432_f66f0d12da_1._value if not local_t2p_l1432_f66f0d12da_1._state else local_t2p_l1432_f66f0d12da_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_291f68de27, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_291f68de27:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_291f68de27 = True
    try:
        value_3 = local_t2p_l1432_f66f0d12da_1
        value_4 = local_t2p_l1431_9c67c33386_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return fn_vendor_cordis_src_fiber_ts_t2p_async_255_cd93ed8953(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(fn_vendor_cordis_src_fiber_ts_t2p_async_255_cd93ed8953, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_async_255_cd93ed8953), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_60ec97601f = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_60ec97601f(state, local_t2p_l1447_d40dc0db3a_0, local_t2p_l1448_57f6fbc394_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_60ec97601f"
    if not _by_value:
        local_t2p_l1447_d40dc0db3a_0 = local_t2p_l1447_d40dc0db3a_0._value if not local_t2p_l1447_d40dc0db3a_0._state else local_t2p_l1447_d40dc0db3a_0.get()
        local_t2p_l1448_57f6fbc394_1 = local_t2p_l1448_57f6fbc394_1._value if not local_t2p_l1448_57f6fbc394_1._state else local_t2p_l1448_57f6fbc394_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_60ec97601f, unit_a0a667bbea49, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_60ec97601f:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_60ec97601f = True
    try:
        value_3 = local_t2p_l1448_57f6fbc394_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "impl_25665", "impl", False, True)
        value_5 = local_t2p_l1448_57f6fbc394_1
        value_6 = local_t2p_l1447_d40dc0db3a_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_255_04385d6e0b(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_255_04385d6e0b, invoke, clone, state._function_code(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_255_04385d6e0b), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_c2a293c10d = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_c2a293c10d(state, local_t2p_l1455_12aa55b642_0, local_t2p_l1456_c9ca9afa10_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_c2a293c10d"
    if not _by_value:
        local_t2p_l1455_12aa55b642_0 = local_t2p_l1455_12aa55b642_0._value if not local_t2p_l1455_12aa55b642_0._state else local_t2p_l1455_12aa55b642_0.get()
        local_t2p_l1456_c9ca9afa10_1 = local_t2p_l1456_c9ca9afa10_1._value if not local_t2p_l1456_c9ca9afa10_1._state else local_t2p_l1456_c9ca9afa10_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_c2a293c10d, unit_514c3ba0a3be, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_c2a293c10d:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_c2a293c10d = True
    try:
        value_3 = local_t2p_l1456_c9ca9afa10_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "oldEpoch_25798", "oldEpoch", False, True)
        value_5 = local_t2p_l1456_c9ca9afa10_1
        value_6 = local_t2p_l1455_12aa55b642_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_6ff46cfd5d(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_6ff46cfd5d, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_6ff46cfd5d), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_ba00f8912b = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_ba00f8912b(state, local_t2p_l1502_4282b984c5_0, local_t2p_l1503_c15165fe78_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_ba00f8912b"
    if not _by_value:
        local_t2p_l1502_4282b984c5_0 = local_t2p_l1502_4282b984c5_0._value if not local_t2p_l1502_4282b984c5_0._state else local_t2p_l1502_4282b984c5_0.get()
        local_t2p_l1503_c15165fe78_1 = local_t2p_l1503_c15165fe78_1._value if not local_t2p_l1503_c15165fe78_1._state else local_t2p_l1503_c15165fe78_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_ba00f8912b, unit_4d00454b338b, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_ba00f8912b:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_ba00f8912b = True
    try:
        value_3 = local_t2p_l1503_c15165fe78_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "impl_27854", True)
        local_t2p_l1504_5bcf5dec1c_4 = value_4
        value_6 = local_t2p_l1504_5bcf5dec1c_4
        value_7 = "release"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l1505_d5ef840ef8_9 = value_9
        value_11 = local_t2p_l1504_5bcf5dec1c_4
        value_12 = local_t2p_l1505_d5ef840ef8_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l1506_64be332e84_13 = value_13
        value_15 = local_t2p_l1506_64be332e84_13
        value_16 = value_15.tag
        value_17 = value_16 == 0
        value_18 = value_17
        if not value_17:
            value_19 = local_t2p_l1506_64be332e84_13
            value_20 = value_19.tag
            value_21 = value_20 == 1
            value_18 = value_21
        if value_18:
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_22 = value_23
        else:
            value_24 = local_t2p_l1506_64be332e84_13
            value_25 = local_t2p_l1504_5bcf5dec1c_4
            value_26 = local_t2p_l1505_d5ef840ef8_9
            value_27 = _Vector([], 0)
            local_t2p_l1507_9728d5a870_27 = _Cell(value_27)
            value_29 = local_t2p_l1507_9728d5a870_27
            value_30 = value_29
            value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_24, value_25, value_26, value_30, True)
            value_22 = value_31
        value_32 = value_22
        value_33 = local_t2p_l1503_c15165fe78_1
        value_34 = local_t2p_l1502_4282b984c5_0
        value_35 = _Cell(value_34)
        def value_36(capture0):
            def invoke(argument1):
                return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_265_eeff1120e8(state, capture0, _Cell(argument1))
            def clone():
                value_37 = capture0._value if not capture0._state else capture0.get()
                value_38 = _Cell(value_37)
                return value_36(value_38)
            return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_265_eeff1120e8, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_265_eeff1120e8), (state, capture0,))
        value_39 = value_36(value_35)
        value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_33, value_39, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_30128__b26d0a758a = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_30128__b26d0a758a(state, local_t2p_l1824_952d32cf88_0, local_t2p_l1825_e924b29b3d_1, local_t2p_l1826_6cd1953177_2, local_t2p_l1827_f7662526a7_3, local_t2p_l1828_cf725f22ef_4, local_t2p_l1829_2c9532b21a_5, local_t2p_l1830_6c6df83558_6, local_t2p_l1831_e26e602319_7, local_t2p_l1832_71b22adde8_8, local_t2p_l1833_9d67f16946_9, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_30128__b26d0a758a"
    if not _by_value:
        local_t2p_l1825_e924b29b3d_1 = local_t2p_l1825_e924b29b3d_1._value if not local_t2p_l1825_e924b29b3d_1._state else local_t2p_l1825_e924b29b3d_1.get()
        local_t2p_l1826_6cd1953177_2 = local_t2p_l1826_6cd1953177_2._value if not local_t2p_l1826_6cd1953177_2._state else local_t2p_l1826_6cd1953177_2.get()
        local_t2p_l1827_f7662526a7_3 = local_t2p_l1827_f7662526a7_3._value if not local_t2p_l1827_f7662526a7_3._state else local_t2p_l1827_f7662526a7_3.get()
        local_t2p_l1828_cf725f22ef_4 = local_t2p_l1828_cf725f22ef_4._value if not local_t2p_l1828_cf725f22ef_4._state else local_t2p_l1828_cf725f22ef_4.get()
        local_t2p_l1829_2c9532b21a_5 = local_t2p_l1829_2c9532b21a_5._value if not local_t2p_l1829_2c9532b21a_5._state else local_t2p_l1829_2c9532b21a_5.get()
        local_t2p_l1830_6c6df83558_6 = local_t2p_l1830_6c6df83558_6._value if not local_t2p_l1830_6c6df83558_6._state else local_t2p_l1830_6c6df83558_6.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_30128__b26d0a758a, unit_4d89f1d7a209, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_30128__b26d0a758a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_30128__b26d0a758a = True
    try:
        value_11 = local_t2p_l1830_6c6df83558_6
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11, True)
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12, True)
        value_14 = not (value_13)
        value_15 = value_14
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
        local_t2p_l1834_3aa752bfd6_16 = _Cell(value_16)
        while True:
            value_18 = True
            if not value_18:
                break
            try:
                value_19 = local_t2p_l1834_3aa752bfd6_16._value if not local_t2p_l1834_3aa752bfd6_16._state else local_t2p_l1834_3aa752bfd6_16.get()
                value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
                if value_20:
                    value_21 = local_t2p_l1825_e924b29b3d_1
                    value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_21, True)
                    value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "isDisposed", True)
                    value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_23, True)
                    value_25 = not (value_24)
                    value_26 = value_25
                    value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
                    local_t2p_l1834_3aa752bfd6_16._value = value_27
                    local_t2p_l1834_3aa752bfd6_16._state = 0
                else:
                    raise _Break()
                value_28 = local_t2p_l1834_3aa752bfd6_16._value if not local_t2p_l1834_3aa752bfd6_16._state else local_t2p_l1834_3aa752bfd6_16.get()
                value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_28, True)
                if value_29:
                    value_30 = local_t2p_l1825_e924b29b3d_1
                    value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30, True)
                    value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_31, "_configRevision", True)
                    value_33 = local_t2p_l1827_f7662526a7_3
                    value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_33, True)
                    value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_32, value_34, True)
                    value_36 = value_35
                    value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_36,))
                    local_t2p_l1834_3aa752bfd6_16._value = value_37
                    local_t2p_l1834_3aa752bfd6_16._state = 0
                else:
                    raise _Break()
                value_38 = local_t2p_l1834_3aa752bfd6_16._value if not local_t2p_l1834_3aa752bfd6_16._state else local_t2p_l1834_3aa752bfd6_16.get()
                value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_38, True)
                if value_39:
                    value_40 = local_t2p_l1825_e924b29b3d_1
                    value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40, True)
                    value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_41, "_runner", True)
                    value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, "epoch", True)
                    value_44 = local_t2p_l1828_cf725f22ef_4
                    value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44, True)
                    value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_43, value_45, True)
                    value_47 = value_46
                    value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_47,))
                    local_t2p_l1834_3aa752bfd6_16._value = value_48
                    local_t2p_l1834_3aa752bfd6_16._state = 0
                else:
                    raise _Break()
                value_49 = local_t2p_l1834_3aa752bfd6_16._value if not local_t2p_l1834_3aa752bfd6_16._state else local_t2p_l1834_3aa752bfd6_16.get()
                value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_49, True)
                if value_50:
                    value_51 = local_t2p_l1825_e924b29b3d_1
                    value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51, True)
                    value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_52, "committed", True)
                    value_54 = local_t2p_l1829_2c9532b21a_5
                    value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
                    value_56 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_53, value_55, True)
                    value_57 = value_56
                    value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_57,))
                    local_t2p_l1834_3aa752bfd6_16._value = value_58
                    local_t2p_l1834_3aa752bfd6_16._state = 0
                else:
                    raise _Break()
                raise _Break()
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_59 = local_t2p_l1834_3aa752bfd6_16._value if not local_t2p_l1834_3aa752bfd6_16._state else local_t2p_l1834_3aa752bfd6_16.get()
        value_60 = value_59
        value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_60, True)
        if value_61:
            value_62 = local_t2p_l1825_e924b29b3d_1
            value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_62, True)
            local_t2p_l1835_90b486be38_63 = value_63
            value_65 = "_effectiveConfig"
            value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
            local_t2p_l1836_728bf8f32b_66 = value_66
            value_68 = local_t2p_l1826_6cd1953177_2
            value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68, True)
            local_t2p_l1837_6226aaa3da_69 = value_69
            value_71 = local_t2p_l1835_90b486be38_63
            value_72 = local_t2p_l1836_728bf8f32b_66
            value_73 = local_t2p_l1837_6226aaa3da_69
            value_74 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_71, value_72, value_73, True, True)
            value_75 = local_t2p_l1837_6226aaa3da_69
            value_76 = value_75
            value_77 = value_76
        else:
            pass
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_78
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_b378381b24 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_103_b378381b24(state, local_t2p_l2013_55024c2d40_0, local_t2p_l2014_0259681da8_1, local_t2p_l2015_5f0ad967f0_2, local_t2p_l2016_ca709060e8_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_103_b378381b24"
    if not _by_value:
        local_t2p_l2013_55024c2d40_0 = local_t2p_l2013_55024c2d40_0._value if not local_t2p_l2013_55024c2d40_0._state else local_t2p_l2013_55024c2d40_0.get()
        local_t2p_l2014_0259681da8_1 = local_t2p_l2014_0259681da8_1._value if not local_t2p_l2014_0259681da8_1._state else local_t2p_l2014_0259681da8_1.get()
        local_t2p_l2015_5f0ad967f0_2 = local_t2p_l2015_5f0ad967f0_2._value if not local_t2p_l2015_5f0ad967f0_2._state else local_t2p_l2015_5f0ad967f0_2.get()
        local_t2p_l2016_ca709060e8_3 = local_t2p_l2016_ca709060e8_3._value if not local_t2p_l2016_ca709060e8_3._state else local_t2p_l2016_ca709060e8_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_b378381b24, unit_2f3b6f3333d2, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_adc6ddd27694, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_b378381b24:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_b378381b24 = True
    try:
        value_5 = local_t2p_l2016_ca709060e8_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_5, True)
        local_t2p_l2017_f3861869a8_6 = value_6
        value_8 = local_t2p_l2017_f3861869a8_6
        value_9 = "_setEpoch"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l2018_b7ee36701f_11 = value_11
        value_13 = local_t2p_l2017_f3861869a8_6
        value_14 = local_t2p_l2018_b7ee36701f_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l2019_15fb981a03_15 = value_15
        value_17 = local_t2p_l2019_15fb981a03_15
        value_18 = local_t2p_l2017_f3861869a8_6
        value_19 = local_t2p_l2018_b7ee36701f_11
        value_20 = state.global_vendor_cordis_src_fiber_ts_INACTIVE_6974_26baace0fb
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_20, "INACTIVE", True)
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l2020_a4e788f130_23 = _Cell(value_23)
        value_25 = local_t2p_l2020_a4e788f130_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_26, True)
        value_28 = value_27
        value_29 = local_t2p_l2016_ca709060e8_3
        value_30 = local_t2p_l2013_55024c2d40_0
        value_31 = _Cell(value_30)
        value_32 = local_t2p_l2014_0259681da8_1
        value_33 = _Cell(value_32)
        value_34 = local_t2p_l2015_5f0ad967f0_2
        value_35 = _Cell(value_34)
        def value_36(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_103_e973cbc1cf(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_37 = capture0._value if not capture0._state else capture0.get()
                value_38 = _storage._copy_e18b50ad06c684(value_37, True)
                value_39 = _Cell(value_38)
                value_40 = capture1._value if not capture1._state else capture1.get()
                value_41 = _storage._copy_e18b50ad06c684(value_40, True)
                value_42 = _Cell(value_41)
                value_43 = capture2._value if not capture2._state else capture2.get()
                value_44 = _Cell(value_43)
                return value_36(value_39, value_42, value_44)
            return _Function(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_103_e973cbc1cf, invoke, clone, state._function_code(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_103_e973cbc1cf), (state, capture0, capture1, capture2,))
        value_45 = value_36(value_31, value_33, value_35)
        value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_29, value_45, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_182abf1306 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_vend_182abf1306(state, local_t2p_l2054_6957ba8b43_0, local_t2p_l2055_903339b70d_1, local_t2p_l2056_5152425bb9_2, local_t2p_l2057_144e9cf091_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_vend_182abf1306"
    if not _by_value:
        local_t2p_l2054_6957ba8b43_0 = local_t2p_l2054_6957ba8b43_0._value if not local_t2p_l2054_6957ba8b43_0._state else local_t2p_l2054_6957ba8b43_0.get()
        local_t2p_l2055_903339b70d_1 = local_t2p_l2055_903339b70d_1._value if not local_t2p_l2055_903339b70d_1._state else local_t2p_l2055_903339b70d_1.get()
        local_t2p_l2057_144e9cf091_3 = local_t2p_l2057_144e9cf091_3._value if not local_t2p_l2057_144e9cf091_3._state else local_t2p_l2057_144e9cf091_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_182abf1306, unit_51fda80c043a, unit_60fbd6d9aa40
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_182abf1306:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_182abf1306 = True
    try:
        value_5 = local_t2p_l2055_903339b70d_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2057_144e9cf091_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2054_6957ba8b43_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2057_144e9cf091_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2057_144e9cf091_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_emitPluginDis_37d7e36463(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_12344__d2eb8bcbc8 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_12344__d2eb8bcbc8(state, local_t2p_l2123_8a9aa65f75_0, local_t2p_l2124_0126ad29f4_1, local_t2p_l2125_8e365ce96a_2, local_t2p_l2126_883c1cfee5_3, local_t2p_l2127_9e69c2e225_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_12344__d2eb8bcbc8"
    if not _by_value:
        local_t2p_l2124_0126ad29f4_1 = local_t2p_l2124_0126ad29f4_1._value if not local_t2p_l2124_0126ad29f4_1._state else local_t2p_l2124_0126ad29f4_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_12344__d2eb8bcbc8, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_12344__d2eb8bcbc8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_12344__d2eb8bcbc8 = True
    try:
        value_6 = local_t2p_l2124_0126ad29f4_1
        local_t2p_l2128_b9cd7f34da_6 = value_6
        value_8 = local_t2p_l2128_b9cd7f34da_6
        value_9 = "restart"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l2129_037c0c526d_11 = value_11
        value_13 = local_t2p_l2128_b9cd7f34da_6
        value_14 = local_t2p_l2129_037c0c526d_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l2130_58ab0aff0d_15 = value_15
        value_17 = local_t2p_l2130_58ab0aff0d_15
        value_18 = local_t2p_l2128_b9cd7f34da_6
        value_19 = local_t2p_l2129_037c0c526d_11
        value_20 = _Vector([], 0)
        local_t2p_l2131_81d0144348_20 = _Cell(value_20)
        value_22 = local_t2p_l2131_81d0144348_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_23, True)
        value_25 = value_24
        return value_25
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cordis_src_fiber_ts_t2p_call_1234_a83f492f66(state, local_t2p_l2132_a3de062bdb_0, local_t2p_l2133_a1f614e70a_1, local_t2p_l2134_d72e05915b_2, local_t2p_l2135_a8c0a85d66_3, local_t2p_l2136_a5b7911545_4, local_t2p_l2137_bb41b57ae8_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1234_a83f492f66"
    if not _by_value:
        local_t2p_l2132_a3de062bdb_0 = local_t2p_l2132_a3de062bdb_0._value if not local_t2p_l2132_a3de062bdb_0._state else local_t2p_l2132_a3de062bdb_0.get()
        local_t2p_l2133_a1f614e70a_1 = local_t2p_l2133_a1f614e70a_1._value if not local_t2p_l2133_a1f614e70a_1._state else local_t2p_l2133_a1f614e70a_1.get()
        local_t2p_l2134_d72e05915b_2 = local_t2p_l2134_d72e05915b_2._value if not local_t2p_l2134_d72e05915b_2._state else local_t2p_l2134_d72e05915b_2.get()
        local_t2p_l2135_a8c0a85d66_3 = local_t2p_l2135_a8c0a85d66_3._value if not local_t2p_l2135_a8c0a85d66_3._state else local_t2p_l2135_a8c0a85d66_3.get()
        local_t2p_l2137_bb41b57ae8_5 = local_t2p_l2137_bb41b57ae8_5._value if not local_t2p_l2137_bb41b57ae8_5._state else local_t2p_l2137_bb41b57ae8_5.get()
    try:
        value_7 = local_t2p_l2132_a3de062bdb_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2133_a1f614e70a_1
        value_10 = local_t2p_l2137_bb41b57ae8_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l2134_d72e05915b_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l2135_a8c0a85d66_3
        value_15 = _Cell(value_14)
        value_16 = fn_vendor_cordis_src_fiber_ts_t2p_fn_12344__d2eb8bcbc8(state, value_8, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value
