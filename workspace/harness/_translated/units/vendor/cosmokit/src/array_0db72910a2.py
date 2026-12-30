# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_array_ts_contain_127_7d90d408e8 = False
def fn_vendor_cosmokit_src_array_ts_contain_127_7d90d408e8(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_array_ts_contain_127_7d90d408e8"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
        local_t2p_l5_b0cb50bf84_4 = local_t2p_l5_b0cb50bf84_4._value if not local_t2p_l5_b0cb50bf84_4._state else local_t2p_l5_b0cb50bf84_4.get()
    global _linked_fn_vendor_cosmokit_src_array_ts_contain_127_7d90d408e8, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_array_ts_contain_127_7d90d408e8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_array_ts_contain_127_7d90d408e8 = True
    try:
        value_6 = local_t2p_l5_b0cb50bf84_4
        local_t2p_l6_67104717c4_6 = value_6
        value_8 = local_t2p_l6_67104717c4_6
        value_9 = "every"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l7_cf2c831fd4_11 = value_11
        value_13 = local_t2p_l6_67104717c4_6
        value_14 = local_t2p_l7_cf2c831fd4_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l8_73d7c64049_15 = value_15
        value_17 = local_t2p_l8_73d7c64049_15
        value_18 = local_t2p_l6_67104717c4_6
        value_19 = local_t2p_l7_cf2c831fd4_11
        value_20 = local_t2p_l4_683efe3e44_3
        value_21 = _Cell(value_20)
        def value_22(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_vendor_cosmokit_src_array_ts_t2p_call_20_57b36e8192(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                value_25 = _Cell(value_24)
                return value_22(value_25)
            return _Function(fn_vendor_cosmokit_src_array_ts_t2p_call_20_57b36e8192, invoke, clone, state._function_code(fn_vendor_cosmokit_src_array_ts_t2p_call_20_57b36e8192), (state, capture0,))
        value_26 = value_22(value_21)
        value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_26, True)
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_28], 1)
        local_t2p_l9_48b1474cb7_29 = _Cell(value_29)
        value_31 = local_t2p_l9_48b1474cb7_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_32, True)
        value_34 = value_33
        return value_34
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_35
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_intersectio_41a585df9c = False
def fn_vendor_cosmokit_src_array_ts_intersectio_41a585df9c(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, local_t2p_l12_ce5cecb714_2, local_t2p_l13_7c5e0b83ce_3, local_t2p_l14_1e0578a88a_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_array_ts_intersectio_41a585df9c"
    if not _by_value:
        local_t2p_l13_7c5e0b83ce_3 = local_t2p_l13_7c5e0b83ce_3._value if not local_t2p_l13_7c5e0b83ce_3._state else local_t2p_l13_7c5e0b83ce_3.get()
        local_t2p_l14_1e0578a88a_4 = local_t2p_l14_1e0578a88a_4._value if not local_t2p_l14_1e0578a88a_4._state else local_t2p_l14_1e0578a88a_4.get()
    global _linked_fn_vendor_cosmokit_src_array_ts_intersectio_41a585df9c, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_array_ts_intersectio_41a585df9c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_array_ts_intersectio_41a585df9c = True
    try:
        value_6 = local_t2p_l13_7c5e0b83ce_3
        local_t2p_l15_c11a0aeb31_6 = value_6
        value_8 = local_t2p_l15_c11a0aeb31_6
        value_9 = "filter"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l16_0ee134e0ea_11 = value_11
        value_13 = local_t2p_l15_c11a0aeb31_6
        value_14 = local_t2p_l16_0ee134e0ea_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l17_abcbcd630c_15 = value_15
        value_17 = local_t2p_l17_abcbcd630c_15
        value_18 = local_t2p_l15_c11a0aeb31_6
        value_19 = local_t2p_l16_0ee134e0ea_11
        value_20 = local_t2p_l14_1e0578a88a_4
        value_21 = _Cell(value_20)
        def value_22(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_vendor_cosmokit_src_array_ts_t2p_call_39_bf94590e90(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                value_25 = _Cell(value_24)
                return value_22(value_25)
            return _Function(fn_vendor_cosmokit_src_array_ts_t2p_call_39_bf94590e90, invoke, clone, state._function_code(fn_vendor_cosmokit_src_array_ts_t2p_call_39_bf94590e90), (state, capture0,))
        value_26 = value_22(value_21)
        value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_26, True)
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_28], 1)
        local_t2p_l18_8601e4b9fd_29 = _Cell(value_29)
        value_31 = local_t2p_l18_8601e4b9fd_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_32, True)
        value_34 = value_33
        return value_34
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_35
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_difference__d061666aa4 = False
def fn_vendor_cosmokit_src_array_ts_difference__d061666aa4(state, local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1, local_t2p_l21_5df930dc86_2, local_t2p_l22_ac72df1520_3, local_t2p_l23_70c7383ef8_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_array_ts_difference__d061666aa4"
    if not _by_value:
        local_t2p_l22_ac72df1520_3 = local_t2p_l22_ac72df1520_3._value if not local_t2p_l22_ac72df1520_3._state else local_t2p_l22_ac72df1520_3.get()
        local_t2p_l23_70c7383ef8_4 = local_t2p_l23_70c7383ef8_4._value if not local_t2p_l23_70c7383ef8_4._state else local_t2p_l23_70c7383ef8_4.get()
    global _linked_fn_vendor_cosmokit_src_array_ts_difference__d061666aa4, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_array_ts_difference__d061666aa4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_array_ts_difference__d061666aa4 = True
    try:
        value_6 = local_t2p_l22_ac72df1520_3
        local_t2p_l24_80c640f929_6 = value_6
        value_8 = local_t2p_l24_80c640f929_6
        value_9 = "filter"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l25_e68f9c066f_11 = value_11
        value_13 = local_t2p_l24_80c640f929_6
        value_14 = local_t2p_l25_e68f9c066f_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l26_3953cfda15_15 = value_15
        value_17 = local_t2p_l26_3953cfda15_15
        value_18 = local_t2p_l24_80c640f929_6
        value_19 = local_t2p_l25_e68f9c066f_11
        value_20 = local_t2p_l23_70c7383ef8_4
        value_21 = _Cell(value_20)
        def value_22(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_vendor_cosmokit_src_array_ts_t2p_call_59_3a05f32b0b(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                value_25 = _Cell(value_24)
                return value_22(value_25)
            return _Function(fn_vendor_cosmokit_src_array_ts_t2p_call_59_3a05f32b0b, invoke, clone, state._function_code(fn_vendor_cosmokit_src_array_ts_t2p_call_59_3a05f32b0b), (state, capture0,))
        value_26 = value_22(value_21)
        value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_26, True)
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_28], 1)
        local_t2p_l27_bbe1d21ecf_29 = _Cell(value_29)
        value_31 = local_t2p_l27_bbe1d21ecf_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_32, True)
        value_34 = value_33
        return value_34
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_35
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_union_725___0edc822523 = False
def fn_vendor_cosmokit_src_array_ts_union_725___0edc822523(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2, local_t2p_l31_c45a39a612_3, local_t2p_l32_adacdc6612_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_array_ts_union_725___0edc822523"
    if not _by_value:
        local_t2p_l31_c45a39a612_3 = local_t2p_l31_c45a39a612_3._value if not local_t2p_l31_c45a39a612_3._state else local_t2p_l31_c45a39a612_3.get()
        local_t2p_l32_adacdc6612_4 = local_t2p_l32_adacdc6612_4._value if not local_t2p_l32_adacdc6612_4._state else local_t2p_l32_adacdc6612_4.get()
    global _linked_fn_vendor_cosmokit_src_array_ts_union_725___0edc822523, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_cosmokit_src_array_ts_union_725___0edc822523:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_cosmokit_src_array_ts_union_725___0edc822523 = True
    try:
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
        local_t2p_l33_2273933e52_6 = value_6
        value_8 = local_t2p_l33_2273933e52_6
        value_9 = "from"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l34_ff37ecc8ca_11 = value_11
        value_13 = local_t2p_l33_2273933e52_6
        value_14 = local_t2p_l34_ff37ecc8ca_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l35_b2aa569bbd_15 = value_15
        value_17 = local_t2p_l35_b2aa569bbd_15
        value_18 = local_t2p_l33_2273933e52_6
        value_19 = local_t2p_l34_ff37ecc8ca_11
        value_20 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
        value_21 = _Vector([], 0)
        local_t2p_l36_817f2a98e4_21 = _Cell(value_21)
        value_23 = local_t2p_l36_817f2a98e4_21
        value_24 = local_t2p_l31_c45a39a612_3
        value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_23, value_24, True)
        value_26 = local_t2p_l36_817f2a98e4_21
        value_27 = local_t2p_l32_adacdc6612_4
        value_28 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_26, value_27, True)
        value_29 = local_t2p_l36_817f2a98e4_21
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_30, True)
        value_32 = _Cell(value_31)
        value_33 = _Vector([value_32], 1)
        local_t2p_l37_91a9f6584d_33 = _Cell(value_33)
        value_35 = local_t2p_l37_91a9f6584d_33
        value_36 = value_35
        value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_20, value_36, True)
        value_38 = _Cell(value_37)
        value_39 = _Vector([value_38], 1)
        local_t2p_l38_1ba6fabe56_39 = _Cell(value_39)
        value_41 = local_t2p_l38_1ba6fabe56_39
        value_42 = value_41
        value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_42, True)
        value_44 = value_43
        return value_44
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_45
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_deduplicate_76552848cb = False
def fn_vendor_cosmokit_src_array_ts_deduplicate_76552848cb(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2, local_t2p_l42_cf6373f4d7_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_array_ts_deduplicate_76552848cb"
    if not _by_value:
        local_t2p_l42_cf6373f4d7_3 = local_t2p_l42_cf6373f4d7_3._value if not local_t2p_l42_cf6373f4d7_3._state else local_t2p_l42_cf6373f4d7_3.get()
    global _linked_fn_vendor_cosmokit_src_array_ts_deduplicate_76552848cb, unit_51fda80c043a, unit_73e301235121, unit_9cf40e83cb9a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_cosmokit_src_array_ts_deduplicate_76552848cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_cosmokit_src_array_ts_deduplicate_76552848cb = True
    try:
        value_5 = _Vector([], 0)
        local_t2p_l43_afdf41e8b9_5 = _Cell(value_5)
        value_7 = local_t2p_l43_afdf41e8b9_5
        value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
        value_9 = local_t2p_l42_cf6373f4d7_3
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_10], 1)
        local_t2p_l44_98e87f3811_11 = _Cell(value_11)
        value_13 = local_t2p_l44_98e87f3811_11
        value_14 = value_13
        value_15 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_8, value_14, True)
        value_16 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_7, value_15, True)
        value_17 = local_t2p_l43_afdf41e8b9_5
        value_18 = value_17
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_18, True)
        return value_19
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_remove_1080_ebf2e6d55b = False
def fn_vendor_cosmokit_src_array_ts_remove_1080_ebf2e6d55b(state, local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1, local_t2p_l47_e24738c294_2, local_t2p_l48_6e13c3f6c3_3, local_t2p_l49_dfa465f779_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_array_ts_remove_1080_ebf2e6d55b"
    if not _by_value:
        local_t2p_l48_6e13c3f6c3_3 = local_t2p_l48_6e13c3f6c3_3._value if not local_t2p_l48_6e13c3f6c3_3._state else local_t2p_l48_6e13c3f6c3_3.get()
        local_t2p_l49_dfa465f779_4 = local_t2p_l49_dfa465f779_4._value if not local_t2p_l49_dfa465f779_4._state else local_t2p_l49_dfa465f779_4.get()
    global _linked_fn_vendor_cosmokit_src_array_ts_remove_1080_ebf2e6d55b, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_array_ts_remove_1080_ebf2e6d55b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_array_ts_remove_1080_ebf2e6d55b = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "index", False, True)
        local_t2p_l50_a93244f920_6 = value_6
        value_8 = local_t2p_l50_a93244f920_6
        value_9 = local_t2p_l48_6e13c3f6c3_3
        local_t2p_l51_495981ac44_9 = value_9
        value_11 = local_t2p_l51_495981ac44_9
        value_12 = value_11.tag
        value_13 = value_12 == 0
        value_14 = value_13
        if not value_13:
            value_15 = local_t2p_l51_495981ac44_9
            value_16 = value_15.tag
            value_17 = value_16 == 1
            value_14 = value_17
        if value_14:
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_18 = value_19
        else:
            value_20 = local_t2p_l51_495981ac44_9
            local_t2p_l52_4223434bf1_20 = value_20
            value_22 = local_t2p_l52_4223434bf1_20
            value_23 = "indexOf"
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
            value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
            local_t2p_l53_5fc9cb59f5_25 = value_25
            value_27 = local_t2p_l52_4223434bf1_20
            value_28 = local_t2p_l53_5fc9cb59f5_25
            value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
            local_t2p_l54_0591951947_29 = value_29
            value_31 = local_t2p_l54_0591951947_29
            value_32 = local_t2p_l52_4223434bf1_20
            value_33 = local_t2p_l53_5fc9cb59f5_25
            value_34 = local_t2p_l49_dfa465f779_4
            value_35 = _Cell(value_34)
            value_36 = _Vector([value_35], 1)
            local_t2p_l55_88de113ff7_36 = _Cell(value_36)
            value_38 = local_t2p_l55_88de113ff7_36
            value_39 = value_38
            value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_39, True)
            value_41 = value_40
            value_18 = value_41
        value_42 = value_18
        value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_42, True)
        value_44 = local_t2p_l50_a93244f920_6
        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44, True)
        value_46 = 0.0
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_46,))
        value_48 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_45, value_47, "Ge", True)
        value_49 = value_48
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_49,))
        value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_50, True)
        if value_51:
            value_52 = local_t2p_l48_6e13c3f6c3_3
            local_t2p_l56_3eec12e389_52 = value_52
            value_54 = local_t2p_l56_3eec12e389_52
            value_55 = "splice"
            value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
            value_57 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_54, value_56, True)
            local_t2p_l57_b6d032597d_57 = value_57
            value_59 = local_t2p_l56_3eec12e389_52
            value_60 = local_t2p_l57_b6d032597d_57
            value_61 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_59, value_60, True)
            local_t2p_l58_6c79e4146d_61 = value_61
            value_63 = local_t2p_l58_6c79e4146d_61
            value_64 = local_t2p_l56_3eec12e389_52
            value_65 = local_t2p_l57_b6d032597d_57
            value_66 = local_t2p_l50_a93244f920_6
            value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66, True)
            value_68 = _Cell(value_67)
            value_69 = 1.0
            value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_69,))
            value_71 = _Cell(value_70)
            value_72 = _Vector([value_68, value_71], 2)
            local_t2p_l59_1390630493_72 = _Cell(value_72)
            value_74 = local_t2p_l59_1390630493_72
            value_75 = value_74
            value_76 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_63, value_64, value_65, value_75, True)
            value_77 = value_76
            value_78 = True
            value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_78,))
            return value_79
        else:
            value_80 = False
            value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_80,))
            return value_81
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_82
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_makeArray_1_0f4aa3ad55 = False
def fn_vendor_cosmokit_src_array_ts_makeArray_1_0f4aa3ad55(state, local_t2p_l60_9f8a8b22eb_0, local_t2p_l61_2f58a2b6a6_1, local_t2p_l62_b3013a9588_2, local_t2p_l63_db453540ac_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_array_ts_makeArray_1_0f4aa3ad55"
    if not _by_value:
        local_t2p_l63_db453540ac_3 = local_t2p_l63_db453540ac_3._value if not local_t2p_l63_db453540ac_3._state else local_t2p_l63_db453540ac_3.get()
    global _linked_fn_vendor_cosmokit_src_array_ts_makeArray_1_0f4aa3ad55, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_dbeee1d3e2c3
    if not _linked_fn_vendor_cosmokit_src_array_ts_makeArray_1_0f4aa3ad55:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cosmokit.src import misc_908289ddfb as unit_dbeee1d3e2c3
        _linked_fn_vendor_cosmokit_src_array_ts_makeArray_1_0f4aa3ad55 = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
        local_t2p_l64_adcd6ff785_5 = value_5
        value_7 = local_t2p_l64_adcd6ff785_5
        value_8 = "isArray"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l65_f9c133897b_10 = value_10
        value_12 = local_t2p_l64_adcd6ff785_5
        value_13 = local_t2p_l65_f9c133897b_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l66_5e235f308e_14 = value_14
        value_16 = local_t2p_l66_5e235f308e_14
        value_17 = local_t2p_l64_adcd6ff785_5
        value_18 = local_t2p_l65_f9c133897b_10
        value_19 = local_t2p_l63_db453540ac_3
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_20], 1)
        local_t2p_l67_c324e1f797_21 = _Cell(value_21)
        value_23 = local_t2p_l67_c324e1f797_21
        value_24 = value_23
        value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_24, True)
        value_26 = value_25
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
        if value_27:
            value_29 = local_t2p_l63_db453540ac_3
            value_28 = value_29
        else:
            value_30 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062
            value_30 = value_30._value if not value_30._state else value_30.get()
            value_31 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_30, "isNullable", "isNullable", True)
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_33 = local_t2p_l63_db453540ac_3
            value_34 = _Cell(value_33)
            value_35 = _Vector([value_34], 1)
            local_t2p_l68_7c1e8a52bd_35 = _Cell(value_35)
            value_37 = local_t2p_l68_7c1e8a52bd_35
            value_38 = value_37
            value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_31, value_32, value_38, "isNullable", True, True)
            value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_39, True)
            if value_40:
                value_42 = _Vector([], 0)
                local_t2p_l69_b7c6e616fa_42 = _Cell(value_42)
                value_44 = local_t2p_l69_b7c6e616fa_42
                value_45 = value_44
                value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_45, True)
                value_41 = value_46
            else:
                value_47 = local_t2p_l63_db453540ac_3
                value_48 = _Cell(value_47)
                value_49 = _Vector([value_48], 1)
                local_t2p_l70_df915044d4_49 = _Cell(value_49)
                value_51 = local_t2p_l70_df915044d4_49
                value_52 = value_51
                value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_52, True)
                value_41 = value_53
            value_28 = value_41
        return value_28
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_54
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cosmokit_src_array_ts_t2p_module__1ad8c45f6c(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_array_ts_t2p_module__1ad8c45f6c"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_t2p_module__42f31865cb = False
def fn_vendor_cosmokit_src_array_ts_t2p_module__42f31865cb(state):
    "Generated function: fn_vendor_cosmokit_src_array_ts_t2p_module__42f31865cb"
    global _linked_fn_vendor_cosmokit_src_array_ts_t2p_module__42f31865cb, unit_dbeee1d3e2c3
    if not _linked_fn_vendor_cosmokit_src_array_ts_t2p_module__42f31865cb:
        from harness._translated.units.vendor.cosmokit.src import misc_908289ddfb as unit_dbeee1d3e2c3
        _linked_fn_vendor_cosmokit_src_array_ts_t2p_module__42f31865cb = True
    try:
        value_1 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = _Vector([value_2], 1)
        local_t2p_l71_410ee583b3_3 = _Cell(value_3)
        value_5 = local_t2p_l71_410ee583b3_3
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_t2p_module__c41c82aff6 = False
def fn_vendor_cosmokit_src_array_ts_t2p_module__c41c82aff6(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_array_ts_t2p_module__c41c82aff6"
    global _linked_fn_vendor_cosmokit_src_array_ts_t2p_module__c41c82aff6, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_array_ts_t2p_module__c41c82aff6:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_array_ts_t2p_module__c41c82aff6 = True
    try:
        value_1 = state.global_vendor_cosmokit_src_array_ts_t2p_module__2a183490bd
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_vendor_cosmokit_src_array_ts_t2p_module__2a183490bd
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_vendor_cosmokit_src_array_ts_t2p_module__2a183490bd
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_t2p_module__ffa82fa7d1 = False
def fn_vendor_cosmokit_src_array_ts_t2p_module__ffa82fa7d1(state):
    "Generated function: fn_vendor_cosmokit_src_array_ts_t2p_module__ffa82fa7d1"
    global _linked_fn_vendor_cosmokit_src_array_ts_t2p_module__ffa82fa7d1, unit_5f1acd6a945c
    if not _linked_fn_vendor_cosmokit_src_array_ts_t2p_module__ffa82fa7d1:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_cosmokit_src_array_ts_t2p_module__ffa82fa7d1 = True
    try:
        value_1 = state.global_vendor_cosmokit_src_array_ts_t2p_module__2a183490bd
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_vendor_cosmokit_src_array_ts_t2p_export__32e4592f59(state)
            def clone():
                return value_2()
            return _Function(fn_vendor_cosmokit_src_array_ts_t2p_export__32e4592f59, invoke, clone, state._function_code(fn_vendor_cosmokit_src_array_ts_t2p_export__32e4592f59), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "contain", value_1, "contain_127", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = state.global_vendor_cosmokit_src_array_ts_t2p_module__2a183490bd
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke():
                return fn_vendor_cosmokit_src_array_ts_t2p_export__d8faadb46b(state)
            def clone():
                return value_7()
            return _Function(fn_vendor_cosmokit_src_array_ts_t2p_export__d8faadb46b, invoke, clone, state._function_code(fn_vendor_cosmokit_src_array_ts_t2p_export__d8faadb46b), (state, ))
        value_8 = value_7()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "intersection", value_6, "intersection_305", value_8, True)
        value_10 = _Cell(value_9)
        value_11 = state.global_vendor_cosmokit_src_array_ts_t2p_module__2a183490bd
        value_11 = value_11._value if not value_11._state else value_11.get()
        def value_12():
            def invoke():
                return fn_vendor_cosmokit_src_array_ts_t2p_export__f13986a817(state)
            def clone():
                return value_12()
            return _Function(fn_vendor_cosmokit_src_array_ts_t2p_export__f13986a817, invoke, clone, state._function_code(fn_vendor_cosmokit_src_array_ts_t2p_export__f13986a817), (state, ))
        value_13 = value_12()
        value_14 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "difference", value_11, "difference_506", value_13, True)
        value_15 = _Cell(value_14)
        value_16 = state.global_vendor_cosmokit_src_array_ts_t2p_module__2a183490bd
        value_16 = value_16._value if not value_16._state else value_16.get()
        def value_17():
            def invoke():
                return fn_vendor_cosmokit_src_array_ts_t2p_export__57fca8aeaa(state)
            def clone():
                return value_17()
            return _Function(fn_vendor_cosmokit_src_array_ts_t2p_export__57fca8aeaa, invoke, clone, state._function_code(fn_vendor_cosmokit_src_array_ts_t2p_export__57fca8aeaa), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "union", value_16, "union_725", value_18, True)
        value_20 = _Cell(value_19)
        value_21 = state.global_vendor_cosmokit_src_array_ts_t2p_module__2a183490bd
        value_21 = value_21._value if not value_21._state else value_21.get()
        def value_22():
            def invoke():
                return fn_vendor_cosmokit_src_array_ts_t2p_export__12284e53a0(state)
            def clone():
                return value_22()
            return _Function(fn_vendor_cosmokit_src_array_ts_t2p_export__12284e53a0, invoke, clone, state._function_code(fn_vendor_cosmokit_src_array_ts_t2p_export__12284e53a0), (state, ))
        value_23 = value_22()
        value_24 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "deduplicate", value_21, "deduplicate_924", value_23, True)
        value_25 = _Cell(value_24)
        value_26 = state.global_vendor_cosmokit_src_array_ts_t2p_module__2a183490bd
        value_26 = value_26._value if not value_26._state else value_26.get()
        def value_27():
            def invoke():
                return fn_vendor_cosmokit_src_array_ts_t2p_export__b92315fbbf(state)
            def clone():
                return value_27()
            return _Function(fn_vendor_cosmokit_src_array_ts_t2p_export__b92315fbbf, invoke, clone, state._function_code(fn_vendor_cosmokit_src_array_ts_t2p_export__b92315fbbf), (state, ))
        value_28 = value_27()
        value_29 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "remove", value_26, "remove_1080", value_28, True)
        value_30 = _Cell(value_29)
        value_31 = state.global_vendor_cosmokit_src_array_ts_t2p_module__2a183490bd
        value_31 = value_31._value if not value_31._state else value_31.get()
        def value_32():
            def invoke():
                return fn_vendor_cosmokit_src_array_ts_t2p_export__3e8db5e245(state)
            def clone():
                return value_32()
            return _Function(fn_vendor_cosmokit_src_array_ts_t2p_export__3e8db5e245, invoke, clone, state._function_code(fn_vendor_cosmokit_src_array_ts_t2p_export__3e8db5e245), (state, ))
        value_33 = value_32()
        value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "makeArray", value_31, "makeArray_1323", value_33, True)
        value_35 = _Cell(value_34)
        value_36 = _Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35], 7)
        local_t2p_l72_8a8b358134_36 = _Cell(value_36)
        value_38 = local_t2p_l72_8a8b358134_36
        return value_38
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_t2p_module__760e644568 = False
def fn_vendor_cosmokit_src_array_ts_t2p_module__760e644568(state):
    "Generated function: fn_vendor_cosmokit_src_array_ts_t2p_module__760e644568"
    global _linked_fn_vendor_cosmokit_src_array_ts_t2p_module__760e644568, unit_5f1acd6a945c
    if not _linked_fn_vendor_cosmokit_src_array_ts_t2p_module__760e644568:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_cosmokit_src_array_ts_t2p_module__760e644568 = True
    try:
        def value_1():
            def invoke():
                return fn_vendor_cosmokit_src_array_ts_t2p_module__2943c314c4(state)
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_array_ts_t2p_module__2943c314c4, invoke, clone, state._function_code(fn_vendor_cosmokit_src_array_ts_t2p_module__2943c314c4), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "isNullable", "./misc.ts", value_2, True)
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_4], 1)
        local_t2p_l73_0c46b7f83c_5 = _Cell(value_5)
        value_7 = local_t2p_l73_0c46b7f83c_5
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_t2p_module__2943c314c4 = False
def fn_vendor_cosmokit_src_array_ts_t2p_module__2943c314c4(state):
    "Generated function: fn_vendor_cosmokit_src_array_ts_t2p_module__2943c314c4"
    global _linked_fn_vendor_cosmokit_src_array_ts_t2p_module__2943c314c4, unit_dbeee1d3e2c3
    if not _linked_fn_vendor_cosmokit_src_array_ts_t2p_module__2943c314c4:
        from harness._translated.units.vendor.cosmokit.src import misc_908289ddfb as unit_dbeee1d3e2c3
        _linked_fn_vendor_cosmokit_src_array_ts_t2p_module__2943c314c4 = True
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cosmokit_src_array_ts_t2p_fn_207__08d9cb9174 = False
def fn_vendor_cosmokit_src_array_ts_t2p_fn_207__08d9cb9174(state, local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1, local_t2p_l76_7abea40ec6_2, local_t2p_l77_93acd82ba8_3, local_t2p_l78_74f2c69a00_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_array_ts_t2p_fn_207__08d9cb9174"
    if not _by_value:
        local_t2p_l74_dfd2936577_0 = local_t2p_l74_dfd2936577_0._value if not local_t2p_l74_dfd2936577_0._state else local_t2p_l74_dfd2936577_0.get()
        local_t2p_l78_74f2c69a00_4 = local_t2p_l78_74f2c69a00_4._value if not local_t2p_l78_74f2c69a00_4._state else local_t2p_l78_74f2c69a00_4.get()
    global _linked_fn_vendor_cosmokit_src_array_ts_t2p_fn_207__08d9cb9174, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_array_ts_t2p_fn_207__08d9cb9174:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_array_ts_t2p_fn_207__08d9cb9174 = True
    try:
        value_6 = local_t2p_l74_dfd2936577_0
        local_t2p_l79_e582939d8a_6 = value_6
        value_8 = local_t2p_l79_e582939d8a_6
        value_9 = "includes"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l80_57d75c6e32_11 = value_11
        value_13 = local_t2p_l79_e582939d8a_6
        value_14 = local_t2p_l80_57d75c6e32_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l81_ac80d6242e_15 = value_15
        value_17 = local_t2p_l81_ac80d6242e_15
        value_18 = local_t2p_l79_e582939d8a_6
        value_19 = local_t2p_l80_57d75c6e32_11
        value_20 = local_t2p_l78_74f2c69a00_4
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l82_620cd159b2_22 = _Cell(value_22)
        value_24 = local_t2p_l82_620cd159b2_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_25, True)
        value_27 = value_26
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_t2p_call_20_57b36e8192 = False
def fn_vendor_cosmokit_src_array_ts_t2p_call_20_57b36e8192(state, local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, local_t2p_l85_d19e62c43f_2, local_t2p_l86_e42fdd540d_3, local_t2p_l87_b8501ed3b0_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_array_ts_t2p_call_20_57b36e8192"
    if not _by_value:
        local_t2p_l83_8862fa430a_0 = local_t2p_l83_8862fa430a_0._value if not local_t2p_l83_8862fa430a_0._state else local_t2p_l83_8862fa430a_0.get()
        local_t2p_l84_b80febd6a6_1 = local_t2p_l84_b80febd6a6_1._value if not local_t2p_l84_b80febd6a6_1._state else local_t2p_l84_b80febd6a6_1.get()
        local_t2p_l85_d19e62c43f_2 = local_t2p_l85_d19e62c43f_2._value if not local_t2p_l85_d19e62c43f_2._state else local_t2p_l85_d19e62c43f_2.get()
        local_t2p_l87_b8501ed3b0_4 = local_t2p_l87_b8501ed3b0_4._value if not local_t2p_l87_b8501ed3b0_4._state else local_t2p_l87_b8501ed3b0_4.get()
    global _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_20_57b36e8192, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_20_57b36e8192:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_20_57b36e8192 = True
    try:
        value_6 = local_t2p_l83_8862fa430a_0
        value_7 = local_t2p_l87_b8501ed3b0_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l84_b80febd6a6_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l85_d19e62c43f_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l87_b8501ed3b0_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = fn_vendor_cosmokit_src_array_ts_t2p_fn_207__08d9cb9174(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_t2p_fn_390__ce41442e03 = False
def fn_vendor_cosmokit_src_array_ts_t2p_fn_390__ce41442e03(state, local_t2p_l88_53a4f681e3_0, local_t2p_l89_8ab40717a2_1, local_t2p_l90_7eadb0def4_2, local_t2p_l91_73f9084c56_3, local_t2p_l92_887e886a3b_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_array_ts_t2p_fn_390__ce41442e03"
    if not _by_value:
        local_t2p_l88_53a4f681e3_0 = local_t2p_l88_53a4f681e3_0._value if not local_t2p_l88_53a4f681e3_0._state else local_t2p_l88_53a4f681e3_0.get()
        local_t2p_l92_887e886a3b_4 = local_t2p_l92_887e886a3b_4._value if not local_t2p_l92_887e886a3b_4._state else local_t2p_l92_887e886a3b_4.get()
    global _linked_fn_vendor_cosmokit_src_array_ts_t2p_fn_390__ce41442e03, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_array_ts_t2p_fn_390__ce41442e03:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_array_ts_t2p_fn_390__ce41442e03 = True
    try:
        value_6 = local_t2p_l88_53a4f681e3_0
        local_t2p_l93_bae8f70828_6 = value_6
        value_8 = local_t2p_l93_bae8f70828_6
        value_9 = "includes"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l94_457d2acd90_11 = value_11
        value_13 = local_t2p_l93_bae8f70828_6
        value_14 = local_t2p_l94_457d2acd90_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l95_83189293b8_15 = value_15
        value_17 = local_t2p_l95_83189293b8_15
        value_18 = local_t2p_l93_bae8f70828_6
        value_19 = local_t2p_l94_457d2acd90_11
        value_20 = local_t2p_l92_887e886a3b_4
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l96_15cb31a92e_22 = _Cell(value_22)
        value_24 = local_t2p_l96_15cb31a92e_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_25, True)
        value_27 = value_26
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_t2p_call_39_bf94590e90 = False
def fn_vendor_cosmokit_src_array_ts_t2p_call_39_bf94590e90(state, local_t2p_l97_710aa6b62f_0, local_t2p_l98_fb80d8a83a_1, local_t2p_l99_92f082e013_2, local_t2p_l100_b145b592de_3, local_t2p_l101_11840e347f_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_array_ts_t2p_call_39_bf94590e90"
    if not _by_value:
        local_t2p_l97_710aa6b62f_0 = local_t2p_l97_710aa6b62f_0._value if not local_t2p_l97_710aa6b62f_0._state else local_t2p_l97_710aa6b62f_0.get()
        local_t2p_l98_fb80d8a83a_1 = local_t2p_l98_fb80d8a83a_1._value if not local_t2p_l98_fb80d8a83a_1._state else local_t2p_l98_fb80d8a83a_1.get()
        local_t2p_l99_92f082e013_2 = local_t2p_l99_92f082e013_2._value if not local_t2p_l99_92f082e013_2._state else local_t2p_l99_92f082e013_2.get()
        local_t2p_l101_11840e347f_4 = local_t2p_l101_11840e347f_4._value if not local_t2p_l101_11840e347f_4._state else local_t2p_l101_11840e347f_4.get()
    global _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_39_bf94590e90, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_39_bf94590e90:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_39_bf94590e90 = True
    try:
        value_6 = local_t2p_l97_710aa6b62f_0
        value_7 = local_t2p_l101_11840e347f_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l98_fb80d8a83a_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l99_92f082e013_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l101_11840e347f_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = fn_vendor_cosmokit_src_array_ts_t2p_fn_390__ce41442e03(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_t2p_fn_591__b3ba7297ae = False
def fn_vendor_cosmokit_src_array_ts_t2p_fn_591__b3ba7297ae(state, local_t2p_l102_cfdbf1cea5_0, local_t2p_l103_c6600a5705_1, local_t2p_l104_7e36effbcb_2, local_t2p_l105_94afa48e74_3, local_t2p_l106_ce297db04e_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_array_ts_t2p_fn_591__b3ba7297ae"
    if not _by_value:
        local_t2p_l102_cfdbf1cea5_0 = local_t2p_l102_cfdbf1cea5_0._value if not local_t2p_l102_cfdbf1cea5_0._state else local_t2p_l102_cfdbf1cea5_0.get()
        local_t2p_l106_ce297db04e_4 = local_t2p_l106_ce297db04e_4._value if not local_t2p_l106_ce297db04e_4._state else local_t2p_l106_ce297db04e_4.get()
    global _linked_fn_vendor_cosmokit_src_array_ts_t2p_fn_591__b3ba7297ae, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_array_ts_t2p_fn_591__b3ba7297ae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_array_ts_t2p_fn_591__b3ba7297ae = True
    try:
        value_6 = local_t2p_l102_cfdbf1cea5_0
        local_t2p_l107_4e12ac27c8_6 = value_6
        value_8 = local_t2p_l107_4e12ac27c8_6
        value_9 = "includes"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l108_d9cd7b3475_11 = value_11
        value_13 = local_t2p_l107_4e12ac27c8_6
        value_14 = local_t2p_l108_d9cd7b3475_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l109_9cb708f1bd_15 = value_15
        value_17 = local_t2p_l109_9cb708f1bd_15
        value_18 = local_t2p_l107_4e12ac27c8_6
        value_19 = local_t2p_l108_d9cd7b3475_11
        value_20 = local_t2p_l106_ce297db04e_4
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l110_ea352cdc7a_22 = _Cell(value_22)
        value_24 = local_t2p_l110_ea352cdc7a_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_25, True)
        value_27 = value_26
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_27, True)
        value_29 = not (value_28)
        value_30 = value_29
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_30,))
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_t2p_call_59_3a05f32b0b = False
def fn_vendor_cosmokit_src_array_ts_t2p_call_59_3a05f32b0b(state, local_t2p_l111_90fcc95819_0, local_t2p_l112_d2555c70f0_1, local_t2p_l113_2af19f2002_2, local_t2p_l114_c1b047f1d0_3, local_t2p_l115_7d3eede67d_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_array_ts_t2p_call_59_3a05f32b0b"
    if not _by_value:
        local_t2p_l111_90fcc95819_0 = local_t2p_l111_90fcc95819_0._value if not local_t2p_l111_90fcc95819_0._state else local_t2p_l111_90fcc95819_0.get()
        local_t2p_l112_d2555c70f0_1 = local_t2p_l112_d2555c70f0_1._value if not local_t2p_l112_d2555c70f0_1._state else local_t2p_l112_d2555c70f0_1.get()
        local_t2p_l113_2af19f2002_2 = local_t2p_l113_2af19f2002_2._value if not local_t2p_l113_2af19f2002_2._state else local_t2p_l113_2af19f2002_2.get()
        local_t2p_l115_7d3eede67d_4 = local_t2p_l115_7d3eede67d_4._value if not local_t2p_l115_7d3eede67d_4._state else local_t2p_l115_7d3eede67d_4.get()
    global _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_59_3a05f32b0b, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_59_3a05f32b0b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_59_3a05f32b0b = True
    try:
        value_6 = local_t2p_l111_90fcc95819_0
        value_7 = local_t2p_l115_7d3eede67d_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l112_d2555c70f0_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l113_2af19f2002_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l115_7d3eede67d_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = fn_vendor_cosmokit_src_array_ts_t2p_fn_591__b3ba7297ae(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_t2p_call_ve_34b1cc5e51 = False
def fn_vendor_cosmokit_src_array_ts_t2p_call_ve_34b1cc5e51(state, local_t2p_l116_1b5eaeac14_0, local_t2p_l117_eddef7ff3e_1, local_t2p_l118_0f6ac37989_2, local_t2p_l119_ee62bc8e3f_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_array_ts_t2p_call_ve_34b1cc5e51"
    if not _by_value:
        local_t2p_l116_1b5eaeac14_0 = local_t2p_l116_1b5eaeac14_0._value if not local_t2p_l116_1b5eaeac14_0._state else local_t2p_l116_1b5eaeac14_0.get()
        local_t2p_l117_eddef7ff3e_1 = local_t2p_l117_eddef7ff3e_1._value if not local_t2p_l117_eddef7ff3e_1._state else local_t2p_l117_eddef7ff3e_1.get()
        local_t2p_l119_ee62bc8e3f_3 = local_t2p_l119_ee62bc8e3f_3._value if not local_t2p_l119_ee62bc8e3f_3._state else local_t2p_l119_ee62bc8e3f_3.get()
    global _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_ve_34b1cc5e51, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_ve_34b1cc5e51:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_ve_34b1cc5e51 = True
    try:
        value_5 = local_t2p_l117_eddef7ff3e_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l119_ee62bc8e3f_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l116_1b5eaeac14_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l119_ee62bc8e3f_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l119_ee62bc8e3f_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn_vendor_cosmokit_src_array_ts_contain_127_7d90d408e8(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cosmokit_src_array_ts_t2p_module__5470a75378(state):
    "Generated function: fn_vendor_cosmokit_src_array_ts_t2p_module__5470a75378"
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_array_ts_t2p_module__2a183490bd
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cosmokit_src_array_ts_t2p_export__32e4592f59 = False
def fn_vendor_cosmokit_src_array_ts_t2p_export__32e4592f59(state):
    "Generated function: fn_vendor_cosmokit_src_array_ts_t2p_export__32e4592f59"
    global _linked_fn_vendor_cosmokit_src_array_ts_t2p_export__32e4592f59, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_array_ts_t2p_export__32e4592f59:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_array_ts_t2p_export__32e4592f59 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_array_ts_t2p_call_ve_34b1cc5e51(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_array_ts_t2p_call_ve_34b1cc5e51, invoke, clone, state._function_code(fn_vendor_cosmokit_src_array_ts_t2p_call_ve_34b1cc5e51), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_array_ts:127", "contain", 2.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_t2p_call_ve_807d3b71a2 = False
def fn_vendor_cosmokit_src_array_ts_t2p_call_ve_807d3b71a2(state, local_t2p_l120_83e9545801_0, local_t2p_l121_e79894b9e9_1, local_t2p_l122_6062ad4e09_2, local_t2p_l123_b768544202_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_array_ts_t2p_call_ve_807d3b71a2"
    if not _by_value:
        local_t2p_l120_83e9545801_0 = local_t2p_l120_83e9545801_0._value if not local_t2p_l120_83e9545801_0._state else local_t2p_l120_83e9545801_0.get()
        local_t2p_l121_e79894b9e9_1 = local_t2p_l121_e79894b9e9_1._value if not local_t2p_l121_e79894b9e9_1._state else local_t2p_l121_e79894b9e9_1.get()
        local_t2p_l123_b768544202_3 = local_t2p_l123_b768544202_3._value if not local_t2p_l123_b768544202_3._state else local_t2p_l123_b768544202_3.get()
    global _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_ve_807d3b71a2, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_ve_807d3b71a2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_ve_807d3b71a2 = True
    try:
        value_5 = local_t2p_l121_e79894b9e9_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l123_b768544202_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l120_83e9545801_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l123_b768544202_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l123_b768544202_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn_vendor_cosmokit_src_array_ts_intersectio_41a585df9c(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_t2p_export__d8faadb46b = False
def fn_vendor_cosmokit_src_array_ts_t2p_export__d8faadb46b(state):
    "Generated function: fn_vendor_cosmokit_src_array_ts_t2p_export__d8faadb46b"
    global _linked_fn_vendor_cosmokit_src_array_ts_t2p_export__d8faadb46b, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_array_ts_t2p_export__d8faadb46b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_array_ts_t2p_export__d8faadb46b = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_array_ts_t2p_call_ve_807d3b71a2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_array_ts_t2p_call_ve_807d3b71a2, invoke, clone, state._function_code(fn_vendor_cosmokit_src_array_ts_t2p_call_ve_807d3b71a2), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_array_ts:305", "intersection", 2.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_t2p_call_ve_89a87860b9 = False
def fn_vendor_cosmokit_src_array_ts_t2p_call_ve_89a87860b9(state, local_t2p_l124_90f030d837_0, local_t2p_l125_dfc203f750_1, local_t2p_l126_a538c967b7_2, local_t2p_l127_ca7e0756c7_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_array_ts_t2p_call_ve_89a87860b9"
    if not _by_value:
        local_t2p_l124_90f030d837_0 = local_t2p_l124_90f030d837_0._value if not local_t2p_l124_90f030d837_0._state else local_t2p_l124_90f030d837_0.get()
        local_t2p_l125_dfc203f750_1 = local_t2p_l125_dfc203f750_1._value if not local_t2p_l125_dfc203f750_1._state else local_t2p_l125_dfc203f750_1.get()
        local_t2p_l127_ca7e0756c7_3 = local_t2p_l127_ca7e0756c7_3._value if not local_t2p_l127_ca7e0756c7_3._state else local_t2p_l127_ca7e0756c7_3.get()
    global _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_ve_89a87860b9, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_ve_89a87860b9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_ve_89a87860b9 = True
    try:
        value_5 = local_t2p_l125_dfc203f750_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l127_ca7e0756c7_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l124_90f030d837_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l127_ca7e0756c7_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l127_ca7e0756c7_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn_vendor_cosmokit_src_array_ts_difference__d061666aa4(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_t2p_export__f13986a817 = False
def fn_vendor_cosmokit_src_array_ts_t2p_export__f13986a817(state):
    "Generated function: fn_vendor_cosmokit_src_array_ts_t2p_export__f13986a817"
    global _linked_fn_vendor_cosmokit_src_array_ts_t2p_export__f13986a817, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_array_ts_t2p_export__f13986a817:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_array_ts_t2p_export__f13986a817 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_array_ts_t2p_call_ve_89a87860b9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_array_ts_t2p_call_ve_89a87860b9, invoke, clone, state._function_code(fn_vendor_cosmokit_src_array_ts_t2p_call_ve_89a87860b9), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_array_ts:506", "difference", 2.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_t2p_call_ve_d77b884e2c = False
def fn_vendor_cosmokit_src_array_ts_t2p_call_ve_d77b884e2c(state, local_t2p_l128_3a025aedb1_0, local_t2p_l129_56603719a4_1, local_t2p_l130_57da4bd172_2, local_t2p_l131_8161343142_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_array_ts_t2p_call_ve_d77b884e2c"
    if not _by_value:
        local_t2p_l128_3a025aedb1_0 = local_t2p_l128_3a025aedb1_0._value if not local_t2p_l128_3a025aedb1_0._state else local_t2p_l128_3a025aedb1_0.get()
        local_t2p_l129_56603719a4_1 = local_t2p_l129_56603719a4_1._value if not local_t2p_l129_56603719a4_1._state else local_t2p_l129_56603719a4_1.get()
        local_t2p_l131_8161343142_3 = local_t2p_l131_8161343142_3._value if not local_t2p_l131_8161343142_3._state else local_t2p_l131_8161343142_3.get()
    global _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_ve_d77b884e2c, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_ve_d77b884e2c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_ve_d77b884e2c = True
    try:
        value_5 = local_t2p_l129_56603719a4_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l131_8161343142_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l128_3a025aedb1_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l131_8161343142_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l131_8161343142_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn_vendor_cosmokit_src_array_ts_union_725___0edc822523(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_t2p_export__57fca8aeaa = False
def fn_vendor_cosmokit_src_array_ts_t2p_export__57fca8aeaa(state):
    "Generated function: fn_vendor_cosmokit_src_array_ts_t2p_export__57fca8aeaa"
    global _linked_fn_vendor_cosmokit_src_array_ts_t2p_export__57fca8aeaa, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_array_ts_t2p_export__57fca8aeaa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_array_ts_t2p_export__57fca8aeaa = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_array_ts_t2p_call_ve_d77b884e2c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_array_ts_t2p_call_ve_d77b884e2c, invoke, clone, state._function_code(fn_vendor_cosmokit_src_array_ts_t2p_call_ve_d77b884e2c), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_array_ts:725", "union", 2.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_t2p_call_ve_50226c8d35 = False
def fn_vendor_cosmokit_src_array_ts_t2p_call_ve_50226c8d35(state, local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1, local_t2p_l134_a802cd0be7_2, local_t2p_l135_096085a258_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_array_ts_t2p_call_ve_50226c8d35"
    if not _by_value:
        local_t2p_l132_5f21fb8a24_0 = local_t2p_l132_5f21fb8a24_0._value if not local_t2p_l132_5f21fb8a24_0._state else local_t2p_l132_5f21fb8a24_0.get()
        local_t2p_l133_93c8fd8dd5_1 = local_t2p_l133_93c8fd8dd5_1._value if not local_t2p_l133_93c8fd8dd5_1._state else local_t2p_l133_93c8fd8dd5_1.get()
        local_t2p_l135_096085a258_3 = local_t2p_l135_096085a258_3._value if not local_t2p_l135_096085a258_3._state else local_t2p_l135_096085a258_3.get()
    global _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_ve_50226c8d35, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_ve_50226c8d35:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_ve_50226c8d35 = True
    try:
        value_5 = local_t2p_l133_93c8fd8dd5_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l135_096085a258_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l132_5f21fb8a24_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l135_096085a258_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_vendor_cosmokit_src_array_ts_deduplicate_76552848cb(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_t2p_export__12284e53a0 = False
def fn_vendor_cosmokit_src_array_ts_t2p_export__12284e53a0(state):
    "Generated function: fn_vendor_cosmokit_src_array_ts_t2p_export__12284e53a0"
    global _linked_fn_vendor_cosmokit_src_array_ts_t2p_export__12284e53a0, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_array_ts_t2p_export__12284e53a0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_array_ts_t2p_export__12284e53a0 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_array_ts_t2p_call_ve_50226c8d35(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_array_ts_t2p_call_ve_50226c8d35, invoke, clone, state._function_code(fn_vendor_cosmokit_src_array_ts_t2p_call_ve_50226c8d35), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_array_ts:924", "deduplicate", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_t2p_call_ve_84bab0cac9 = False
def fn_vendor_cosmokit_src_array_ts_t2p_call_ve_84bab0cac9(state, local_t2p_l136_ae846fa7aa_0, local_t2p_l137_81d478ef98_1, local_t2p_l138_ca7e7b6362_2, local_t2p_l139_5521bc3a57_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_array_ts_t2p_call_ve_84bab0cac9"
    if not _by_value:
        local_t2p_l136_ae846fa7aa_0 = local_t2p_l136_ae846fa7aa_0._value if not local_t2p_l136_ae846fa7aa_0._state else local_t2p_l136_ae846fa7aa_0.get()
        local_t2p_l137_81d478ef98_1 = local_t2p_l137_81d478ef98_1._value if not local_t2p_l137_81d478ef98_1._state else local_t2p_l137_81d478ef98_1.get()
        local_t2p_l139_5521bc3a57_3 = local_t2p_l139_5521bc3a57_3._value if not local_t2p_l139_5521bc3a57_3._state else local_t2p_l139_5521bc3a57_3.get()
    global _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_ve_84bab0cac9, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_ve_84bab0cac9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_ve_84bab0cac9 = True
    try:
        value_5 = local_t2p_l137_81d478ef98_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l139_5521bc3a57_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l136_ae846fa7aa_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l139_5521bc3a57_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l139_5521bc3a57_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn_vendor_cosmokit_src_array_ts_remove_1080_ebf2e6d55b(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_t2p_export__b92315fbbf = False
def fn_vendor_cosmokit_src_array_ts_t2p_export__b92315fbbf(state):
    "Generated function: fn_vendor_cosmokit_src_array_ts_t2p_export__b92315fbbf"
    global _linked_fn_vendor_cosmokit_src_array_ts_t2p_export__b92315fbbf, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_array_ts_t2p_export__b92315fbbf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_array_ts_t2p_export__b92315fbbf = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_array_ts_t2p_call_ve_84bab0cac9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_array_ts_t2p_call_ve_84bab0cac9, invoke, clone, state._function_code(fn_vendor_cosmokit_src_array_ts_t2p_call_ve_84bab0cac9), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_array_ts:1080", "remove", 2.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_t2p_call_ve_d1c1e9e32b = False
def fn_vendor_cosmokit_src_array_ts_t2p_call_ve_d1c1e9e32b(state, local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1, local_t2p_l142_7614050236_2, local_t2p_l143_6d81c35155_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_array_ts_t2p_call_ve_d1c1e9e32b"
    if not _by_value:
        local_t2p_l140_e536a2cffc_0 = local_t2p_l140_e536a2cffc_0._value if not local_t2p_l140_e536a2cffc_0._state else local_t2p_l140_e536a2cffc_0.get()
        local_t2p_l141_870182163f_1 = local_t2p_l141_870182163f_1._value if not local_t2p_l141_870182163f_1._state else local_t2p_l141_870182163f_1.get()
        local_t2p_l143_6d81c35155_3 = local_t2p_l143_6d81c35155_3._value if not local_t2p_l143_6d81c35155_3._state else local_t2p_l143_6d81c35155_3.get()
    global _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_ve_d1c1e9e32b, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_ve_d1c1e9e32b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_array_ts_t2p_call_ve_d1c1e9e32b = True
    try:
        value_5 = local_t2p_l141_870182163f_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l143_6d81c35155_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l140_e536a2cffc_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l143_6d81c35155_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_vendor_cosmokit_src_array_ts_makeArray_1_0f4aa3ad55(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_t2p_export__3e8db5e245 = False
def fn_vendor_cosmokit_src_array_ts_t2p_export__3e8db5e245(state):
    "Generated function: fn_vendor_cosmokit_src_array_ts_t2p_export__3e8db5e245"
    global _linked_fn_vendor_cosmokit_src_array_ts_t2p_export__3e8db5e245, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_array_ts_t2p_export__3e8db5e245:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_array_ts_t2p_export__3e8db5e245 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_array_ts_t2p_call_ve_d1c1e9e32b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_array_ts_t2p_call_ve_d1c1e9e32b, invoke, clone, state._function_code(fn_vendor_cosmokit_src_array_ts_t2p_call_ve_d1c1e9e32b), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_array_ts:1323", "makeArray", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts__initializa_f16d605550 = False
def fn_vendor_cosmokit_src_array_ts__initializa_f16d605550(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_array_ts__initializa_f16d605550"
    global _linked_fn_vendor_cosmokit_src_array_ts__initializa_f16d605550, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_array_ts__initializa_f16d605550:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_array_ts__initializa_f16d605550 = True
    try:
        value_1 = state.global_vendor_cosmokit_src_array_ts_t2p_module__2a183490bd
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_vendor_cosmokit_src_array_ts_t2p_module__42f31865cb(state)
            def clone():
                return value_2()
            return _Function(fn_vendor_cosmokit_src_array_ts_t2p_module__42f31865cb, invoke, clone, state._function_code(fn_vendor_cosmokit_src_array_ts_t2p_module__42f31865cb), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn_vendor_cosmokit_src_array_ts_t2p_module__1ad8c45f6c(state)
            def clone():
                return value_4()
            return _Function(fn_vendor_cosmokit_src_array_ts_t2p_module__1ad8c45f6c, invoke, clone, state._function_code(fn_vendor_cosmokit_src_array_ts_t2p_module__1ad8c45f6c), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_vendor_cosmokit_src_array_ts_t2p_module__2a183490bd
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn_vendor_cosmokit_src_array_ts_t2p_module__ffa82fa7d1(state)
            def clone():
                return value_8()
            return _Function(fn_vendor_cosmokit_src_array_ts_t2p_module__ffa82fa7d1, invoke, clone, state._function_code(fn_vendor_cosmokit_src_array_ts_t2p_module__ffa82fa7d1), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn_vendor_cosmokit_src_array_ts_t2p_module__760e644568(state)
            def clone():
                return value_10()
            return _Function(fn_vendor_cosmokit_src_array_ts_t2p_module__760e644568, invoke, clone, state._function_code(fn_vendor_cosmokit_src_array_ts_t2p_module__760e644568), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_vendor_cosmokit_src_array_ts_t2p_module__2a183490bd
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "vendor/cosmokit/src/array.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_array_ts_t2p_module__ccbaf39a08 = False
def fn_vendor_cosmokit_src_array_ts_t2p_module__ccbaf39a08(state):
    "Generated function: fn_vendor_cosmokit_src_array_ts_t2p_module__ccbaf39a08"
    global _linked_fn_vendor_cosmokit_src_array_ts_t2p_module__ccbaf39a08, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_array_ts_t2p_module__ccbaf39a08:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_array_ts_t2p_module__ccbaf39a08 = True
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

def fn_vendor_cosmokit_src_array_ts__initializa_e9691d09bb(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_array_ts__initializa_e9691d09bb"
    try:
        value_1 = fn_vendor_cosmokit_src_array_ts__initializa_f16d605550(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
