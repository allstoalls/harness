# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_ff0bcde348 = False
def fn_vendor_loader_src_config_tree_ts_t2p_gen_ff0bcde348(state, local_t2p_l116_1b5eaeac14_0, local_t2p_l117_eddef7ff3e_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_gen_ff0bcde348"
    if not _by_value:
        local_t2p_l116_1b5eaeac14_0 = local_t2p_l116_1b5eaeac14_0._value if not local_t2p_l116_1b5eaeac14_0._state else local_t2p_l116_1b5eaeac14_0.get()
        local_t2p_l117_eddef7ff3e_1 = local_t2p_l117_eddef7ff3e_1._value if not local_t2p_l117_eddef7ff3e_1._state else local_t2p_l117_eddef7ff3e_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_ff0bcde348, unit_a28d0c353178, unit_ebc3f4144a38
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_ff0bcde348:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_4 as unit_ebc3f4144a38
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_ff0bcde348 = True
    try:
        value_3 = local_t2p_l117_eddef7ff3e_1
        value_4 = local_t2p_l116_1b5eaeac14_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_gen_e6e0aaac68(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_gen_e6e0aaac68, invoke, clone, state._function_code(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_gen_e6e0aaac68), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_c46c57aa8c = False
def fn_vendor_loader_src_config_tree_ts_t2p_gen_c46c57aa8c(state, local_t2p_l124_90f030d837_0, local_t2p_l125_dfc203f750_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_gen_c46c57aa8c"
    if not _by_value:
        local_t2p_l124_90f030d837_0 = local_t2p_l124_90f030d837_0._value if not local_t2p_l124_90f030d837_0._state else local_t2p_l124_90f030d837_0.get()
        local_t2p_l125_dfc203f750_1 = local_t2p_l125_dfc203f750_1._value if not local_t2p_l125_dfc203f750_1._state else local_t2p_l125_dfc203f750_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_c46c57aa8c, unit_015e0cf98f5c, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_c46c57aa8c:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_a as unit_015e0cf98f5c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_c46c57aa8c = True
    try:
        value_3 = local_t2p_l125_dfc203f750_1
        value_4 = local_t2p_l125_dfc203f750_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, value_3, value_5, "", True)
        value_7 = local_t2p_l125_dfc203f750_1
        value_8 = local_t2p_l124_90f030d837_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_gen_59d36b4888(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_gen_59d36b4888, invoke, clone, state._function_code(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_gen_59d36b4888), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_fce0a3d9ec = False
def fn_vendor_loader_src_config_tree_ts_t2p_gen_fce0a3d9ec(state, local_t2p_l138_ca7e7b6362_0, local_t2p_l139_5521bc3a57_1, local_t2p_l140_e536a2cffc_2, local_t2p_l141_870182163f_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_gen_fce0a3d9ec"
    if not _by_value:
        local_t2p_l138_ca7e7b6362_0 = local_t2p_l138_ca7e7b6362_0._value if not local_t2p_l138_ca7e7b6362_0._state else local_t2p_l138_ca7e7b6362_0.get()
        local_t2p_l139_5521bc3a57_1 = local_t2p_l139_5521bc3a57_1._value if not local_t2p_l139_5521bc3a57_1._state else local_t2p_l139_5521bc3a57_1.get()
        local_t2p_l140_e536a2cffc_2 = local_t2p_l140_e536a2cffc_2._value if not local_t2p_l140_e536a2cffc_2._state else local_t2p_l140_e536a2cffc_2.get()
        local_t2p_l141_870182163f_3 = local_t2p_l141_870182163f_3._value if not local_t2p_l141_870182163f_3._state else local_t2p_l141_870182163f_3.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_fce0a3d9ec, unit_76d469c7caf5, unit_9c1b629d12e9, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_fce0a3d9ec:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_2 as unit_76d469c7caf5
        from pcc_js.runtime.units.runtime_source import generator_efec86af95 as unit_9c1b629d12e9
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_fce0a3d9ec = True
    try:
        value_5 = local_t2p_l140_e536a2cffc_2
        value_6 = local_t2p_l141_870182163f_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_5, value_6, True)
        local_t2p_l142_7614050236_7 = value_7
        value_9 = local_t2p_l139_5521bc3a57_1
        value_10 = local_t2p_l142_7614050236_7
        value_11 = local_t2p_l138_ca7e7b6362_0
        value_12 = _Cell(value_11)
        def value_13(capture0):
            def invoke(argument1):
                return unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_gen_7da1135312(state, capture0, _Cell(argument1))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                return value_13(value_15)
            return _Function(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_gen_7da1135312, invoke, clone, state._function_code(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_gen_7da1135312), (state, capture0,))
        value_16 = value_13(value_12)
        value_17 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_jsGeneratorStart_733_ce8b76aeb4(state, value_9, value_10, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_9253ba7154 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_9253ba7154(state, local_t2p_l173_06567c6827_0, local_t2p_l174_40543aba3e_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_9253ba7154"
    if not _by_value:
        local_t2p_l174_40543aba3e_1 = local_t2p_l174_40543aba3e_1._value if not local_t2p_l174_40543aba3e_1._state else local_t2p_l174_40543aba3e_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_9253ba7154, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_9253ba7154:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_9253ba7154 = True
    try:
        value_3 = local_t2p_l174_40543aba3e_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_160813aa3a = False
def fn_vendor_loader_src_config_tree_ts_t2p_cal_160813aa3a(state, local_t2p_l268_7121389634_0, local_t2p_l269_2fffba3d24_1, local_t2p_l270_e75ef8568a_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_cal_160813aa3a"
    if not _by_value:
        local_t2p_l268_7121389634_0 = local_t2p_l268_7121389634_0._value if not local_t2p_l268_7121389634_0._state else local_t2p_l268_7121389634_0.get()
        local_t2p_l269_2fffba3d24_1 = local_t2p_l269_2fffba3d24_1._value if not local_t2p_l269_2fffba3d24_1._state else local_t2p_l269_2fffba3d24_1.get()
        local_t2p_l270_e75ef8568a_2 = local_t2p_l270_e75ef8568a_2._value if not local_t2p_l270_e75ef8568a_2._state else local_t2p_l270_e75ef8568a_2.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_160813aa3a, unit_0562ff66fac8, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_160813aa3a:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_7 as unit_0562ff66fac8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_160813aa3a = True
    try:
        value_4 = local_t2p_l268_7121389634_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l269_2fffba3d24_1
        value_7 = local_t2p_l270_e75ef8568a_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_met_916a47c240(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5fd9a39478 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_5fd9a39478(state, local_t2p_l296_e9b6d1fa5b_0, local_t2p_l297_2848b409cc_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_5fd9a39478"
    if not _by_value:
        local_t2p_l296_e9b6d1fa5b_0 = local_t2p_l296_e9b6d1fa5b_0._value if not local_t2p_l296_e9b6d1fa5b_0._state else local_t2p_l296_e9b6d1fa5b_0.get()
        local_t2p_l297_2848b409cc_1 = local_t2p_l297_2848b409cc_1._value if not local_t2p_l297_2848b409cc_1._state else local_t2p_l297_2848b409cc_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5fd9a39478, unit_3e7029cebb62, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5fd9a39478:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_0 as unit_3e7029cebb62
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5fd9a39478 = True
    try:
        value_3 = local_t2p_l297_2848b409cc_1
        value_4 = local_t2p_l297_2848b409cc_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "group_5563", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "tree", True)
        local_t2p_l298_485020c907_6 = value_6
        value_8 = local_t2p_l298_485020c907_6
        value_9 = "ensureId"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l299_75376850f1_11 = value_11
        value_13 = local_t2p_l298_485020c907_6
        value_14 = local_t2p_l299_75376850f1_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l300_5837fcac6d_15 = value_15
        value_17 = local_t2p_l300_5837fcac6d_15
        value_18 = local_t2p_l298_485020c907_6
        value_19 = local_t2p_l299_75376850f1_11
        value_20 = local_t2p_l297_2848b409cc_1
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_20, "options_5465", True)
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l301_ffbfeb1fe0_23 = _Cell(value_23)
        value_25 = local_t2p_l301_ffbfeb1fe0_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_26, True)
        value_28 = value_27
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_28, True)
        value_30 = local_t2p_l297_2848b409cc_1
        value_31 = local_t2p_l296_e9b6d1fa5b_0
        value_32 = _Cell(value_31)
        def value_33(capture0):
            def invoke(argument1):
                return unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_282457534b(state, capture0, _Cell(argument1))
            def clone():
                value_34 = capture0._value if not capture0._state else capture0.get()
                value_35 = _Cell(value_34)
                return value_33(value_35)
            return _Function(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_282457534b, invoke, clone, state._function_code(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_282457534b), (state, capture0,))
        value_36 = value_33(value_32)
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_36, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_70b4b8253f = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_70b4b8253f(state, local_t2p_l449_a4336b834a_0, local_t2p_l450_ac16e4845a_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_70b4b8253f"
    if not _by_value:
        local_t2p_l449_a4336b834a_0 = local_t2p_l449_a4336b834a_0._value if not local_t2p_l449_a4336b834a_0._state else local_t2p_l449_a4336b834a_0.get()
        local_t2p_l450_ac16e4845a_1 = local_t2p_l450_ac16e4845a_1._value if not local_t2p_l450_ac16e4845a_1._state else local_t2p_l450_ac16e4845a_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_70b4b8253f, unit_285ef597c7ac, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_70b4b8253f:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_8 as unit_285ef597c7ac
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_70b4b8253f = True
    try:
        value_3 = local_t2p_l450_ac16e4845a_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "member_7278", "member", False, True)
        value_5 = local_t2p_l450_ac16e4845a_1
        value_6 = local_t2p_l449_a4336b834a_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_d1f11e6e80(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_d1f11e6e80, invoke, clone, state._function_code(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_d1f11e6e80), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c379a1eb93 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_c379a1eb93(state, local_t2p_l469_aa49a37ac2_0, local_t2p_l470_0dc2b312c2_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_c379a1eb93"
    if not _by_value:
        local_t2p_l470_0dc2b312c2_1 = local_t2p_l470_0dc2b312c2_1._value if not local_t2p_l470_0dc2b312c2_1._state else local_t2p_l470_0dc2b312c2_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c379a1eb93, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c379a1eb93:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c379a1eb93 = True
    try:
        value_3 = local_t2p_l470_0dc2b312c2_1
        value_4 = local_t2p_l470_0dc2b312c2_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_3, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_dfe8166eac = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_dfe8166eac(state, local_t2p_l487_b0a398fc1c_0, local_t2p_l488_78b76163f2_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_dfe8166eac"
    if not _by_value:
        local_t2p_l487_b0a398fc1c_0 = local_t2p_l487_b0a398fc1c_0._value if not local_t2p_l487_b0a398fc1c_0._state else local_t2p_l487_b0a398fc1c_0.get()
        local_t2p_l488_78b76163f2_1 = local_t2p_l488_78b76163f2_1._value if not local_t2p_l488_78b76163f2_1._state else local_t2p_l488_78b76163f2_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_dfe8166eac, unit_11f35dc89608, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_dfe8166eac:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_3 as unit_11f35dc89608
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_dfe8166eac = True
    try:
        value_3 = local_t2p_l488_78b76163f2_1
        value_4 = local_t2p_l488_78b76163f2_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "member_6815", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "options", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_6, True)
        value_8 = local_t2p_l488_78b76163f2_1
        value_9 = local_t2p_l487_b0a398fc1c_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_33eb06f6b8(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_33eb06f6b8, invoke, clone, state._function_code(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_33eb06f6b8), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_be792a3fb7 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_be792a3fb7(state, local_t2p_l491_126243e8fb_0, local_t2p_l492_e3178678e3_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_be792a3fb7"
    if not _by_value:
        local_t2p_l491_126243e8fb_0 = local_t2p_l491_126243e8fb_0._value if not local_t2p_l491_126243e8fb_0._state else local_t2p_l491_126243e8fb_0.get()
        local_t2p_l492_e3178678e3_1 = local_t2p_l492_e3178678e3_1._value if not local_t2p_l492_e3178678e3_1._state else local_t2p_l492_e3178678e3_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_be792a3fb7, unit_3839177a7474, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_be792a3fb7:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_b as unit_3839177a7474
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_be792a3fb7 = True
    try:
        value_3 = local_t2p_l492_e3178678e3_1
        value_4 = local_t2p_l492_e3178678e3_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "member_6815", value_5, True)
        value_7 = local_t2p_l492_e3178678e3_1
        value_8 = local_t2p_l491_126243e8fb_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_ac21c5ab8d(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_ac21c5ab8d, invoke, clone, state._function_code(unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_ac21c5ab8d), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b9963d0a96 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_b9963d0a96(state, local_t2p_l503_ed16e6bea3_0, local_t2p_l504_6040cb87d3_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_b9963d0a96"
    if not _by_value:
        local_t2p_l503_ed16e6bea3_0 = local_t2p_l503_ed16e6bea3_0._value if not local_t2p_l503_ed16e6bea3_0._state else local_t2p_l503_ed16e6bea3_0.get()
        local_t2p_l504_6040cb87d3_1 = local_t2p_l504_6040cb87d3_1._value if not local_t2p_l504_6040cb87d3_1._state else local_t2p_l504_6040cb87d3_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b9963d0a96, unit_11f35dc89608, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b9963d0a96:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_3 as unit_11f35dc89608
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b9963d0a96 = True
    try:
        value_3 = local_t2p_l504_6040cb87d3_1
        value_4 = local_t2p_l504_6040cb87d3_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "moved_6740", value_5, True)
        value_7 = local_t2p_l504_6040cb87d3_1
        value_8 = local_t2p_l503_ed16e6bea3_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_1ff288f62c(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_1ff288f62c, invoke, clone, state._function_code(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_1ff288f62c), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f705ab3ce6 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_f705ab3ce6(state, local_t2p_l638_6444e06f1d_0, local_t2p_l639_d53044111a_1, local_t2p_l640_85f8367caa_2, local_t2p_l641_85da2fe7a1_3, local_t2p_l642_998f1173c8_4, local_t2p_l643_9b82357b6d_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_f705ab3ce6"
    if not _by_value:
        local_t2p_l638_6444e06f1d_0 = local_t2p_l638_6444e06f1d_0._value if not local_t2p_l638_6444e06f1d_0._state else local_t2p_l638_6444e06f1d_0.get()
        local_t2p_l639_d53044111a_1 = local_t2p_l639_d53044111a_1._value if not local_t2p_l639_d53044111a_1._state else local_t2p_l639_d53044111a_1.get()
        local_t2p_l640_85f8367caa_2 = local_t2p_l640_85f8367caa_2._value if not local_t2p_l640_85f8367caa_2._state else local_t2p_l640_85f8367caa_2.get()
        local_t2p_l641_85da2fe7a1_3 = local_t2p_l641_85da2fe7a1_3._value if not local_t2p_l641_85da2fe7a1_3._state else local_t2p_l641_85da2fe7a1_3.get()
        local_t2p_l642_998f1173c8_4 = local_t2p_l642_998f1173c8_4._value if not local_t2p_l642_998f1173c8_4._state else local_t2p_l642_998f1173c8_4.get()
        local_t2p_l643_9b82357b6d_5 = local_t2p_l643_9b82357b6d_5._value if not local_t2p_l643_9b82357b6d_5._state else local_t2p_l643_9b82357b6d_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f705ab3ce6, unit_083d643c8e34, unit_11f35dc89608, unit_285ef597c7ac, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f705ab3ce6:
        from pcc_js.runtime.units.runtime_source import source_import_4de96d46a3 as unit_083d643c8e34
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_3 as unit_11f35dc89608
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_8 as unit_285ef597c7ac
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f705ab3ce6 = True
    try:
        value_7 = local_t2p_l643_9b82357b6d_5
        value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "URL", True, True)
        value_9 = local_t2p_l639_d53044111a_1
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l643_9b82357b6d_5
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_12, True)
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "ctx", True)
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "baseUrl", True)
        value_16 = _Cell(value_15)
        value_17 = _Vector([value_11, value_16], 2)
        local_t2p_l644_1fb6468999_17 = _Cell(value_17)
        value_19 = local_t2p_l644_1fb6468999_17
        value_20 = value_19
        value_21 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_8, value_20, True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "href", True)
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        def value_24():
            def invoke(argument0, argument1):
                return unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_imp_7b59f58000(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_24()
            return _Function(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_imp_7b59f58000, invoke, clone, state._function_code(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_imp_7b59f58000), (state, ))
        value_25 = value_24()
        value_26 = unit_083d643c8e34.fn_t2p_rt_import_ts_jsImportCall_1378____2fb38db9d4(state, value_22, value_23, value_25, True)
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_7, value_26, True)
        value_28 = local_t2p_l643_9b82357b6d_5
        value_29 = local_t2p_l638_6444e06f1d_0
        value_30 = _Cell(value_29)
        value_31 = local_t2p_l639_d53044111a_1
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l640_85f8367caa_2
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l641_85da2fe7a1_3
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l642_998f1173c8_4
        value_38 = _Cell(value_37)
        def value_39(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_df9c35d670(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_40 = capture0._value if not capture0._state else capture0.get()
                value_41 = _storage._copy_e18b50ad06c684(value_40, True)
                value_42 = _Cell(value_41)
                value_43 = capture1._value if not capture1._state else capture1.get()
                value_44 = _Cell(value_43)
                value_45 = capture2._value if not capture2._state else capture2.get()
                value_46 = _Cell(value_45)
                value_47 = capture3._value if not capture3._state else capture3.get()
                value_48 = _Cell(value_47)
                value_49 = capture4._value if not capture4._state else capture4.get()
                value_50 = _Cell(value_49)
                return value_39(value_42, value_44, value_46, value_48, value_50)
            return _Function(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_df9c35d670, invoke, clone, state._function_code(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_df9c35d670), (state, capture0, capture1, capture2, capture3, capture4,))
        value_51 = value_39(value_30, value_32, value_34, value_36, value_38)
        value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_51, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_4cfd7e3f77 = False
def fn_vendor_loader_src_config_tree_ts_t2p_mod_4cfd7e3f77(state):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_mod_4cfd7e3f77"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_4cfd7e3f77, unit_02e8c38ac988
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_4cfd7e3f77:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_4cfd7e3f77 = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b64940718b = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_b64940718b(state, local_t2p_l722_eadf510c11_0, local_t2p_l723_b1605f31d7_1, local_t2p_l724_f6c3da6884_2, local_t2p_l725_4c74794d5e_3, local_t2p_l726_e7c44aaf9c_4, local_t2p_l727_e2574c6b2b_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_b64940718b"
    if not _by_value:
        local_t2p_l722_eadf510c11_0 = local_t2p_l722_eadf510c11_0._value if not local_t2p_l722_eadf510c11_0._state else local_t2p_l722_eadf510c11_0.get()
        local_t2p_l723_b1605f31d7_1 = local_t2p_l723_b1605f31d7_1._value if not local_t2p_l723_b1605f31d7_1._state else local_t2p_l723_b1605f31d7_1.get()
        local_t2p_l724_f6c3da6884_2 = local_t2p_l724_f6c3da6884_2._value if not local_t2p_l724_f6c3da6884_2._state else local_t2p_l724_f6c3da6884_2.get()
        local_t2p_l725_4c74794d5e_3 = local_t2p_l725_4c74794d5e_3._value if not local_t2p_l725_4c74794d5e_3._state else local_t2p_l725_4c74794d5e_3.get()
        local_t2p_l726_e7c44aaf9c_4 = local_t2p_l726_e7c44aaf9c_4._value if not local_t2p_l726_e7c44aaf9c_4._state else local_t2p_l726_e7c44aaf9c_4.get()
        local_t2p_l727_e2574c6b2b_5 = local_t2p_l727_e2574c6b2b_5._value if not local_t2p_l727_e2574c6b2b_5._state else local_t2p_l727_e2574c6b2b_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b64940718b, unit_4ff413ae5149, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b64940718b:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_d as unit_4ff413ae5149
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b64940718b = True
    try:
        value_7 = local_t2p_l727_e2574c6b2b_5
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_7, "error_9637", "error", True, True)
        value_9 = local_t2p_l727_e2574c6b2b_5
        value_10 = local_t2p_l722_eadf510c11_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l723_b1605f31d7_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l724_f6c3da6884_2
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l725_4c74794d5e_3
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l726_e7c44aaf9c_4
        value_19 = _Cell(value_18)
        def value_20(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_11ed065d1c(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_21 = capture0._value if not capture0._state else capture0.get()
                value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                value_23 = _Cell(value_22)
                value_24 = capture1._value if not capture1._state else capture1.get()
                value_25 = _Cell(value_24)
                value_26 = capture2._value if not capture2._state else capture2.get()
                value_27 = _Cell(value_26)
                value_28 = capture3._value if not capture3._state else capture3.get()
                value_29 = _Cell(value_28)
                value_30 = capture4._value if not capture4._state else capture4.get()
                value_31 = _Cell(value_30)
                return value_20(value_23, value_25, value_27, value_29, value_31)
            return _Function(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_11ed065d1c, invoke, clone, state._function_code(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_11ed065d1c), (state, capture0, capture1, capture2, capture3, capture4,))
        value_32 = value_20(value_11, value_13, value_15, value_17, value_19)
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_32, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_2edc332a9d = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_2edc332a9d(state, local_t2p_l847_6e7a22aa7c_0, local_t2p_l848_a567c30fd7_1, local_t2p_l849_f06c4e3c00_2, local_t2p_l850_0b696ecda2_3, local_t2p_l851_e0ba5d4a20_4, local_t2p_l852_424eb2d74c_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_2edc332a9d"
    if not _by_value:
        local_t2p_l847_6e7a22aa7c_0 = local_t2p_l847_6e7a22aa7c_0._value if not local_t2p_l847_6e7a22aa7c_0._state else local_t2p_l847_6e7a22aa7c_0.get()
        local_t2p_l848_a567c30fd7_1 = local_t2p_l848_a567c30fd7_1._value if not local_t2p_l848_a567c30fd7_1._state else local_t2p_l848_a567c30fd7_1.get()
        local_t2p_l849_f06c4e3c00_2 = local_t2p_l849_f06c4e3c00_2._value if not local_t2p_l849_f06c4e3c00_2._state else local_t2p_l849_f06c4e3c00_2.get()
        local_t2p_l850_0b696ecda2_3 = local_t2p_l850_0b696ecda2_3._value if not local_t2p_l850_0b696ecda2_3._state else local_t2p_l850_0b696ecda2_3.get()
        local_t2p_l851_e0ba5d4a20_4 = local_t2p_l851_e0ba5d4a20_4._value if not local_t2p_l851_e0ba5d4a20_4._state else local_t2p_l851_e0ba5d4a20_4.get()
        local_t2p_l852_424eb2d74c_5 = local_t2p_l852_424eb2d74c_5._value if not local_t2p_l852_424eb2d74c_5._state else local_t2p_l852_424eb2d74c_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_2edc332a9d, unit_940be905919c, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_2edc332a9d:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_6 as unit_940be905919c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_2edc332a9d = True
    try:
        value_7 = local_t2p_l852_424eb2d74c_5
        value_8 = local_t2p_l852_424eb2d74c_5
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8, True)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_7, "info_9022", value_9, True)
        value_11 = local_t2p_l852_424eb2d74c_5
        value_12 = local_t2p_l847_6e7a22aa7c_0
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l848_a567c30fd7_1
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l849_f06c4e3c00_2
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l850_0b696ecda2_3
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l851_e0ba5d4a20_4
        value_21 = _Cell(value_20)
        def value_22(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_382b4fa03d(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                value_25 = _Cell(value_24)
                value_26 = capture1._value if not capture1._state else capture1.get()
                value_27 = _Cell(value_26)
                value_28 = capture2._value if not capture2._state else capture2.get()
                value_29 = _Cell(value_28)
                value_30 = capture3._value if not capture3._state else capture3.get()
                value_31 = _Cell(value_30)
                value_32 = capture4._value if not capture4._state else capture4.get()
                value_33 = _Cell(value_32)
                return value_22(value_25, value_27, value_29, value_31, value_33)
            return _Function(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_382b4fa03d, invoke, clone, state._function_code(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_382b4fa03d), (state, capture0, capture1, capture2, capture3, capture4,))
        value_34 = value_22(value_13, value_15, value_17, value_19, value_21)
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_34, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts__initia_4b1c67f0a0 = False
def fn_vendor_loader_src_config_tree_ts__initia_4b1c67f0a0(state) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts__initia_4b1c67f0a0"
    global _linked_fn_vendor_loader_src_config_tree_ts__initia_4b1c67f0a0, unit_02e8c38ac988, unit_0562ff66fac8, unit_1aaeea0ca1e1, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_e7e08a2a10f5, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_tree_ts__initia_4b1c67f0a0:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_7 as unit_0562ff66fac8
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_f as unit_e7e08a2a10f5
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_tree_ts__initia_4b1c67f0a0 = True
    try:
        value_1 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_mod_4b97d0ab0b(state)
            def clone():
                return value_2()
            return _Function(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_mod_4b97d0ab0b, invoke, clone, state._function_code(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_mod_4b97d0ab0b), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_mod_1da01f771f(state)
            def clone():
                return value_4()
            return _Function(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_mod_1da01f771f, invoke, clone, state._function_code(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_mod_1da01f771f), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_mod_b5c6eb2e5b(state)
            def clone():
                return value_8()
            return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_mod_b5c6eb2e5b, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_mod_b5c6eb2e5b), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_mod_6e20e5788a(state)
            def clone():
                return value_10()
            return _Function(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_mod_6e20e5788a, invoke, clone, state._function_code(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_mod_6e20e5788a), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "vendor/loader/src/config/tree.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_driveLe_92f8f1c7ad = False
def fn_vendor_loader_src_config_tree_ts_driveLe_92f8f1c7ad(state):
    "Generated function: fn_vendor_loader_src_config_tree_ts_driveLe_92f8f1c7ad"
    global _linked_fn_vendor_loader_src_config_tree_ts_driveLe_92f8f1c7ad, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_tree_ts_driveLe_92f8f1c7ad:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_tree_ts_driveLe_92f8f1c7ad = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "driveLetter", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_3d2338197a = False
def fn_vendor_loader_src_config_tree_ts_t2p_mod_3d2338197a(state):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_mod_3d2338197a"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_3d2338197a, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_3d2338197a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_3d2338197a = True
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
