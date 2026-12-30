# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_string_ts_capitalize_283d1afec6 = False
def fn_vendor_cosmokit_src_string_ts_capitalize_283d1afec6(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_string_ts_capitalize_283d1afec6"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
    global _linked_fn_vendor_cosmokit_src_string_ts_capitalize_283d1afec6, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_string_ts_capitalize_283d1afec6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_string_ts_capitalize_283d1afec6 = True
    try:
        value_5 = local_t2p_l4_683efe3e44_3
        local_t2p_l5_b0cb50bf84_5 = value_5
        value_7 = local_t2p_l5_b0cb50bf84_5
        value_8 = "charAt"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l6_67104717c4_10 = value_10
        value_12 = local_t2p_l5_b0cb50bf84_5
        value_13 = local_t2p_l6_67104717c4_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l7_cf2c831fd4_14 = value_14
        value_16 = local_t2p_l7_cf2c831fd4_14
        value_17 = local_t2p_l5_b0cb50bf84_5
        value_18 = local_t2p_l6_67104717c4_10
        value_19 = 0.0
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_19,))
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l8_73d7c64049_22 = _Cell(value_22)
        value_24 = local_t2p_l8_73d7c64049_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_25, True)
        value_27 = value_26
        local_t2p_l9_48b1474cb7_27 = value_27
        value_29 = local_t2p_l9_48b1474cb7_27
        value_30 = "toUpperCase"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l10_bfb1783f2d_32 = value_32
        value_34 = local_t2p_l9_48b1474cb7_27
        value_35 = local_t2p_l10_bfb1783f2d_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l11_3de17e38ad_36 = value_36
        value_38 = local_t2p_l11_3de17e38ad_36
        value_39 = local_t2p_l9_48b1474cb7_27
        value_40 = local_t2p_l10_bfb1783f2d_32
        value_41 = _Vector([], 0)
        local_t2p_l12_ce5cecb714_41 = _Cell(value_41)
        value_43 = local_t2p_l12_ce5cecb714_41
        value_44 = value_43
        value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_44, True)
        value_46 = value_45
        value_47 = local_t2p_l4_683efe3e44_3
        local_t2p_l13_7c5e0b83ce_47 = value_47
        value_49 = local_t2p_l13_7c5e0b83ce_47
        value_50 = "slice"
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
        value_52 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_49, value_51, True)
        local_t2p_l14_1e0578a88a_52 = value_52
        value_54 = local_t2p_l13_7c5e0b83ce_47
        value_55 = local_t2p_l14_1e0578a88a_52
        value_56 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_54, value_55, True)
        local_t2p_l15_c11a0aeb31_56 = value_56
        value_58 = local_t2p_l15_c11a0aeb31_56
        value_59 = local_t2p_l13_7c5e0b83ce_47
        value_60 = local_t2p_l14_1e0578a88a_52
        value_61 = 1.0
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_61,))
        value_63 = _Cell(value_62)
        value_64 = _Vector([value_63], 1)
        local_t2p_l16_0ee134e0ea_64 = _Cell(value_64)
        value_66 = local_t2p_l16_0ee134e0ea_64
        value_67 = value_66
        value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_58, value_59, value_60, value_67, True)
        value_69 = value_68
        value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_46, value_69, True)
        return value_70
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_71
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_uncapitali_21e54a34b1 = False
def fn_vendor_cosmokit_src_string_ts_uncapitali_21e54a34b1(state, local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l19_4c1a73dcb3_2, local_t2p_l20_414de710bd_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_string_ts_uncapitali_21e54a34b1"
    if not _by_value:
        local_t2p_l20_414de710bd_3 = local_t2p_l20_414de710bd_3._value if not local_t2p_l20_414de710bd_3._state else local_t2p_l20_414de710bd_3.get()
    global _linked_fn_vendor_cosmokit_src_string_ts_uncapitali_21e54a34b1, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_string_ts_uncapitali_21e54a34b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_string_ts_uncapitali_21e54a34b1 = True
    try:
        value_5 = local_t2p_l20_414de710bd_3
        local_t2p_l21_5df930dc86_5 = value_5
        value_7 = local_t2p_l21_5df930dc86_5
        value_8 = "charAt"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l22_ac72df1520_10 = value_10
        value_12 = local_t2p_l21_5df930dc86_5
        value_13 = local_t2p_l22_ac72df1520_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l23_70c7383ef8_14 = value_14
        value_16 = local_t2p_l23_70c7383ef8_14
        value_17 = local_t2p_l21_5df930dc86_5
        value_18 = local_t2p_l22_ac72df1520_10
        value_19 = 0.0
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_19,))
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l24_80c640f929_22 = _Cell(value_22)
        value_24 = local_t2p_l24_80c640f929_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_25, True)
        value_27 = value_26
        local_t2p_l25_e68f9c066f_27 = value_27
        value_29 = local_t2p_l25_e68f9c066f_27
        value_30 = "toLowerCase"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l26_3953cfda15_32 = value_32
        value_34 = local_t2p_l25_e68f9c066f_27
        value_35 = local_t2p_l26_3953cfda15_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l27_bbe1d21ecf_36 = value_36
        value_38 = local_t2p_l27_bbe1d21ecf_36
        value_39 = local_t2p_l25_e68f9c066f_27
        value_40 = local_t2p_l26_3953cfda15_32
        value_41 = _Vector([], 0)
        local_t2p_l28_fa5f01525c_41 = _Cell(value_41)
        value_43 = local_t2p_l28_fa5f01525c_41
        value_44 = value_43
        value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_44, True)
        value_46 = value_45
        value_47 = local_t2p_l20_414de710bd_3
        local_t2p_l29_4c5d1997b2_47 = value_47
        value_49 = local_t2p_l29_4c5d1997b2_47
        value_50 = "slice"
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
        value_52 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_49, value_51, True)
        local_t2p_l30_f4b3324412_52 = value_52
        value_54 = local_t2p_l29_4c5d1997b2_47
        value_55 = local_t2p_l30_f4b3324412_52
        value_56 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_54, value_55, True)
        local_t2p_l31_c45a39a612_56 = value_56
        value_58 = local_t2p_l31_c45a39a612_56
        value_59 = local_t2p_l29_4c5d1997b2_47
        value_60 = local_t2p_l30_f4b3324412_52
        value_61 = 1.0
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_61,))
        value_63 = _Cell(value_62)
        value_64 = _Vector([value_63], 1)
        local_t2p_l32_adacdc6612_64 = _Cell(value_64)
        value_66 = local_t2p_l32_adacdc6612_64
        value_67 = value_66
        value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_58, value_59, value_60, value_67, True)
        value_69 = value_68
        value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_46, value_69, True)
        return value_70
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_71
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_camelCase__7419f5edd7 = False
def fn_vendor_cosmokit_src_string_ts_camelCase__7419f5edd7(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_string_ts_camelCase__7419f5edd7"
    if not _by_value:
        local_t2p_l36_817f2a98e4_3 = local_t2p_l36_817f2a98e4_3._value if not local_t2p_l36_817f2a98e4_3._state else local_t2p_l36_817f2a98e4_3.get()
    global _linked_fn_vendor_cosmokit_src_string_ts_camelCase__7419f5edd7, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e6652cdee45c
    if not _linked_fn_vendor_cosmokit_src_string_ts_camelCase__7419f5edd7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_vendor_cosmokit_src_string_ts_camelCase__7419f5edd7 = True
    try:
        value_5 = local_t2p_l36_817f2a98e4_3
        local_t2p_l37_91a9f6584d_5 = value_5
        value_7 = local_t2p_l37_91a9f6584d_5
        value_8 = "replace"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l38_1ba6fabe56_10 = value_10
        value_12 = local_t2p_l37_91a9f6584d_5
        value_13 = local_t2p_l38_1ba6fabe56_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l39_f5e4bdac94_14 = value_14
        value_16 = local_t2p_l39_f5e4bdac94_14
        value_17 = local_t2p_l37_91a9f6584d_5
        value_18 = local_t2p_l38_1ba6fabe56_10
        value_19 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/[_-][a-z]/g", True)
        value_20 = _Cell(value_19)
        def value_21():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_string_ts_t2p_call_4_bc7f888c50(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_21()
            return _Function(fn_vendor_cosmokit_src_string_ts_t2p_call_4_bc7f888c50, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_call_4_bc7f888c50), (state, ))
        value_22 = value_21()
        value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_22, True)
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_20, value_24], 2)
        local_t2p_l40_8779ef86a9_25 = _Cell(value_25)
        value_27 = local_t2p_l40_8779ef86a9_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_28, True)
        value_30 = value_29
        return value_30
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_tokenize_5_fd86b31f39 = False
def fn_vendor_cosmokit_src_string_ts_tokenize_5_fd86b31f39(state, local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, local_t2p_l43_afdf41e8b9_2, local_t2p_l44_98e87f3811_3, local_t2p_l45_43479e4ff3_4, local_t2p_l46_1d7e83e9bb_5, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_string_ts_tokenize_5_fd86b31f39"
    if not _by_value:
        local_t2p_l44_98e87f3811_3 = local_t2p_l44_98e87f3811_3._value if not local_t2p_l44_98e87f3811_3._state else local_t2p_l44_98e87f3811_3.get()
        local_t2p_l45_43479e4ff3_4 = local_t2p_l45_43479e4ff3_4._value if not local_t2p_l45_43479e4ff3_4._state else local_t2p_l45_43479e4ff3_4.get()
        local_t2p_l46_1d7e83e9bb_5 = local_t2p_l46_1d7e83e9bb_5._value if not local_t2p_l46_1d7e83e9bb_5._state else local_t2p_l46_1d7e83e9bb_5.get()
    global _linked_fn_vendor_cosmokit_src_string_ts_tokenize_5_fd86b31f39, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_string_ts_tokenize_5_fd86b31f39:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_string_ts_tokenize_5_fd86b31f39 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "output", False, True)
        local_t2p_l47_e24738c294_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "state", True, True)
        local_t2p_l48_6e13c3f6c3_9 = value_9
        value_11 = local_t2p_l47_e24738c294_7
        value_12 = _Vector([], 0)
        local_t2p_l49_dfa465f779_12 = _Cell(value_12)
        value_14 = local_t2p_l49_dfa465f779_12
        value_15 = value_14
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_15, True)
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_16, True)
        value_18 = local_t2p_l48_6e13c3f6c3_9
        value_19 = 0.0
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_19,))
        value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_20, True)
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", True, True)
        local_t2p_l50_a93244f920_22 = _Cell(value_22)
        value_24 = local_t2p_l50_a93244f920_22._value if not local_t2p_l50_a93244f920_22._state else local_t2p_l50_a93244f920_22.get()
        value_25 = 0.0
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_25,))
        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_26, True)
        value_28 = local_t2p_l50_a93244f920_22._value if not local_t2p_l50_a93244f920_22._state else local_t2p_l50_a93244f920_22.get()
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_28, True)
        local_t2p_l50_a93244f920_22._value = value_29
        local_t2p_l50_a93244f920_22._state = 0
        while True:
            value_30 = local_t2p_l50_a93244f920_22._value if not local_t2p_l50_a93244f920_22._state else local_t2p_l50_a93244f920_22.get()
            value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30, True)
            value_32 = local_t2p_l44_98e87f3811_3
            value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, "length", True)
            value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_31, value_33, "Lt", True)
            value_35 = value_34
            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
            value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_36, True)
            value_38 = value_37
            if not value_38:
                break
            try:
                value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "code", False, True)
                local_t2p_l51_495981ac44_39 = value_39
                value_41 = local_t2p_l51_495981ac44_39
                value_42 = local_t2p_l44_98e87f3811_3
                local_t2p_l52_4223434bf1_42 = value_42
                value_44 = local_t2p_l52_4223434bf1_42
                value_45 = "charCodeAt"
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                value_47 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_44, value_46, True)
                local_t2p_l53_5fc9cb59f5_47 = value_47
                value_49 = local_t2p_l52_4223434bf1_42
                value_50 = local_t2p_l53_5fc9cb59f5_47
                value_51 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_49, value_50, True)
                local_t2p_l54_0591951947_51 = value_51
                value_53 = local_t2p_l54_0591951947_51
                value_54 = local_t2p_l52_4223434bf1_42
                value_55 = local_t2p_l53_5fc9cb59f5_47
                value_56 = local_t2p_l50_a93244f920_22._value if not local_t2p_l50_a93244f920_22._state else local_t2p_l50_a93244f920_22.get()
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56, True)
                value_58 = _Cell(value_57)
                value_59 = _Vector([value_58], 1)
                local_t2p_l55_88de113ff7_59 = _Cell(value_59)
                value_61 = local_t2p_l55_88de113ff7_59
                value_62 = value_61
                value_63 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_53, value_54, value_55, value_62, True)
                value_64 = value_63
                value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_41, value_64, True)
                local_t2p_l56_3eec12e389_65 = True
                value_67 = local_t2p_l56_3eec12e389_65
                if value_67:
                    value_68 = local_t2p_l51_495981ac44_39
                    value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68, True)
                    value_70 = 65.0
                    value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_70,))
                    value_72 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_69, value_71, "Ge", True)
                    value_73 = value_72
                    value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_73,))
                    local_t2p_l57_b6d032597d_74 = value_74
                    value_76 = local_t2p_l57_b6d032597d_74
                    value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_76, True)
                    if value_77:
                        value_79 = local_t2p_l51_495981ac44_39
                        value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79, True)
                        value_81 = 90.0
                        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_81,))
                        value_83 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_80, value_82, "Le", True)
                        value_84 = value_83
                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_84,))
                        value_78 = value_85
                    else:
                        value_86 = local_t2p_l57_b6d032597d_74
                        value_78 = value_86
                    value_87 = value_78
                    value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_87, True)
                    if value_88:
                        local_t2p_l56_3eec12e389_65 = False
                        value_89 = local_t2p_l48_6e13c3f6c3_9
                        value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_89, True)
                        value_91 = 1.0
                        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_91,))
                        value_93 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_90, value_92, True)
                        value_94 = value_93
                        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_94,))
                        value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_95, True)
                        if value_96:
                            def value_97():
                                nonlocal local_t2p_l44_98e87f3811_3, local_t2p_l45_43479e4ff3_4, local_t2p_l46_1d7e83e9bb_5, local_t2p_l56_3eec12e389_65
                                value_98 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "next", False, True)
                                local_t2p_l58_6c79e4146d_98 = value_98
                                value_100 = local_t2p_l58_6c79e4146d_98
                                value_101 = local_t2p_l44_98e87f3811_3
                                local_t2p_l59_1390630493_101 = value_101
                                value_103 = local_t2p_l59_1390630493_101
                                value_104 = "charCodeAt"
                                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                                value_106 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_103, value_105, True)
                                local_t2p_l60_9f8a8b22eb_106 = value_106
                                value_108 = local_t2p_l59_1390630493_101
                                value_109 = local_t2p_l60_9f8a8b22eb_106
                                value_110 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_108, value_109, True)
                                local_t2p_l61_2f58a2b6a6_110 = value_110
                                value_112 = local_t2p_l61_2f58a2b6a6_110
                                value_113 = local_t2p_l59_1390630493_101
                                value_114 = local_t2p_l60_9f8a8b22eb_106
                                value_115 = local_t2p_l50_a93244f920_22._value if not local_t2p_l50_a93244f920_22._state else local_t2p_l50_a93244f920_22.get()
                                value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_115, True)
                                value_117 = 1.0
                                value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_117,))
                                value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_116, value_118, True)
                                value_120 = _Cell(value_119)
                                value_121 = _Vector([value_120], 1)
                                local_t2p_l62_b3013a9588_121 = _Cell(value_121)
                                value_123 = local_t2p_l62_b3013a9588_121
                                value_124 = value_123
                                value_125 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_112, value_113, value_114, value_124, True)
                                value_126 = value_125
                                value_127 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_100, value_126, True)
                                value_128 = local_t2p_l58_6c79e4146d_98
                                value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_128, True)
                                value_130 = 97.0
                                value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_130,))
                                value_132 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_129, value_131, "Ge", True)
                                value_133 = value_132
                                value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_133,))
                                local_t2p_l63_db453540ac_134 = value_134
                                value_136 = local_t2p_l63_db453540ac_134
                                value_137 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_136, True)
                                if value_137:
                                    value_139 = local_t2p_l58_6c79e4146d_98
                                    value_140 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_139, True)
                                    value_141 = 122.0
                                    value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_141,))
                                    value_143 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_140, value_142, "Le", True)
                                    value_144 = value_143
                                    value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_144,))
                                    value_138 = value_145
                                else:
                                    value_146 = local_t2p_l63_db453540ac_134
                                    value_138 = value_146
                                value_147 = value_138
                                value_148 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_147, True)
                                if value_148:
                                    value_149 = local_t2p_l47_e24738c294_7
                                    value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_149, True)
                                    local_t2p_l64_adcd6ff785_150 = value_150
                                    value_152 = local_t2p_l64_adcd6ff785_150
                                    value_153 = "push"
                                    value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
                                    value_155 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_152, value_154, True)
                                    local_t2p_l65_f9c133897b_155 = value_155
                                    value_157 = local_t2p_l64_adcd6ff785_150
                                    value_158 = local_t2p_l65_f9c133897b_155
                                    value_159 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_157, value_158, True)
                                    local_t2p_l66_5e235f308e_159 = value_159
                                    value_161 = local_t2p_l66_5e235f308e_159
                                    value_162 = local_t2p_l64_adcd6ff785_150
                                    value_163 = local_t2p_l65_f9c133897b_155
                                    value_164 = local_t2p_l46_1d7e83e9bb_5
                                    value_165 = _Cell(value_164)
                                    value_166 = _Vector([value_165], 1)
                                    local_t2p_l67_c324e1f797_166 = _Cell(value_166)
                                    value_168 = local_t2p_l67_c324e1f797_166
                                    value_169 = value_168
                                    value_170 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_161, value_162, value_163, value_169, True)
                                    value_171 = value_170
                                else:
                                    pass
                                value_172 = local_t2p_l47_e24738c294_7
                                value_173 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_172, True)
                                local_t2p_l68_7c1e8a52bd_173 = value_173
                                value_175 = local_t2p_l68_7c1e8a52bd_173
                                value_176 = "push"
                                value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_176,))
                                value_178 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_175, value_177, True)
                                local_t2p_l69_b7c6e616fa_178 = value_178
                                value_180 = local_t2p_l68_7c1e8a52bd_173
                                value_181 = local_t2p_l69_b7c6e616fa_178
                                value_182 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_180, value_181, True)
                                local_t2p_l70_df915044d4_182 = value_182
                                value_184 = local_t2p_l70_df915044d4_182
                                value_185 = local_t2p_l68_7c1e8a52bd_173
                                value_186 = local_t2p_l69_b7c6e616fa_178
                                value_187 = local_t2p_l51_495981ac44_39
                                value_188 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_187, True)
                                value_189 = 32.0
                                value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_189,))
                                value_191 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_188, value_190, True)
                                value_192 = _Cell(value_191)
                                value_193 = _Vector([value_192], 1)
                                local_t2p_l71_410ee583b3_193 = _Cell(value_193)
                                value_195 = local_t2p_l71_410ee583b3_193
                                value_196 = value_195
                                value_197 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_184, value_185, value_186, value_196, True)
                                value_198 = value_197
                            value_97()
                        else:
                            def value_199():
                                nonlocal local_t2p_l44_98e87f3811_3, local_t2p_l45_43479e4ff3_4, local_t2p_l46_1d7e83e9bb_5, local_t2p_l56_3eec12e389_65
                                value_200 = local_t2p_l48_6e13c3f6c3_9
                                value_201 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_200, True)
                                value_202 = 0.0
                                value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_202,))
                                value_204 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_201, value_203, True)
                                value_205 = not (value_204)
                                value_206 = value_205
                                value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_206,))
                                value_208 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_207, True)
                                if value_208:
                                    value_209 = local_t2p_l47_e24738c294_7
                                    value_210 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_209, True)
                                    local_t2p_l72_8a8b358134_210 = value_210
                                    value_212 = local_t2p_l72_8a8b358134_210
                                    value_213 = "push"
                                    value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_213,))
                                    value_215 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_212, value_214, True)
                                    local_t2p_l73_0c46b7f83c_215 = value_215
                                    value_217 = local_t2p_l72_8a8b358134_210
                                    value_218 = local_t2p_l73_0c46b7f83c_215
                                    value_219 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_217, value_218, True)
                                    local_t2p_l74_dfd2936577_219 = value_219
                                    value_221 = local_t2p_l74_dfd2936577_219
                                    value_222 = local_t2p_l72_8a8b358134_210
                                    value_223 = local_t2p_l73_0c46b7f83c_215
                                    value_224 = local_t2p_l46_1d7e83e9bb_5
                                    value_225 = _Cell(value_224)
                                    value_226 = _Vector([value_225], 1)
                                    local_t2p_l75_8904cfc5f1_226 = _Cell(value_226)
                                    value_228 = local_t2p_l75_8904cfc5f1_226
                                    value_229 = value_228
                                    value_230 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_221, value_222, value_223, value_229, True)
                                    value_231 = value_230
                                else:
                                    pass
                                value_232 = local_t2p_l47_e24738c294_7
                                value_233 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_232, True)
                                local_t2p_l76_7abea40ec6_233 = value_233
                                value_235 = local_t2p_l76_7abea40ec6_233
                                value_236 = "push"
                                value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_236,))
                                value_238 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_235, value_237, True)
                                local_t2p_l77_93acd82ba8_238 = value_238
                                value_240 = local_t2p_l76_7abea40ec6_233
                                value_241 = local_t2p_l77_93acd82ba8_238
                                value_242 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_240, value_241, True)
                                local_t2p_l78_74f2c69a00_242 = value_242
                                value_244 = local_t2p_l78_74f2c69a00_242
                                value_245 = local_t2p_l76_7abea40ec6_233
                                value_246 = local_t2p_l77_93acd82ba8_238
                                value_247 = local_t2p_l51_495981ac44_39
                                value_248 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_247, True)
                                value_249 = 32.0
                                value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_249,))
                                value_251 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_248, value_250, True)
                                value_252 = _Cell(value_251)
                                value_253 = _Vector([value_252], 1)
                                local_t2p_l79_e582939d8a_253 = _Cell(value_253)
                                value_255 = local_t2p_l79_e582939d8a_253
                                value_256 = value_255
                                value_257 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_244, value_245, value_246, value_256, True)
                                value_258 = value_257
                            value_199()
                        def value_259():
                            nonlocal local_t2p_l44_98e87f3811_3, local_t2p_l45_43479e4ff3_4, local_t2p_l46_1d7e83e9bb_5, local_t2p_l56_3eec12e389_65
                            value_260 = 1.0
                            value_261 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_260,))
                            local_t2p_l80_57d75c6e32_261 = value_261
                            value_263 = local_t2p_l48_6e13c3f6c3_9
                            value_264 = local_t2p_l80_57d75c6e32_261
                            value_265 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_263, value_264, True)
                            value_266 = local_t2p_l80_57d75c6e32_261
                            value_267 = value_266
                            return value_267
                        value_268 = value_259()
                        value_269 = value_268
                    else:
                        pass
                else:
                    pass
                value_270 = local_t2p_l56_3eec12e389_65
                if value_270:
                    value_271 = local_t2p_l51_495981ac44_39
                    value_272 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_271, True)
                    value_273 = 97.0
                    value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_273,))
                    value_275 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_272, value_274, "Ge", True)
                    value_276 = value_275
                    value_277 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_276,))
                    local_t2p_l81_ac80d6242e_277 = value_277
                    value_279 = local_t2p_l81_ac80d6242e_277
                    value_280 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_279, True)
                    if value_280:
                        value_282 = local_t2p_l51_495981ac44_39
                        value_283 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_282, True)
                        value_284 = 122.0
                        value_285 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_284,))
                        value_286 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_283, value_285, "Le", True)
                        value_287 = value_286
                        value_288 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_287,))
                        value_281 = value_288
                    else:
                        value_289 = local_t2p_l81_ac80d6242e_277
                        value_281 = value_289
                    value_290 = value_281
                    value_291 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_290, True)
                    if value_291:
                        local_t2p_l56_3eec12e389_65 = False
                        value_292 = local_t2p_l47_e24738c294_7
                        value_293 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_292, True)
                        local_t2p_l82_620cd159b2_293 = value_293
                        value_295 = local_t2p_l82_620cd159b2_293
                        value_296 = "push"
                        value_297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_296,))
                        value_298 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_295, value_297, True)
                        local_t2p_l83_8862fa430a_298 = value_298
                        value_300 = local_t2p_l82_620cd159b2_293
                        value_301 = local_t2p_l83_8862fa430a_298
                        value_302 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_300, value_301, True)
                        local_t2p_l84_b80febd6a6_302 = value_302
                        value_304 = local_t2p_l84_b80febd6a6_302
                        value_305 = local_t2p_l82_620cd159b2_293
                        value_306 = local_t2p_l83_8862fa430a_298
                        def value_307():
                            nonlocal local_t2p_l44_98e87f3811_3, local_t2p_l45_43479e4ff3_4, local_t2p_l46_1d7e83e9bb_5, local_t2p_l56_3eec12e389_65
                            value_308 = local_t2p_l51_495981ac44_39
                            value_309 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_308, True)
                            value_310 = _Cell(value_309)
                            value_311 = _Vector([value_310], 1)
                            local_t2p_l85_d19e62c43f_311 = _Cell(value_311)
                            value_313 = local_t2p_l85_d19e62c43f_311
                            value_314 = value_313
                            return value_314
                        value_315 = value_307()
                        value_316 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_304, value_305, value_306, value_315, True)
                        value_317 = value_316
                        def value_318():
                            nonlocal local_t2p_l44_98e87f3811_3, local_t2p_l45_43479e4ff3_4, local_t2p_l46_1d7e83e9bb_5, local_t2p_l56_3eec12e389_65
                            value_319 = 2.0
                            value_320 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_319,))
                            local_t2p_l86_e42fdd540d_320 = value_320
                            value_322 = local_t2p_l48_6e13c3f6c3_9
                            value_323 = local_t2p_l86_e42fdd540d_320
                            value_324 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_322, value_323, True)
                            value_325 = local_t2p_l86_e42fdd540d_320
                            value_326 = value_325
                            return value_326
                        value_327 = value_318()
                        value_328 = value_327
                    else:
                        pass
                else:
                    pass
                value_329 = local_t2p_l56_3eec12e389_65
                if value_329:
                    value_330 = local_t2p_l45_43479e4ff3_4
                    local_t2p_l87_b8501ed3b0_330 = value_330
                    value_332 = local_t2p_l87_b8501ed3b0_330
                    value_333 = "includes"
                    value_334 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_333,))
                    value_335 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_332, value_334, True)
                    local_t2p_l88_53a4f681e3_335 = value_335
                    value_337 = local_t2p_l87_b8501ed3b0_330
                    value_338 = local_t2p_l88_53a4f681e3_335
                    value_339 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_337, value_338, True)
                    local_t2p_l89_8ab40717a2_339 = value_339
                    value_341 = local_t2p_l89_8ab40717a2_339
                    value_342 = local_t2p_l87_b8501ed3b0_330
                    value_343 = local_t2p_l88_53a4f681e3_335
                    value_344 = local_t2p_l51_495981ac44_39
                    value_345 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_344, True)
                    value_346 = _Cell(value_345)
                    value_347 = _Vector([value_346], 1)
                    local_t2p_l90_7eadb0def4_347 = _Cell(value_347)
                    value_349 = local_t2p_l90_7eadb0def4_347
                    value_350 = value_349
                    value_351 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_341, value_342, value_343, value_350, True)
                    value_352 = value_351
                    value_353 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_352, True)
                    if value_353:
                        local_t2p_l56_3eec12e389_65 = False
                        value_354 = local_t2p_l48_6e13c3f6c3_9
                        value_355 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_354, True)
                        value_356 = 0.0
                        value_357 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_356,))
                        value_358 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_355, value_357, True)
                        value_359 = not (value_358)
                        value_360 = value_359
                        value_361 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_360,))
                        value_362 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_361, True)
                        if value_362:
                            def value_363():
                                nonlocal local_t2p_l44_98e87f3811_3, local_t2p_l45_43479e4ff3_4, local_t2p_l46_1d7e83e9bb_5, local_t2p_l56_3eec12e389_65
                                value_364 = local_t2p_l47_e24738c294_7
                                value_365 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_364, True)
                                local_t2p_l91_73f9084c56_365 = value_365
                                value_367 = local_t2p_l91_73f9084c56_365
                                value_368 = "push"
                                value_369 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_368,))
                                value_370 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_367, value_369, True)
                                local_t2p_l92_887e886a3b_370 = value_370
                                value_372 = local_t2p_l91_73f9084c56_365
                                value_373 = local_t2p_l92_887e886a3b_370
                                value_374 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_372, value_373, True)
                                local_t2p_l93_bae8f70828_374 = value_374
                                value_376 = local_t2p_l93_bae8f70828_374
                                value_377 = local_t2p_l91_73f9084c56_365
                                value_378 = local_t2p_l92_887e886a3b_370
                                value_379 = local_t2p_l46_1d7e83e9bb_5
                                value_380 = _Cell(value_379)
                                value_381 = _Vector([value_380], 1)
                                local_t2p_l94_457d2acd90_381 = _Cell(value_381)
                                value_383 = local_t2p_l94_457d2acd90_381
                                value_384 = value_383
                                value_385 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_376, value_377, value_378, value_384, True)
                                value_386 = value_385
                            value_363()
                        else:
                            pass
                        def value_387():
                            nonlocal local_t2p_l44_98e87f3811_3, local_t2p_l45_43479e4ff3_4, local_t2p_l46_1d7e83e9bb_5, local_t2p_l56_3eec12e389_65
                            value_388 = 0.0
                            value_389 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_388,))
                            local_t2p_l95_83189293b8_389 = value_389
                            value_391 = local_t2p_l48_6e13c3f6c3_9
                            value_392 = local_t2p_l95_83189293b8_389
                            value_393 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_391, value_392, True)
                            value_394 = local_t2p_l95_83189293b8_389
                            value_395 = value_394
                            return value_395
                        value_396 = value_387()
                        value_397 = value_396
                    else:
                        pass
                else:
                    pass
                value_398 = local_t2p_l56_3eec12e389_65
                if value_398:
                    value_399 = local_t2p_l47_e24738c294_7
                    value_400 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_399, True)
                    local_t2p_l96_15cb31a92e_400 = value_400
                    value_402 = local_t2p_l96_15cb31a92e_400
                    value_403 = "push"
                    value_404 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_403,))
                    value_405 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_402, value_404, True)
                    local_t2p_l97_710aa6b62f_405 = value_405
                    value_407 = local_t2p_l96_15cb31a92e_400
                    value_408 = local_t2p_l97_710aa6b62f_405
                    value_409 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_407, value_408, True)
                    local_t2p_l98_fb80d8a83a_409 = value_409
                    value_411 = local_t2p_l98_fb80d8a83a_409
                    value_412 = local_t2p_l96_15cb31a92e_400
                    value_413 = local_t2p_l97_710aa6b62f_405
                    value_414 = local_t2p_l51_495981ac44_39
                    value_415 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_414, True)
                    value_416 = _Cell(value_415)
                    value_417 = _Vector([value_416], 1)
                    local_t2p_l99_92f082e013_417 = _Cell(value_417)
                    value_419 = local_t2p_l99_92f082e013_417
                    value_420 = value_419
                    value_421 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_411, value_412, value_413, value_420, True)
                    value_422 = value_421
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_423 = local_t2p_l50_a93244f920_22._value if not local_t2p_l50_a93244f920_22._state else local_t2p_l50_a93244f920_22.get()
                value_424 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_423, True)
                local_t2p_l50_a93244f920_22._value = value_424
                local_t2p_l50_a93244f920_22._state = 0
                value_425 = local_t2p_l50_a93244f920_22._value if not local_t2p_l50_a93244f920_22._state else local_t2p_l50_a93244f920_22.get()
                value_426 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_425, "i", True)
                value_427 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_426, True)
                local_t2p_l100_b145b592de_427 = value_427
                value_429 = local_t2p_l100_b145b592de_427
                value_430 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_429, 1.0, True)
                local_t2p_l101_11840e347f_430 = value_430
                value_432 = local_t2p_l50_a93244f920_22._value if not local_t2p_l50_a93244f920_22._state else local_t2p_l50_a93244f920_22.get()
                value_433 = local_t2p_l101_11840e347f_430
                value_434 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_432, value_433, True)
                value_435 = local_t2p_l100_b145b592de_427
                value_436 = value_435
            except _Continue:
                continue
            except _Break:
                break
        value_437 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "String", True, True)
        local_t2p_l102_cfdbf1cea5_437 = value_437
        value_439 = local_t2p_l102_cfdbf1cea5_437
        value_440 = "fromCharCode"
        value_441 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_440,))
        value_442 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_439, value_441, True)
        local_t2p_l103_c6600a5705_442 = value_442
        value_444 = local_t2p_l102_cfdbf1cea5_437
        value_445 = local_t2p_l103_c6600a5705_442
        value_446 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_444, value_445, True)
        local_t2p_l104_7e36effbcb_446 = value_446
        value_448 = local_t2p_l104_7e36effbcb_446
        value_449 = local_t2p_l102_cfdbf1cea5_437
        value_450 = local_t2p_l103_c6600a5705_442
        value_451 = _Vector([], 0)
        local_t2p_l105_94afa48e74_451 = _Cell(value_451)
        value_453 = local_t2p_l105_94afa48e74_451
        value_454 = local_t2p_l47_e24738c294_7
        value_455 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_454, True)
        value_456 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_453, value_455, True)
        value_457 = local_t2p_l105_94afa48e74_451
        value_458 = value_457
        value_459 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_448, value_449, value_450, value_458, True)
        value_460 = value_459
        return value_460
        value_461 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_461
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_paramCase__26018b259d = False
def fn_vendor_cosmokit_src_string_ts_paramCase__26018b259d(state, local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1, local_t2p_l108_d9cd7b3475_2, local_t2p_l109_9cb708f1bd_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_string_ts_paramCase__26018b259d"
    if not _by_value:
        local_t2p_l109_9cb708f1bd_3 = local_t2p_l109_9cb708f1bd_3._value if not local_t2p_l109_9cb708f1bd_3._state else local_t2p_l109_9cb708f1bd_3.get()
    global _linked_fn_vendor_cosmokit_src_string_ts_paramCase__26018b259d, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_string_ts_paramCase__26018b259d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_string_ts_paramCase__26018b259d = True
    try:
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_string_ts_t2p_call_v_a34cc28f54(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(fn_vendor_cosmokit_src_string_ts_t2p_call_v_a34cc28f54, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_call_v_a34cc28f54), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_string_ts:555", "tokenize", 3.0, "", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l109_9cb708f1bd_3
        value_10 = _Cell(value_9)
        value_11 = 45.0
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_11,))
        value_13 = _Cell(value_12)
        value_14 = 95.0
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_14,))
        value_16 = _Cell(value_15)
        value_17 = _Vector([value_13, value_16], 2)
        local_t2p_l110_ea352cdc7a_17 = _Cell(value_17)
        value_19 = local_t2p_l110_ea352cdc7a_17
        value_20 = value_19
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_20, True)
        value_22 = _Cell(value_21)
        value_23 = 45.0
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_23,))
        value_25 = _Cell(value_24)
        value_26 = _Vector([value_10, value_22, value_25], 3)
        local_t2p_l111_90fcc95819_26 = _Cell(value_26)
        value_28 = local_t2p_l111_90fcc95819_26
        value_29 = value_28
        value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_29, "tokenize", True, True)
        return value_30
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_snakeCase__e619f78be4 = False
def fn_vendor_cosmokit_src_string_ts_snakeCase__e619f78be4(state, local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2, local_t2p_l115_7d3eede67d_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_string_ts_snakeCase__e619f78be4"
    if not _by_value:
        local_t2p_l115_7d3eede67d_3 = local_t2p_l115_7d3eede67d_3._value if not local_t2p_l115_7d3eede67d_3._state else local_t2p_l115_7d3eede67d_3.get()
    global _linked_fn_vendor_cosmokit_src_string_ts_snakeCase__e619f78be4, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_string_ts_snakeCase__e619f78be4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_string_ts_snakeCase__e619f78be4 = True
    try:
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_string_ts_t2p_call_v_a34cc28f54(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(fn_vendor_cosmokit_src_string_ts_t2p_call_v_a34cc28f54, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_call_v_a34cc28f54), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_string_ts:555", "tokenize", 3.0, "", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l115_7d3eede67d_3
        value_10 = _Cell(value_9)
        value_11 = 45.0
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_11,))
        value_13 = _Cell(value_12)
        value_14 = 95.0
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_14,))
        value_16 = _Cell(value_15)
        value_17 = _Vector([value_13, value_16], 2)
        local_t2p_l116_1b5eaeac14_17 = _Cell(value_17)
        value_19 = local_t2p_l116_1b5eaeac14_17
        value_20 = value_19
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_20, True)
        value_22 = _Cell(value_21)
        value_23 = 95.0
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_23,))
        value_25 = _Cell(value_24)
        value_26 = _Vector([value_10, value_22, value_25], 3)
        local_t2p_l117_eddef7ff3e_26 = _Cell(value_26)
        value_28 = local_t2p_l117_eddef7ff3e_26
        value_29 = value_28
        value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_29, "tokenize", True, True)
        return value_30
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_formatProp_cf4972a3bc = False
def fn_vendor_cosmokit_src_string_ts_formatProp_cf4972a3bc(state, local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2, local_t2p_l121_e79894b9e9_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_string_ts_formatProp_cf4972a3bc"
    if not _by_value:
        local_t2p_l121_e79894b9e9_3 = local_t2p_l121_e79894b9e9_3._value if not local_t2p_l121_e79894b9e9_3._state else local_t2p_l121_e79894b9e9_3.get()
    global _linked_fn_vendor_cosmokit_src_string_ts_formatProp_cf4972a3bc, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e6652cdee45c, unit_eb829ee37b31
    if not _linked_fn_vendor_cosmokit_src_string_ts_formatProp_cf4972a3bc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_cosmokit_src_string_ts_formatProp_cf4972a3bc = True
    try:
        value_5 = local_t2p_l121_e79894b9e9_3
        value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_5, True)
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = "string"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = not (value_11)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        if value_15:
            value_16 = "["
            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
            value_18 = local_t2p_l121_e79894b9e9_3
            local_t2p_l122_6062ad4e09_18 = value_18
            value_20 = local_t2p_l122_6062ad4e09_18
            value_21 = "toString"
            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
            value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_20, value_22, True)
            local_t2p_l123_b768544202_23 = value_23
            value_25 = local_t2p_l122_6062ad4e09_18
            value_26 = local_t2p_l123_b768544202_23
            value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_25, value_26, True)
            local_t2p_l124_90f030d837_27 = value_27
            value_29 = local_t2p_l124_90f030d837_27
            value_30 = local_t2p_l122_6062ad4e09_18
            value_31 = local_t2p_l123_b768544202_23
            value_32 = _Vector([], 0)
            local_t2p_l125_dfc203f750_32 = _Cell(value_32)
            value_34 = local_t2p_l125_dfc203f750_32
            value_35 = value_34
            value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_29, value_30, value_31, value_35, True)
            value_37 = value_36
            value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_37, True)
            value_39 = "]"
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
            value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_38, value_40, True)
            value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_17, value_41, True)
            return value_42
        else:
            pass
        value_43 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^[a-z_$][\\w$]*$/i", True)
        local_t2p_l126_a538c967b7_43 = value_43
        value_45 = local_t2p_l126_a538c967b7_43
        value_46 = "test"
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
        value_48 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_45, value_47, True)
        local_t2p_l127_ca7e0756c7_48 = value_48
        value_50 = local_t2p_l126_a538c967b7_43
        value_51 = local_t2p_l127_ca7e0756c7_48
        value_52 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_50, value_51, True)
        local_t2p_l128_3a025aedb1_52 = value_52
        value_54 = local_t2p_l128_3a025aedb1_52
        value_55 = local_t2p_l126_a538c967b7_43
        value_56 = local_t2p_l127_ca7e0756c7_48
        value_57 = local_t2p_l121_e79894b9e9_3
        value_58 = _Cell(value_57)
        value_59 = _Vector([value_58], 1)
        local_t2p_l129_56603719a4_59 = _Cell(value_59)
        value_61 = local_t2p_l129_56603719a4_59
        value_62 = value_61
        value_63 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_54, value_55, value_56, value_62, True)
        value_64 = value_63
        value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_64, True)
        if value_65:
            value_67 = "."
            value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
            value_69 = local_t2p_l121_e79894b9e9_3
            value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_69, True)
            value_71 = ""
            value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
            value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_70, value_72, True)
            value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_68, value_73, True)
            value_66 = value_74
        else:
            value_75 = "["
            value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
            value_77 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
            local_t2p_l130_57da4bd172_77 = value_77
            value_79 = local_t2p_l130_57da4bd172_77
            value_80 = "stringify"
            value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
            value_82 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_79, value_81, True)
            local_t2p_l131_8161343142_82 = value_82
            value_84 = local_t2p_l130_57da4bd172_77
            value_85 = local_t2p_l131_8161343142_82
            value_86 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_84, value_85, True)
            local_t2p_l132_5f21fb8a24_86 = value_86
            value_88 = local_t2p_l132_5f21fb8a24_86
            value_89 = local_t2p_l130_57da4bd172_77
            value_90 = local_t2p_l131_8161343142_82
            value_91 = local_t2p_l121_e79894b9e9_3
            value_92 = _Cell(value_91)
            value_93 = _Vector([value_92], 1)
            local_t2p_l133_93c8fd8dd5_93 = _Cell(value_93)
            value_95 = local_t2p_l133_93c8fd8dd5_93
            value_96 = value_95
            value_97 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_88, value_89, value_90, value_96, True)
            value_98 = value_97
            value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_98, True)
            value_100 = "]"
            value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
            value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_99, value_101, True)
            value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_76, value_102, True)
            value_66 = value_103
        return value_66
        value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_104
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_trimSlash__941bc4fb16 = False
def fn_vendor_cosmokit_src_string_ts_trimSlash__941bc4fb16(state, local_t2p_l134_a802cd0be7_0, local_t2p_l135_096085a258_1, local_t2p_l136_ae846fa7aa_2, local_t2p_l137_81d478ef98_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_string_ts_trimSlash__941bc4fb16"
    if not _by_value:
        local_t2p_l137_81d478ef98_3 = local_t2p_l137_81d478ef98_3._value if not local_t2p_l137_81d478ef98_3._state else local_t2p_l137_81d478ef98_3.get()
    global _linked_fn_vendor_cosmokit_src_string_ts_trimSlash__941bc4fb16, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e6652cdee45c
    if not _linked_fn_vendor_cosmokit_src_string_ts_trimSlash__941bc4fb16:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_vendor_cosmokit_src_string_ts_trimSlash__941bc4fb16 = True
    try:
        value_5 = local_t2p_l137_81d478ef98_3
        local_t2p_l138_ca7e7b6362_5 = value_5
        value_7 = local_t2p_l138_ca7e7b6362_5
        value_8 = "replace"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l139_5521bc3a57_10 = value_10
        value_12 = local_t2p_l138_ca7e7b6362_5
        value_13 = local_t2p_l139_5521bc3a57_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l140_e536a2cffc_14 = value_14
        value_16 = local_t2p_l140_e536a2cffc_14
        value_17 = local_t2p_l138_ca7e7b6362_5
        value_18 = local_t2p_l139_5521bc3a57_10
        value_19 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/\\/$/", True)
        value_20 = _Cell(value_19)
        value_21 = ""
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_20, value_23], 2)
        local_t2p_l141_870182163f_24 = _Cell(value_24)
        value_26 = local_t2p_l141_870182163f_24
        value_27 = value_26
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_27, True)
        value_29 = value_28
        return value_29
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_30
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_sanitize_3_33ed1d752d = False
def fn_vendor_cosmokit_src_string_ts_sanitize_3_33ed1d752d(state, local_t2p_l142_7614050236_0, local_t2p_l143_6d81c35155_1, local_t2p_l144_afba9a0f90_2, local_t2p_l145_0cd52f4c23_3):
    "Generated function: fn_vendor_cosmokit_src_string_ts_sanitize_3_33ed1d752d"
    global _linked_fn_vendor_cosmokit_src_string_ts_sanitize_3_33ed1d752d, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_string_ts_sanitize_3_33ed1d752d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_string_ts_sanitize_3_33ed1d752d = True
    try:
        value_5 = local_t2p_l145_0cd52f4c23_3._value if not local_t2p_l145_0cd52f4c23_3._state else local_t2p_l145_0cd52f4c23_3.get()
        local_t2p_l146_e0c98ecf34_5 = value_5
        value_7 = local_t2p_l146_e0c98ecf34_5
        value_8 = "startsWith"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l147_f90dc91665_10 = value_10
        value_12 = local_t2p_l146_e0c98ecf34_5
        value_13 = local_t2p_l147_f90dc91665_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l148_6d4368a803_14 = value_14
        value_16 = local_t2p_l148_6d4368a803_14
        value_17 = local_t2p_l146_e0c98ecf34_5
        value_18 = local_t2p_l147_f90dc91665_10
        value_19 = "/"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l149_a3697c3e83_22 = _Cell(value_22)
        value_24 = local_t2p_l149_a3697c3e83_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_25, True)
        value_27 = value_26
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_27, True)
        value_29 = not (value_28)
        value_30 = value_29
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_30,))
        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_31, True)
        if value_32:
            value_33 = "/"
            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
            value_35 = local_t2p_l145_0cd52f4c23_3._value if not local_t2p_l145_0cd52f4c23_3._state else local_t2p_l145_0cd52f4c23_3.get()
            value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_34, value_35, True)
            local_t2p_l150_e87f8ce08f_36 = value_36
            value_38 = local_t2p_l150_e87f8ce08f_36
            local_t2p_l145_0cd52f4c23_3._value = value_38
            local_t2p_l145_0cd52f4c23_3._state = 0
            value_39 = local_t2p_l150_e87f8ce08f_36
            value_40 = value_39
            value_41 = value_40
        else:
            pass
        def value_42():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_string_ts_t2p_call_v_2c583e4334(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_42()
            return _Function(fn_vendor_cosmokit_src_string_ts_t2p_call_v_2c583e4334, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_call_v_2c583e4334), (state, ))
        value_43 = value_42()
        value_44 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_string_ts:3673", "trimSlash", 1.0, "", True, True, value_43, True)
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_46 = local_t2p_l145_0cd52f4c23_3._value if not local_t2p_l145_0cd52f4c23_3._state else local_t2p_l145_0cd52f4c23_3.get()
        value_47 = _Cell(value_46)
        value_48 = _Vector([value_47], 1)
        local_t2p_l151_9fc4f6207a_48 = _Cell(value_48)
        value_50 = local_t2p_l151_9fc4f6207a_48
        value_51 = value_50
        value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_44, value_45, value_51, "trimSlash", True, True)
        return value_52
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_53
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_t2p_module_c869eac7ce = False
def fn_vendor_cosmokit_src_string_ts_t2p_module_c869eac7ce(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_module_c869eac7ce"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_module_c869eac7ce, unit_73e301235121, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_module_c869eac7ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_module_c869eac7ce = True
    try:
        value_1 = state.global_vendor_cosmokit_src_string_ts_camelize_1_8c52325fff
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_string_ts_t2p_call_v_f05bedcb74(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_2()
            return _Function(fn_vendor_cosmokit_src_string_ts_t2p_call_v_f05bedcb74, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_call_v_f05bedcb74), (state, ))
        value_3 = value_2()
        value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_string_ts:393", "camelCase", 1.0, "", True, True, value_3, True)
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_4, True)
        value_6 = state.global_vendor_cosmokit_src_string_ts_hyphenate__23a0a28380
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_string_ts_t2p_call_v_6f246aaabf(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_7()
            return _Function(fn_vendor_cosmokit_src_string_ts_t2p_call_v_6f246aaabf, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_call_v_6f246aaabf), (state, ))
        value_8 = value_7()
        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_string_ts:1551", "paramCase", 1.0, "", True, True, value_8, True)
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_6, value_9, True)
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cosmokit_src_string_ts_t2p_module_b76ddcdea0(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_module_b76ddcdea0"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l152_3241db987f_1 = _Cell(value_1)
        value_3 = local_t2p_l152_3241db987f_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_t2p_module_39c6b81b7e = False
def fn_vendor_cosmokit_src_string_ts_t2p_module_39c6b81b7e(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_module_39c6b81b7e"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_module_39c6b81b7e, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_module_39c6b81b7e:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_module_39c6b81b7e = True
    try:
        value_1 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_t2p_module_43fb519bdd = False
def fn_vendor_cosmokit_src_string_ts_t2p_module_43fb519bdd(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_module_43fb519bdd"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_module_43fb519bdd, unit_5f1acd6a945c
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_module_43fb519bdd:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_module_43fb519bdd = True
    try:
        value_1 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_vendor_cosmokit_src_string_ts_t2p_export_9c1bbc9388(state)
            def clone():
                return value_2()
            return _Function(fn_vendor_cosmokit_src_string_ts_t2p_export_9c1bbc9388, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_export_9c1bbc9388), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "capitalize", value_1, "capitalize_66", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke():
                return fn_vendor_cosmokit_src_string_ts_t2p_export_f218c23370(state)
            def clone():
                return value_7()
            return _Function(fn_vendor_cosmokit_src_string_ts_t2p_export_f218c23370, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_export_f218c23370), (state, ))
        value_8 = value_7()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "uncapitalize", value_6, "uncapitalize_222", value_8, True)
        value_10 = _Cell(value_9)
        value_11 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7
        value_11 = value_11._value if not value_11._state else value_11.get()
        def value_12():
            def invoke():
                return fn_vendor_cosmokit_src_string_ts_t2p_export_6a22af8c63(state)
            def clone():
                return value_12()
            return _Function(fn_vendor_cosmokit_src_string_ts_t2p_export_6a22af8c63, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_export_6a22af8c63), (state, ))
        value_13 = value_12()
        value_14 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "camelCase", value_11, "camelCase_393", value_13, True)
        value_15 = _Cell(value_14)
        value_16 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7
        value_16 = value_16._value if not value_16._state else value_16.get()
        def value_17():
            def invoke():
                return fn_vendor_cosmokit_src_string_ts_t2p_export_70bc483147(state)
            def clone():
                return value_17()
            return _Function(fn_vendor_cosmokit_src_string_ts_t2p_export_70bc483147, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_export_70bc483147), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "paramCase", value_16, "paramCase_1551", value_18, True)
        value_20 = _Cell(value_19)
        value_21 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7
        value_21 = value_21._value if not value_21._state else value_21.get()
        def value_22():
            def invoke():
                return fn_vendor_cosmokit_src_string_ts_t2p_export_29466e0e3e(state)
            def clone():
                return value_22()
            return _Function(fn_vendor_cosmokit_src_string_ts_t2p_export_29466e0e3e, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_export_29466e0e3e), (state, ))
        value_23 = value_22()
        value_24 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "snakeCase", value_21, "snakeCase_1694", value_23, True)
        value_25 = _Cell(value_24)
        value_26 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7
        value_26 = value_26._value if not value_26._state else value_26.get()
        def value_27():
            def invoke():
                return fn_vendor_cosmokit_src_string_ts_t2p_export_5e1b189197(state)
            def clone():
                return value_27()
            return _Function(fn_vendor_cosmokit_src_string_ts_t2p_export_5e1b189197, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_export_5e1b189197), (state, ))
        value_28 = value_27()
        value_29 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "camelize", value_26, "camelize_1816", value_28, True)
        value_30 = _Cell(value_29)
        value_31 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7
        value_31 = value_31._value if not value_31._state else value_31.get()
        def value_32():
            def invoke():
                return fn_vendor_cosmokit_src_string_ts_t2p_export_d98c1854fe(state)
            def clone():
                return value_32()
            return _Function(fn_vendor_cosmokit_src_string_ts_t2p_export_d98c1854fe, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_export_d98c1854fe), (state, ))
        value_33 = value_32()
        value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "hyphenate", value_31, "hyphenate_1888", value_33, True)
        value_35 = _Cell(value_34)
        value_36 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7
        value_36 = value_36._value if not value_36._state else value_36.get()
        def value_37():
            def invoke():
                return fn_vendor_cosmokit_src_string_ts_t2p_export_e6a5839c09(state)
            def clone():
                return value_37()
            return _Function(fn_vendor_cosmokit_src_string_ts_t2p_export_e6a5839c09, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_export_e6a5839c09), (state, ))
        value_38 = value_37()
        value_39 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "formatProperty", value_36, "formatProperty_3429", value_38, True)
        value_40 = _Cell(value_39)
        value_41 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7
        value_41 = value_41._value if not value_41._state else value_41.get()
        def value_42():
            def invoke():
                return fn_vendor_cosmokit_src_string_ts_t2p_export_30cc642b53(state)
            def clone():
                return value_42()
            return _Function(fn_vendor_cosmokit_src_string_ts_t2p_export_30cc642b53, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_export_30cc642b53), (state, ))
        value_43 = value_42()
        value_44 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "trimSlash", value_41, "trimSlash_3673", value_43, True)
        value_45 = _Cell(value_44)
        value_46 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7
        value_46 = value_46._value if not value_46._state else value_46.get()
        def value_47():
            def invoke():
                return fn_vendor_cosmokit_src_string_ts_t2p_export_c5abdaf2d4(state)
            def clone():
                return value_47()
            return _Function(fn_vendor_cosmokit_src_string_ts_t2p_export_c5abdaf2d4, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_export_c5abdaf2d4), (state, ))
        value_48 = value_47()
        value_49 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "sanitize", value_46, "sanitize_3819", value_48, True)
        value_50 = _Cell(value_49)
        value_51 = _Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50], 10)
        local_t2p_l153_32630c5be0_51 = _Cell(value_51)
        value_53 = local_t2p_l153_32630c5be0_51
        return value_53
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cosmokit_src_string_ts_t2p_module_d93c160cb0(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_module_d93c160cb0"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l154_d6377fcd0c_1 = _Cell(value_1)
        value_3 = local_t2p_l154_d6377fcd0c_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_t2p_fn_459_2120c6147f = False
def fn_vendor_cosmokit_src_string_ts_t2p_fn_459_2120c6147f(state, local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1, local_t2p_l157_50fb04dc1b_2, local_t2p_l158_d72a5b5a82_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_fn_459_2120c6147f"
    if not _by_value:
        local_t2p_l158_d72a5b5a82_3 = local_t2p_l158_d72a5b5a82_3._value if not local_t2p_l158_d72a5b5a82_3._state else local_t2p_l158_d72a5b5a82_3.get()
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_fn_459_2120c6147f, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_fn_459_2120c6147f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_fn_459_2120c6147f = True
    try:
        value_5 = local_t2p_l158_d72a5b5a82_3
        local_t2p_l159_6525af1b89_5 = value_5
        value_7 = local_t2p_l159_6525af1b89_5
        value_8 = "slice"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l160_dba3228c45_10 = value_10
        value_12 = local_t2p_l159_6525af1b89_5
        value_13 = local_t2p_l160_dba3228c45_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l161_56399994a4_14 = value_14
        value_16 = local_t2p_l161_56399994a4_14
        value_17 = local_t2p_l159_6525af1b89_5
        value_18 = local_t2p_l160_dba3228c45_10
        value_19 = 1.0
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_19,))
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l162_8080691cd2_22 = _Cell(value_22)
        value_24 = local_t2p_l162_8080691cd2_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_25, True)
        value_27 = value_26
        local_t2p_l163_2b47db7f96_27 = value_27
        value_29 = local_t2p_l163_2b47db7f96_27
        value_30 = "toUpperCase"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l164_eedf7b2887_32 = value_32
        value_34 = local_t2p_l163_2b47db7f96_27
        value_35 = local_t2p_l164_eedf7b2887_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l165_e9f40e69ab_36 = value_36
        value_38 = local_t2p_l165_e9f40e69ab_36
        value_39 = local_t2p_l163_2b47db7f96_27
        value_40 = local_t2p_l164_eedf7b2887_32
        value_41 = _Vector([], 0)
        local_t2p_l166_17780fbaaa_41 = _Cell(value_41)
        value_43 = local_t2p_l166_17780fbaaa_41
        value_44 = value_43
        value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_44, True)
        value_46 = value_45
        return value_46
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_t2p_call_4_bc7f888c50 = False
def fn_vendor_cosmokit_src_string_ts_t2p_call_4_bc7f888c50(state, local_t2p_l167_539316a31d_0, local_t2p_l168_b0cb593167_1, local_t2p_l169_cfb1510321_2, local_t2p_l170_ee05324780_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_call_4_bc7f888c50"
    if not _by_value:
        local_t2p_l167_539316a31d_0 = local_t2p_l167_539316a31d_0._value if not local_t2p_l167_539316a31d_0._state else local_t2p_l167_539316a31d_0.get()
        local_t2p_l168_b0cb593167_1 = local_t2p_l168_b0cb593167_1._value if not local_t2p_l168_b0cb593167_1._state else local_t2p_l168_b0cb593167_1.get()
        local_t2p_l170_ee05324780_3 = local_t2p_l170_ee05324780_3._value if not local_t2p_l170_ee05324780_3._state else local_t2p_l170_ee05324780_3.get()
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_4_bc7f888c50, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_4_bc7f888c50:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_4_bc7f888c50 = True
    try:
        value_5 = local_t2p_l170_ee05324780_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l167_539316a31d_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l168_b0cb593167_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l170_ee05324780_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_vendor_cosmokit_src_string_ts_t2p_fn_459_2120c6147f(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_a34cc28f54 = False
def fn_vendor_cosmokit_src_string_ts_t2p_call_v_a34cc28f54(state, local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2, local_t2p_l174_40543aba3e_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_call_v_a34cc28f54"
    if not _by_value:
        local_t2p_l171_a234491217_0 = local_t2p_l171_a234491217_0._value if not local_t2p_l171_a234491217_0._state else local_t2p_l171_a234491217_0.get()
        local_t2p_l172_329f1406cf_1 = local_t2p_l172_329f1406cf_1._value if not local_t2p_l172_329f1406cf_1._state else local_t2p_l172_329f1406cf_1.get()
        local_t2p_l174_40543aba3e_3 = local_t2p_l174_40543aba3e_3._value if not local_t2p_l174_40543aba3e_3._state else local_t2p_l174_40543aba3e_3.get()
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_a34cc28f54, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_a34cc28f54:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_a34cc28f54 = True
    try:
        value_5 = local_t2p_l172_329f1406cf_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l174_40543aba3e_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l171_a234491217_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l174_40543aba3e_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l174_40543aba3e_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l174_40543aba3e_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = fn_vendor_cosmokit_src_string_ts_tokenize_5_fd86b31f39(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_f05bedcb74 = False
def fn_vendor_cosmokit_src_string_ts_t2p_call_v_f05bedcb74(state, local_t2p_l175_9a4619eb6b_0, local_t2p_l176_e12fe5541c_1, local_t2p_l177_6943ff4e80_2, local_t2p_l178_3fae759af4_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_call_v_f05bedcb74"
    if not _by_value:
        local_t2p_l175_9a4619eb6b_0 = local_t2p_l175_9a4619eb6b_0._value if not local_t2p_l175_9a4619eb6b_0._state else local_t2p_l175_9a4619eb6b_0.get()
        local_t2p_l176_e12fe5541c_1 = local_t2p_l176_e12fe5541c_1._value if not local_t2p_l176_e12fe5541c_1._state else local_t2p_l176_e12fe5541c_1.get()
        local_t2p_l178_3fae759af4_3 = local_t2p_l178_3fae759af4_3._value if not local_t2p_l178_3fae759af4_3._state else local_t2p_l178_3fae759af4_3.get()
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_f05bedcb74, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_f05bedcb74:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_f05bedcb74 = True
    try:
        value_5 = local_t2p_l176_e12fe5541c_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l178_3fae759af4_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l175_9a4619eb6b_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l178_3fae759af4_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_vendor_cosmokit_src_string_ts_camelCase__7419f5edd7(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_6f246aaabf = False
def fn_vendor_cosmokit_src_string_ts_t2p_call_v_6f246aaabf(state, local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, local_t2p_l181_d33c509333_2, local_t2p_l182_cadb927072_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_call_v_6f246aaabf"
    if not _by_value:
        local_t2p_l179_3f91bb9e57_0 = local_t2p_l179_3f91bb9e57_0._value if not local_t2p_l179_3f91bb9e57_0._state else local_t2p_l179_3f91bb9e57_0.get()
        local_t2p_l180_1b5db7117d_1 = local_t2p_l180_1b5db7117d_1._value if not local_t2p_l180_1b5db7117d_1._state else local_t2p_l180_1b5db7117d_1.get()
        local_t2p_l182_cadb927072_3 = local_t2p_l182_cadb927072_3._value if not local_t2p_l182_cadb927072_3._state else local_t2p_l182_cadb927072_3.get()
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_6f246aaabf, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_6f246aaabf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_6f246aaabf = True
    try:
        value_5 = local_t2p_l180_1b5db7117d_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l182_cadb927072_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l179_3f91bb9e57_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l182_cadb927072_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_vendor_cosmokit_src_string_ts_paramCase__26018b259d(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_2c583e4334 = False
def fn_vendor_cosmokit_src_string_ts_t2p_call_v_2c583e4334(state, local_t2p_l183_c8ce4b4dfb_0, local_t2p_l184_b59a86a168_1, local_t2p_l185_cf50a3ed13_2, local_t2p_l186_9ff616a9ae_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_call_v_2c583e4334"
    if not _by_value:
        local_t2p_l183_c8ce4b4dfb_0 = local_t2p_l183_c8ce4b4dfb_0._value if not local_t2p_l183_c8ce4b4dfb_0._state else local_t2p_l183_c8ce4b4dfb_0.get()
        local_t2p_l184_b59a86a168_1 = local_t2p_l184_b59a86a168_1._value if not local_t2p_l184_b59a86a168_1._state else local_t2p_l184_b59a86a168_1.get()
        local_t2p_l186_9ff616a9ae_3 = local_t2p_l186_9ff616a9ae_3._value if not local_t2p_l186_9ff616a9ae_3._state else local_t2p_l186_9ff616a9ae_3.get()
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_2c583e4334, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_2c583e4334:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_2c583e4334 = True
    try:
        value_5 = local_t2p_l184_b59a86a168_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l186_9ff616a9ae_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l183_c8ce4b4dfb_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l186_9ff616a9ae_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_vendor_cosmokit_src_string_ts_trimSlash__941bc4fb16(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_8265828b76 = False
def fn_vendor_cosmokit_src_string_ts_t2p_call_v_8265828b76(state, local_t2p_l187_a8ac76b31e_0, local_t2p_l188_42f5e9db0d_1, local_t2p_l189_8a5c294126_2, local_t2p_l190_f685e4f0ec_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_call_v_8265828b76"
    if not _by_value:
        local_t2p_l187_a8ac76b31e_0 = local_t2p_l187_a8ac76b31e_0._value if not local_t2p_l187_a8ac76b31e_0._state else local_t2p_l187_a8ac76b31e_0.get()
        local_t2p_l188_42f5e9db0d_1 = local_t2p_l188_42f5e9db0d_1._value if not local_t2p_l188_42f5e9db0d_1._state else local_t2p_l188_42f5e9db0d_1.get()
        local_t2p_l190_f685e4f0ec_3 = local_t2p_l190_f685e4f0ec_3._value if not local_t2p_l190_f685e4f0ec_3._state else local_t2p_l190_f685e4f0ec_3.get()
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_8265828b76, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_8265828b76:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_8265828b76 = True
    try:
        value_5 = local_t2p_l188_42f5e9db0d_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l190_f685e4f0ec_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l187_a8ac76b31e_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l190_f685e4f0ec_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_vendor_cosmokit_src_string_ts_capitalize_283d1afec6(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cosmokit_src_string_ts_t2p_module_90c1ce3797(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_module_90c1ce3797"
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cosmokit_src_string_ts_t2p_export_9c1bbc9388 = False
def fn_vendor_cosmokit_src_string_ts_t2p_export_9c1bbc9388(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_export_9c1bbc9388"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_9c1bbc9388, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_9c1bbc9388:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_9c1bbc9388 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_string_ts_t2p_call_v_8265828b76(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_string_ts_t2p_call_v_8265828b76, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_call_v_8265828b76), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_string_ts:66", "capitalize", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_2859b357db = False
def fn_vendor_cosmokit_src_string_ts_t2p_call_v_2859b357db(state, local_t2p_l191_cb775d94fb_0, local_t2p_l192_b4c235048b_1, local_t2p_l193_447a231ebb_2, local_t2p_l194_cfeac37c04_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_call_v_2859b357db"
    if not _by_value:
        local_t2p_l191_cb775d94fb_0 = local_t2p_l191_cb775d94fb_0._value if not local_t2p_l191_cb775d94fb_0._state else local_t2p_l191_cb775d94fb_0.get()
        local_t2p_l192_b4c235048b_1 = local_t2p_l192_b4c235048b_1._value if not local_t2p_l192_b4c235048b_1._state else local_t2p_l192_b4c235048b_1.get()
        local_t2p_l194_cfeac37c04_3 = local_t2p_l194_cfeac37c04_3._value if not local_t2p_l194_cfeac37c04_3._state else local_t2p_l194_cfeac37c04_3.get()
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_2859b357db, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_2859b357db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_2859b357db = True
    try:
        value_5 = local_t2p_l192_b4c235048b_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l194_cfeac37c04_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l191_cb775d94fb_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l194_cfeac37c04_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_vendor_cosmokit_src_string_ts_uncapitali_21e54a34b1(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_t2p_export_f218c23370 = False
def fn_vendor_cosmokit_src_string_ts_t2p_export_f218c23370(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_export_f218c23370"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_f218c23370, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_f218c23370:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_f218c23370 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_string_ts_t2p_call_v_2859b357db(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_string_ts_t2p_call_v_2859b357db, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_call_v_2859b357db), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_string_ts:222", "uncapitalize", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_t2p_export_6a22af8c63 = False
def fn_vendor_cosmokit_src_string_ts_t2p_export_6a22af8c63(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_export_6a22af8c63"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_6a22af8c63, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_6a22af8c63:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_6a22af8c63 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_string_ts_t2p_call_v_f05bedcb74(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_string_ts_t2p_call_v_f05bedcb74, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_call_v_f05bedcb74), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_string_ts:393", "camelCase", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_t2p_export_70bc483147 = False
def fn_vendor_cosmokit_src_string_ts_t2p_export_70bc483147(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_export_70bc483147"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_70bc483147, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_70bc483147:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_70bc483147 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_string_ts_t2p_call_v_6f246aaabf(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_string_ts_t2p_call_v_6f246aaabf, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_call_v_6f246aaabf), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_string_ts:1551", "paramCase", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_0d33eccc1e = False
def fn_vendor_cosmokit_src_string_ts_t2p_call_v_0d33eccc1e(state, local_t2p_l195_c327a541d6_0, local_t2p_l196_c7afb23433_1, local_t2p_l197_205f8a75d2_2, local_t2p_l198_da5bf2b888_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_call_v_0d33eccc1e"
    if not _by_value:
        local_t2p_l195_c327a541d6_0 = local_t2p_l195_c327a541d6_0._value if not local_t2p_l195_c327a541d6_0._state else local_t2p_l195_c327a541d6_0.get()
        local_t2p_l196_c7afb23433_1 = local_t2p_l196_c7afb23433_1._value if not local_t2p_l196_c7afb23433_1._state else local_t2p_l196_c7afb23433_1.get()
        local_t2p_l198_da5bf2b888_3 = local_t2p_l198_da5bf2b888_3._value if not local_t2p_l198_da5bf2b888_3._state else local_t2p_l198_da5bf2b888_3.get()
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_0d33eccc1e, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_0d33eccc1e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_0d33eccc1e = True
    try:
        value_5 = local_t2p_l196_c7afb23433_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l198_da5bf2b888_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l195_c327a541d6_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l198_da5bf2b888_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_vendor_cosmokit_src_string_ts_snakeCase__e619f78be4(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_t2p_export_29466e0e3e = False
def fn_vendor_cosmokit_src_string_ts_t2p_export_29466e0e3e(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_export_29466e0e3e"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_29466e0e3e, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_29466e0e3e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_29466e0e3e = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_string_ts_t2p_call_v_0d33eccc1e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_string_ts_t2p_call_v_0d33eccc1e, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_call_v_0d33eccc1e), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_string_ts:1694", "snakeCase", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cosmokit_src_string_ts_t2p_export_5e1b189197(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_export_5e1b189197"
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_string_ts_camelize_1_8c52325fff
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn_vendor_cosmokit_src_string_ts_t2p_export_d98c1854fe(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_export_d98c1854fe"
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_string_ts_hyphenate__23a0a28380
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_f2eb2736e7 = False
def fn_vendor_cosmokit_src_string_ts_t2p_call_v_f2eb2736e7(state, local_t2p_l199_7c77063e68_0, local_t2p_l200_41909c15b8_1, local_t2p_l201_6cec617665_2, local_t2p_l202_29620d5fd4_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_call_v_f2eb2736e7"
    if not _by_value:
        local_t2p_l199_7c77063e68_0 = local_t2p_l199_7c77063e68_0._value if not local_t2p_l199_7c77063e68_0._state else local_t2p_l199_7c77063e68_0.get()
        local_t2p_l200_41909c15b8_1 = local_t2p_l200_41909c15b8_1._value if not local_t2p_l200_41909c15b8_1._state else local_t2p_l200_41909c15b8_1.get()
        local_t2p_l202_29620d5fd4_3 = local_t2p_l202_29620d5fd4_3._value if not local_t2p_l202_29620d5fd4_3._state else local_t2p_l202_29620d5fd4_3.get()
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_f2eb2736e7, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_f2eb2736e7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_f2eb2736e7 = True
    try:
        value_5 = local_t2p_l200_41909c15b8_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l202_29620d5fd4_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l199_7c77063e68_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l202_29620d5fd4_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_vendor_cosmokit_src_string_ts_formatProp_cf4972a3bc(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_t2p_export_e6a5839c09 = False
def fn_vendor_cosmokit_src_string_ts_t2p_export_e6a5839c09(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_export_e6a5839c09"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_e6a5839c09, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_e6a5839c09:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_e6a5839c09 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_string_ts_t2p_call_v_f2eb2736e7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_string_ts_t2p_call_v_f2eb2736e7, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_call_v_f2eb2736e7), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_string_ts:3429", "formatProperty", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_t2p_export_30cc642b53 = False
def fn_vendor_cosmokit_src_string_ts_t2p_export_30cc642b53(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_export_30cc642b53"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_30cc642b53, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_30cc642b53:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_30cc642b53 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_string_ts_t2p_call_v_2c583e4334(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_string_ts_t2p_call_v_2c583e4334, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_call_v_2c583e4334), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_string_ts:3673", "trimSlash", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_292d31d865 = False
def fn_vendor_cosmokit_src_string_ts_t2p_call_v_292d31d865(state, local_t2p_l203_4e0e49947a_0, local_t2p_l204_5d2babe075_1, local_t2p_l205_1523613f66_2, local_t2p_l206_5d7f623191_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_call_v_292d31d865"
    if not _by_value:
        local_t2p_l203_4e0e49947a_0 = local_t2p_l203_4e0e49947a_0._value if not local_t2p_l203_4e0e49947a_0._state else local_t2p_l203_4e0e49947a_0.get()
        local_t2p_l204_5d2babe075_1 = local_t2p_l204_5d2babe075_1._value if not local_t2p_l204_5d2babe075_1._state else local_t2p_l204_5d2babe075_1.get()
        local_t2p_l206_5d7f623191_3 = local_t2p_l206_5d7f623191_3._value if not local_t2p_l206_5d7f623191_3._state else local_t2p_l206_5d7f623191_3.get()
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_292d31d865, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_292d31d865:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_call_v_292d31d865 = True
    try:
        value_5 = local_t2p_l204_5d2babe075_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l206_5d7f623191_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l203_4e0e49947a_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l206_5d7f623191_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = _Cell(value_12)
        value_14 = fn_vendor_cosmokit_src_string_ts_sanitize_3_33ed1d752d(state, value_6, value_8, value_10, value_13)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_t2p_export_c5abdaf2d4 = False
def fn_vendor_cosmokit_src_string_ts_t2p_export_c5abdaf2d4(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_export_c5abdaf2d4"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_c5abdaf2d4, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_c5abdaf2d4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_export_c5abdaf2d4 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_string_ts_t2p_call_v_292d31d865(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_string_ts_t2p_call_v_292d31d865, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_call_v_292d31d865), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_string_ts:3819", "sanitize", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts__initializ_54a2388f9e = False
def fn_vendor_cosmokit_src_string_ts__initializ_54a2388f9e(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_string_ts__initializ_54a2388f9e"
    global _linked_fn_vendor_cosmokit_src_string_ts__initializ_54a2388f9e, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_string_ts__initializ_54a2388f9e:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_string_ts__initializ_54a2388f9e = True
    try:
        value_1 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_vendor_cosmokit_src_string_ts_t2p_module_b76ddcdea0(state)
            def clone():
                return value_2()
            return _Function(fn_vendor_cosmokit_src_string_ts_t2p_module_b76ddcdea0, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_module_b76ddcdea0), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn_vendor_cosmokit_src_string_ts_t2p_module_c869eac7ce(state)
            def clone():
                return value_4()
            return _Function(fn_vendor_cosmokit_src_string_ts_t2p_module_c869eac7ce, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_module_c869eac7ce), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn_vendor_cosmokit_src_string_ts_t2p_module_43fb519bdd(state)
            def clone():
                return value_8()
            return _Function(fn_vendor_cosmokit_src_string_ts_t2p_module_43fb519bdd, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_module_43fb519bdd), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn_vendor_cosmokit_src_string_ts_t2p_module_d93c160cb0(state)
            def clone():
                return value_10()
            return _Function(fn_vendor_cosmokit_src_string_ts_t2p_module_d93c160cb0, invoke, clone, state._function_code(fn_vendor_cosmokit_src_string_ts_t2p_module_d93c160cb0), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "vendor/cosmokit/src/string.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_camelize_1_77d97d85bd = False
def fn_vendor_cosmokit_src_string_ts_camelize_1_77d97d85bd(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_camelize_1_77d97d85bd"
    global _linked_fn_vendor_cosmokit_src_string_ts_camelize_1_77d97d85bd, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_string_ts_camelize_1_77d97d85bd:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_string_ts_camelize_1_77d97d85bd = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "camelize", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_hyphenate__6e5c3e473a = False
def fn_vendor_cosmokit_src_string_ts_hyphenate__6e5c3e473a(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_hyphenate__6e5c3e473a"
    global _linked_fn_vendor_cosmokit_src_string_ts_hyphenate__6e5c3e473a, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_string_ts_hyphenate__6e5c3e473a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_string_ts_hyphenate__6e5c3e473a = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "hyphenate", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_string_ts_t2p_module_a95db4b7a8 = False
def fn_vendor_cosmokit_src_string_ts_t2p_module_a95db4b7a8(state):
    "Generated function: fn_vendor_cosmokit_src_string_ts_t2p_module_a95db4b7a8"
    global _linked_fn_vendor_cosmokit_src_string_ts_t2p_module_a95db4b7a8, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_string_ts_t2p_module_a95db4b7a8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_string_ts_t2p_module_a95db4b7a8 = True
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

def fn_vendor_cosmokit_src_string_ts__initializ_4abd2c5589(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_string_ts__initializ_4abd2c5589"
    try:
        value_1 = fn_vendor_cosmokit_src_string_ts__initializ_54a2388f9e(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
