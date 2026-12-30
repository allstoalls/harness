# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_misc_ts_noop_1122____51314d62ae = False
def fn_vendor_cosmokit_src_misc_ts_noop_1122____51314d62ae(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_noop_1122____51314d62ae"
    global _linked_fn_vendor_cosmokit_src_misc_ts_noop_1122____51314d62ae, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_misc_ts_noop_1122____51314d62ae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_misc_ts_noop_1122____51314d62ae = True
    _leaf_result = None
    value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_4
    return _leaf_result

_linked_fn_vendor_cosmokit_src_misc_ts_isNullable_1_314b81e81f = False
def fn_vendor_cosmokit_src_misc_ts_isNullable_1_314b81e81f(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2, local_t2p_l7_cf2c831fd4_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_isNullable_1_314b81e81f"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_3 = local_t2p_l7_cf2c831fd4_3._value if not local_t2p_l7_cf2c831fd4_3._state else local_t2p_l7_cf2c831fd4_3.get()
    global _linked_fn_vendor_cosmokit_src_misc_ts_isNullable_1_314b81e81f, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_misc_ts_isNullable_1_314b81e81f:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_misc_ts_isNullable_1_314b81e81f = True
    try:
        value_5 = local_t2p_l7_cf2c831fd4_3
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_5, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        local_t2p_l8_73d7c64049_9 = value_9
        value_11 = local_t2p_l8_73d7c64049_9
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
        if value_12:
            value_14 = local_t2p_l8_73d7c64049_9
            value_13 = value_14
        else:
            value_15 = local_t2p_l7_cf2c831fd4_3
            value_16 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_15, value_16, True)
            value_18 = value_17
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
            value_13 = value_19
        value_20 = value_13
        return value_20
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_isNonNullabl_6cf5c2ee8b = False
def fn_vendor_cosmokit_src_misc_ts_isNonNullabl_6cf5c2ee8b(state, local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1, local_t2p_l11_3de17e38ad_2, local_t2p_l12_ce5cecb714_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_isNonNullabl_6cf5c2ee8b"
    if not _by_value:
        local_t2p_l12_ce5cecb714_3 = local_t2p_l12_ce5cecb714_3._value if not local_t2p_l12_ce5cecb714_3._state else local_t2p_l12_ce5cecb714_3.get()
    global _linked_fn_vendor_cosmokit_src_misc_ts_isNonNullabl_6cf5c2ee8b, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_misc_ts_isNonNullabl_6cf5c2ee8b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_misc_ts_isNonNullabl_6cf5c2ee8b = True
    try:
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_5e06bdb15b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_5e06bdb15b, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_5e06bdb15b), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_misc_ts:1212", "isNullable", 1.0, "", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l12_ce5cecb714_3
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_10], 1)
        local_t2p_l13_7c5e0b83ce_11 = _Cell(value_11)
        value_13 = local_t2p_l13_7c5e0b83ce_11
        value_14 = value_13
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_14, "isNullable", True, True)
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        value_17 = not (value_16)
        value_18 = value_17
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
        return value_19
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_isPlainObjec_cb67bcda59 = False
def fn_vendor_cosmokit_src_misc_ts_isPlainObjec_cb67bcda59(state, local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, local_t2p_l17_abcbcd630c_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_isPlainObjec_cb67bcda59"
    if not _by_value:
        local_t2p_l17_abcbcd630c_3 = local_t2p_l17_abcbcd630c_3._value if not local_t2p_l17_abcbcd630c_3._state else local_t2p_l17_abcbcd630c_3.get()
    global _linked_fn_vendor_cosmokit_src_misc_ts_isPlainObjec_cb67bcda59, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_cosmokit_src_misc_ts_isPlainObjec_cb67bcda59:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_cosmokit_src_misc_ts_isPlainObjec_cb67bcda59 = True
    try:
        value_5 = local_t2p_l17_abcbcd630c_3
        local_t2p_l18_8601e4b9fd_5 = _Cell(value_5)
        while True:
            value_7 = True
            if not value_7:
                break
            try:
                value_8 = local_t2p_l18_8601e4b9fd_5._value if not local_t2p_l18_8601e4b9fd_5._state else local_t2p_l18_8601e4b9fd_5.get()
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_8, True)
                if value_9:
                    value_10 = local_t2p_l17_abcbcd630c_3
                    value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_10, True)
                    value_12 = value_11
                    value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                    value_14 = "object"
                    value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                    value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_13, value_15, True)
                    value_17 = value_16
                    value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
                    local_t2p_l18_8601e4b9fd_5._value = value_18
                    local_t2p_l18_8601e4b9fd_5._state = 0
                else:
                    raise _Break()
                value_19 = local_t2p_l18_8601e4b9fd_5._value if not local_t2p_l18_8601e4b9fd_5._state else local_t2p_l18_8601e4b9fd_5.get()
                value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
                if value_20:
                    value_21 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
                    local_t2p_l19_4c1a73dcb3_21 = value_21
                    value_23 = local_t2p_l19_4c1a73dcb3_21
                    value_24 = "isArray"
                    value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                    value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_23, value_25, True)
                    local_t2p_l20_414de710bd_26 = value_26
                    value_28 = local_t2p_l19_4c1a73dcb3_21
                    value_29 = local_t2p_l20_414de710bd_26
                    value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_28, value_29, True)
                    local_t2p_l21_5df930dc86_30 = value_30
                    value_32 = local_t2p_l21_5df930dc86_30
                    value_33 = local_t2p_l19_4c1a73dcb3_21
                    value_34 = local_t2p_l20_414de710bd_26
                    value_35 = local_t2p_l17_abcbcd630c_3
                    value_36 = _Cell(value_35)
                    value_37 = _Vector([value_36], 1)
                    local_t2p_l22_ac72df1520_37 = _Cell(value_37)
                    value_39 = local_t2p_l22_ac72df1520_37
                    value_40 = value_39
                    value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_32, value_33, value_34, value_40, True)
                    value_42 = value_41
                    value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_42, True)
                    value_44 = not (value_43)
                    value_45 = value_44
                    value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
                    local_t2p_l18_8601e4b9fd_5._value = value_46
                    local_t2p_l18_8601e4b9fd_5._state = 0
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
        value_47 = local_t2p_l18_8601e4b9fd_5._value if not local_t2p_l18_8601e4b9fd_5._state else local_t2p_l18_8601e4b9fd_5.get()
        value_48 = value_47
        return value_48
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_49
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_filterKeys_1_2bb0cc3db1 = False
def fn_vendor_cosmokit_src_misc_ts_filterKeys_1_2bb0cc3db1(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, local_t2p_l25_e68f9c066f_2, local_t2p_l26_3953cfda15_3, local_t2p_l27_bbe1d21ecf_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_filterKeys_1_2bb0cc3db1"
    if not _by_value:
        local_t2p_l26_3953cfda15_3 = local_t2p_l26_3953cfda15_3._value if not local_t2p_l26_3953cfda15_3._state else local_t2p_l26_3953cfda15_3.get()
        local_t2p_l27_bbe1d21ecf_4 = local_t2p_l27_bbe1d21ecf_4._value if not local_t2p_l27_bbe1d21ecf_4._state else local_t2p_l27_bbe1d21ecf_4.get()
    global _linked_fn_vendor_cosmokit_src_misc_ts_filterKeys_1_2bb0cc3db1, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_misc_ts_filterKeys_1_2bb0cc3db1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_misc_ts_filterKeys_1_2bb0cc3db1 = True
    try:
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l28_fa5f01525c_6 = value_6
        value_8 = local_t2p_l28_fa5f01525c_6
        value_9 = "fromEntries"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l29_4c5d1997b2_11 = value_11
        value_13 = local_t2p_l28_fa5f01525c_6
        value_14 = local_t2p_l29_4c5d1997b2_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l30_f4b3324412_15 = value_15
        value_17 = local_t2p_l30_f4b3324412_15
        value_18 = local_t2p_l28_fa5f01525c_6
        value_19 = local_t2p_l29_4c5d1997b2_11
        value_20 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l31_c45a39a612_20 = value_20
        value_22 = local_t2p_l31_c45a39a612_20
        value_23 = "entries"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
        local_t2p_l32_adacdc6612_25 = value_25
        value_27 = local_t2p_l31_c45a39a612_20
        value_28 = local_t2p_l32_adacdc6612_25
        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
        local_t2p_l33_2273933e52_29 = value_29
        value_31 = local_t2p_l33_2273933e52_29
        value_32 = local_t2p_l31_c45a39a612_20
        value_33 = local_t2p_l32_adacdc6612_25
        value_34 = local_t2p_l26_3953cfda15_3
        value_35 = _Cell(value_34)
        value_36 = _Vector([value_35], 1)
        local_t2p_l34_ff37ecc8ca_36 = _Cell(value_36)
        value_38 = local_t2p_l34_ff37ecc8ca_36
        value_39 = value_38
        value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_39, True)
        value_41 = value_40
        local_t2p_l35_b2aa569bbd_41 = value_41
        value_43 = local_t2p_l35_b2aa569bbd_41
        value_44 = "filter"
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
        value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_43, value_45, True)
        local_t2p_l36_817f2a98e4_46 = value_46
        value_48 = local_t2p_l35_b2aa569bbd_41
        value_49 = local_t2p_l36_817f2a98e4_46
        value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_48, value_49, True)
        local_t2p_l37_91a9f6584d_50 = value_50
        value_52 = local_t2p_l37_91a9f6584d_50
        value_53 = local_t2p_l35_b2aa569bbd_41
        value_54 = local_t2p_l36_817f2a98e4_46
        value_55 = local_t2p_l27_bbe1d21ecf_4
        value_56 = _Cell(value_55)
        def value_57(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_vendor_cosmokit_src_misc_ts_t2p_call_220_bd3e6ce400(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_58 = capture0._value if not capture0._state else capture0.get()
                value_59 = _storage._copy_e18b50ad06c684(value_58, True)
                value_60 = _Cell(value_59)
                return value_57(value_60)
            return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_call_220_bd3e6ce400, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_call_220_bd3e6ce400), (state, capture0,))
        value_61 = value_57(value_56)
        value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_61, True)
        value_63 = _Cell(value_62)
        value_64 = _Vector([value_63], 1)
        local_t2p_l38_1ba6fabe56_64 = _Cell(value_64)
        value_66 = local_t2p_l38_1ba6fabe56_64
        value_67 = value_66
        value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_52, value_53, value_54, value_67, True)
        value_69 = value_68
        value_70 = _Cell(value_69)
        value_71 = _Vector([value_70], 1)
        local_t2p_l39_f5e4bdac94_71 = _Cell(value_71)
        value_73 = local_t2p_l39_f5e4bdac94_71
        value_74 = value_73
        value_75 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_74, True)
        value_76 = value_75
        return value_76
        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_77
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_mapValues_23_97f0cd5c91 = False
def fn_vendor_cosmokit_src_misc_ts_mapValues_23_97f0cd5c91(state, local_t2p_l40_8779ef86a9_0, local_t2p_l41_2e65edf862_1, local_t2p_l42_cf6373f4d7_2, local_t2p_l43_afdf41e8b9_3, local_t2p_l44_98e87f3811_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_mapValues_23_97f0cd5c91"
    if not _by_value:
        local_t2p_l43_afdf41e8b9_3 = local_t2p_l43_afdf41e8b9_3._value if not local_t2p_l43_afdf41e8b9_3._state else local_t2p_l43_afdf41e8b9_3.get()
        local_t2p_l44_98e87f3811_4 = local_t2p_l44_98e87f3811_4._value if not local_t2p_l44_98e87f3811_4._state else local_t2p_l44_98e87f3811_4.get()
    global _linked_fn_vendor_cosmokit_src_misc_ts_mapValues_23_97f0cd5c91, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_misc_ts_mapValues_23_97f0cd5c91:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_misc_ts_mapValues_23_97f0cd5c91 = True
    try:
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l45_43479e4ff3_6 = value_6
        value_8 = local_t2p_l45_43479e4ff3_6
        value_9 = "fromEntries"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l46_1d7e83e9bb_11 = value_11
        value_13 = local_t2p_l45_43479e4ff3_6
        value_14 = local_t2p_l46_1d7e83e9bb_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l47_e24738c294_15 = value_15
        value_17 = local_t2p_l47_e24738c294_15
        value_18 = local_t2p_l45_43479e4ff3_6
        value_19 = local_t2p_l46_1d7e83e9bb_11
        value_20 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l48_6e13c3f6c3_20 = value_20
        value_22 = local_t2p_l48_6e13c3f6c3_20
        value_23 = "entries"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
        local_t2p_l49_dfa465f779_25 = value_25
        value_27 = local_t2p_l48_6e13c3f6c3_20
        value_28 = local_t2p_l49_dfa465f779_25
        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
        local_t2p_l50_a93244f920_29 = value_29
        value_31 = local_t2p_l50_a93244f920_29
        value_32 = local_t2p_l48_6e13c3f6c3_20
        value_33 = local_t2p_l49_dfa465f779_25
        value_34 = local_t2p_l43_afdf41e8b9_3
        value_35 = _Cell(value_34)
        value_36 = _Vector([value_35], 1)
        local_t2p_l51_495981ac44_36 = _Cell(value_36)
        value_38 = local_t2p_l51_495981ac44_36
        value_39 = value_38
        value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_39, True)
        value_41 = value_40
        local_t2p_l52_4223434bf1_41 = value_41
        value_43 = local_t2p_l52_4223434bf1_41
        value_44 = "map"
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
        value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_43, value_45, True)
        local_t2p_l53_5fc9cb59f5_46 = value_46
        value_48 = local_t2p_l52_4223434bf1_41
        value_49 = local_t2p_l53_5fc9cb59f5_46
        value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_48, value_49, True)
        local_t2p_l54_0591951947_50 = value_50
        value_52 = local_t2p_l54_0591951947_50
        value_53 = local_t2p_l52_4223434bf1_41
        value_54 = local_t2p_l53_5fc9cb59f5_46
        value_55 = local_t2p_l44_98e87f3811_4
        value_56 = _Cell(value_55)
        def value_57(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_vendor_cosmokit_src_misc_ts_t2p_call_247_b3a21e9a02(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_58 = capture0._value if not capture0._state else capture0.get()
                value_59 = _storage._copy_e18b50ad06c684(value_58, True)
                value_60 = _Cell(value_59)
                return value_57(value_60)
            return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_call_247_b3a21e9a02, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_call_247_b3a21e9a02), (state, capture0,))
        value_61 = value_57(value_56)
        value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_61, True)
        value_63 = _Cell(value_62)
        value_64 = _Vector([value_63], 1)
        local_t2p_l55_88de113ff7_64 = _Cell(value_64)
        value_66 = local_t2p_l55_88de113ff7_64
        value_67 = value_66
        value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_52, value_53, value_54, value_67, True)
        value_69 = value_68
        value_70 = _Cell(value_69)
        value_71 = _Vector([value_70], 1)
        local_t2p_l56_3eec12e389_71 = _Cell(value_71)
        value_73 = local_t2p_l56_3eec12e389_71
        value_74 = value_73
        value_75 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_74, True)
        value_76 = value_75
        return value_76
        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_77
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_pick_2714____5c5fafb080 = False
def fn_vendor_cosmokit_src_misc_ts_pick_2714____5c5fafb080(state, local_t2p_l57_b6d032597d_0, local_t2p_l58_6c79e4146d_1, local_t2p_l59_1390630493_2, local_t2p_l60_9f8a8b22eb_3, local_t2p_l61_2f58a2b6a6_4, local_t2p_l62_b3013a9588_5, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_pick_2714____5c5fafb080"
    if not _by_value:
        local_t2p_l60_9f8a8b22eb_3 = local_t2p_l60_9f8a8b22eb_3._value if not local_t2p_l60_9f8a8b22eb_3._state else local_t2p_l60_9f8a8b22eb_3.get()
        local_t2p_l61_2f58a2b6a6_4 = local_t2p_l61_2f58a2b6a6_4._value if not local_t2p_l61_2f58a2b6a6_4._state else local_t2p_l61_2f58a2b6a6_4.get()
        local_t2p_l62_b3013a9588_5 = local_t2p_l62_b3013a9588_5._value if not local_t2p_l62_b3013a9588_5._state else local_t2p_l62_b3013a9588_5.get()
    global _linked_fn_vendor_cosmokit_src_misc_ts_pick_2714____5c5fafb080, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_misc_ts_pick_2714____5c5fafb080:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_misc_ts_pick_2714____5c5fafb080 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
        local_t2p_l63_db453540ac_7 = value_7
        value_9 = local_t2p_l61_2f58a2b6a6_4
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_9, True)
        value_11 = not (value_10)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        if value_14:
            value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l64_adcd6ff785_15 = value_15
            value_17 = local_t2p_l64_adcd6ff785_15
            value_18 = local_t2p_l60_9f8a8b22eb_3
            value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_17, value_18, True)
            value_20 = local_t2p_l64_adcd6ff785_15
            value_21 = value_20
            raise _Return(value_21)
        else:
            pass
        value_22 = local_t2p_l63_db453540ac_7
        value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l65_f9c133897b_23 = value_23
        value_25 = local_t2p_l65_f9c133897b_23
        value_26 = value_25
        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_26, True)
        value_28 = local_t2p_l61_2f58a2b6a6_4
        value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_28, True)
        local_t2p_l66_5e235f308e_29 = value_29
        value_31 = local_t2p_l66_5e235f308e_29
        value_32 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_31, 0.0, True)
        local_t2p_l67_c324e1f797_32 = value_32
        value_34 = None
        try:
            try:
                while True:
                    value_36 = local_t2p_l67_c324e1f797_32
                    value_37 = value_36 >= 0.0
                    value_38 = value_37
                    if not value_38:
                        break
                    try:
                        def value_39():
                            nonlocal local_t2p_l60_9f8a8b22eb_3, local_t2p_l61_2f58a2b6a6_4, local_t2p_l62_b3013a9588_5, local_t2p_l67_c324e1f797_32
                            value_40 = local_t2p_l66_5e235f308e_29
                            value_41 = local_t2p_l67_c324e1f797_32
                            value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_40, value_41, True)
                            local_t2p_l68_7c1e8a52bd_42 = value_42
                            value_44 = local_t2p_l62_b3013a9588_5
                            local_t2p_l69_b7c6e616fa_44 = value_44
                            value_46 = local_t2p_l69_b7c6e616fa_44
                            value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_46, True)
                            if value_47:
                                value_49 = local_t2p_l69_b7c6e616fa_44
                                value_48 = value_49
                            else:
                                value_50 = local_t2p_l60_9f8a8b22eb_3
                                value_51 = local_t2p_l68_7c1e8a52bd_42
                                value_52 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_50, value_51, True)
                                value_53 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
                                value_54 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_52, value_53, True)
                                value_55 = not (value_54)
                                value_56 = value_55
                                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_56,))
                                value_48 = value_57
                            value_58 = value_48
                            value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_58, True)
                            if value_59:
                                value_60 = local_t2p_l63_db453540ac_7
                                value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60, True)
                                local_t2p_l70_df915044d4_61 = value_61
                                value_63 = local_t2p_l68_7c1e8a52bd_42
                                local_t2p_l71_410ee583b3_63 = value_63
                                value_65 = local_t2p_l60_9f8a8b22eb_3
                                value_66 = local_t2p_l68_7c1e8a52bd_42
                                value_67 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_65, value_66, True)
                                local_t2p_l72_8a8b358134_67 = value_67
                                value_69 = local_t2p_l70_df915044d4_61
                                value_70 = local_t2p_l71_410ee583b3_63
                                value_71 = local_t2p_l72_8a8b358134_67
                                value_72 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_69, value_70, value_71, True, True)
                                value_73 = local_t2p_l72_8a8b358134_67
                                value_74 = value_73
                                value_75 = value_74
                            else:
                                pass
                        value_39()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_76():
                            nonlocal local_t2p_l60_9f8a8b22eb_3, local_t2p_l61_2f58a2b6a6_4, local_t2p_l62_b3013a9588_5, local_t2p_l67_c324e1f797_32
                            value_77 = local_t2p_l66_5e235f308e_29
                            value_78 = local_t2p_l67_c324e1f797_32
                            value_79 = value_78 + 1.0
                            value_80 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_77, value_79, True)
                            local_t2p_l67_c324e1f797_32 = value_80
                        value_76()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_35:
                if value_35.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l73_0c46b7f83c_80 = _Cell(value_35.value)
                    value_82 = None
                    try:
                        try:
                            def value_84():
                                nonlocal local_t2p_l60_9f8a8b22eb_3, local_t2p_l61_2f58a2b6a6_4, local_t2p_l62_b3013a9588_5, local_t2p_l67_c324e1f797_32
                                value_85 = local_t2p_l66_5e235f308e_29
                                value_86 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_85, True)
                            value_84()
                        except _Thrown as value_83:
                            if value_83.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l74_dfd2936577_86 = _Cell(value_83.value)
                            else:
                                raise
                    except BaseException as value_83:
                        value_82 = value_83
                    if not isinstance(value_82, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_82):
                                pass
                        except BaseException as value_83:
                            value_82 = value_83
                    if value_82 is not None:
                        raise value_82
                    value_88 = local_t2p_l73_0c46b7f83c_80._value if not local_t2p_l73_0c46b7f83c_80._state else local_t2p_l73_0c46b7f83c_80.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_88, True)
                else:
                    raise
        except BaseException as value_35:
            value_34 = value_35
        if not isinstance(value_34, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_34):
                    value_89 = local_t2p_l66_5e235f308e_29
                    value_90 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_89, True)
            except BaseException as value_35:
                value_34 = value_35
        if value_34 is not None:
            raise value_34
        value_91 = local_t2p_l63_db453540ac_7
        value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_91, True)
        raise _Return(value_92)
        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_93)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_omit_3067____5cef01d567 = False
def fn_vendor_cosmokit_src_misc_ts_omit_3067____5cef01d567(state, local_t2p_l75_8904cfc5f1_0, local_t2p_l76_7abea40ec6_1, local_t2p_l77_93acd82ba8_2, local_t2p_l78_74f2c69a00_3, local_t2p_l79_e582939d8a_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_omit_3067____5cef01d567"
    if not _by_value:
        local_t2p_l78_74f2c69a00_3 = local_t2p_l78_74f2c69a00_3._value if not local_t2p_l78_74f2c69a00_3._state else local_t2p_l78_74f2c69a00_3.get()
        local_t2p_l79_e582939d8a_4 = local_t2p_l79_e582939d8a_4._value if not local_t2p_l79_e582939d8a_4._state else local_t2p_l79_e582939d8a_4.get()
    global _linked_fn_vendor_cosmokit_src_misc_ts_omit_3067____5cef01d567, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_misc_ts_omit_3067____5cef01d567:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_misc_ts_omit_3067____5cef01d567 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
        local_t2p_l80_57d75c6e32_6 = value_6
        value_8 = local_t2p_l79_e582939d8a_4
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_8, True)
        value_10 = not (value_9)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12, True)
        if value_13:
            value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l81_ac80d6242e_14 = value_14
            value_16 = local_t2p_l81_ac80d6242e_14
            value_17 = local_t2p_l78_74f2c69a00_3
            value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_16, value_17, True)
            value_19 = local_t2p_l81_ac80d6242e_14
            value_20 = value_19
            raise _Return(value_20)
        else:
            pass
        value_21 = local_t2p_l80_57d75c6e32_6
        value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l82_620cd159b2_22 = value_22
        value_24 = local_t2p_l82_620cd159b2_22
        value_25 = local_t2p_l78_74f2c69a00_3
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_24, value_25, True)
        value_27 = local_t2p_l82_620cd159b2_22
        value_28 = value_27
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_28, True)
        value_30 = local_t2p_l79_e582939d8a_4
        value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_30, True)
        local_t2p_l83_8862fa430a_31 = value_31
        value_33 = local_t2p_l83_8862fa430a_31
        value_34 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_33, 0.0, True)
        local_t2p_l84_b80febd6a6_34 = value_34
        value_36 = None
        try:
            try:
                while True:
                    value_38 = local_t2p_l84_b80febd6a6_34
                    value_39 = value_38 >= 0.0
                    value_40 = value_39
                    if not value_40:
                        break
                    try:
                        def value_41():
                            nonlocal local_t2p_l78_74f2c69a00_3, local_t2p_l79_e582939d8a_4, local_t2p_l84_b80febd6a6_34
                            value_42 = local_t2p_l83_8862fa430a_31
                            value_43 = local_t2p_l84_b80febd6a6_34
                            value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_42, value_43, True)
                            local_t2p_l85_d19e62c43f_44 = value_44
                            value_46 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
                            local_t2p_l86_e42fdd540d_46 = value_46
                            value_48 = local_t2p_l86_e42fdd540d_46
                            value_49 = "deleteProperty"
                            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
                            value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_48, value_50, True)
                            local_t2p_l87_b8501ed3b0_51 = value_51
                            value_53 = local_t2p_l86_e42fdd540d_46
                            value_54 = local_t2p_l87_b8501ed3b0_51
                            value_55 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_53, value_54, True)
                            local_t2p_l88_53a4f681e3_55 = value_55
                            value_57 = local_t2p_l88_53a4f681e3_55
                            value_58 = local_t2p_l86_e42fdd540d_46
                            value_59 = local_t2p_l87_b8501ed3b0_51
                            value_60 = local_t2p_l80_57d75c6e32_6
                            value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60, True)
                            value_62 = _Cell(value_61)
                            value_63 = local_t2p_l85_d19e62c43f_44
                            value_64 = _Cell(value_63)
                            value_65 = _Vector([value_62, value_64], 2)
                            local_t2p_l89_8ab40717a2_65 = _Cell(value_65)
                            value_67 = local_t2p_l89_8ab40717a2_65
                            value_68 = value_67
                            value_69 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_57, value_58, value_59, value_68, True)
                            value_70 = value_69
                        value_41()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_71():
                            nonlocal local_t2p_l78_74f2c69a00_3, local_t2p_l79_e582939d8a_4, local_t2p_l84_b80febd6a6_34
                            value_72 = local_t2p_l83_8862fa430a_31
                            value_73 = local_t2p_l84_b80febd6a6_34
                            value_74 = value_73 + 1.0
                            value_75 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_72, value_74, True)
                            local_t2p_l84_b80febd6a6_34 = value_75
                        value_71()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_37:
                if value_37.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l90_7eadb0def4_75 = _Cell(value_37.value)
                    value_77 = None
                    try:
                        try:
                            def value_79():
                                nonlocal local_t2p_l78_74f2c69a00_3, local_t2p_l79_e582939d8a_4, local_t2p_l84_b80febd6a6_34
                                value_80 = local_t2p_l83_8862fa430a_31
                                value_81 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_80, True)
                            value_79()
                        except _Thrown as value_78:
                            if value_78.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l91_73f9084c56_81 = _Cell(value_78.value)
                            else:
                                raise
                    except BaseException as value_78:
                        value_77 = value_78
                    if not isinstance(value_77, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_77):
                                pass
                        except BaseException as value_78:
                            value_77 = value_78
                    if value_77 is not None:
                        raise value_77
                    value_83 = local_t2p_l90_7eadb0def4_75._value if not local_t2p_l90_7eadb0def4_75._state else local_t2p_l90_7eadb0def4_75.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_83, True)
                else:
                    raise
        except BaseException as value_37:
            value_36 = value_37
        if not isinstance(value_36, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_36):
                    value_84 = local_t2p_l83_8862fa430a_31
                    value_85 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_84, True)
            except BaseException as value_37:
                value_36 = value_37
        if value_36 is not None:
            raise value_36
        value_86 = local_t2p_l80_57d75c6e32_6
        value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86, True)
        raise _Return(value_87)
        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_88)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_defineProper_831b8747ba = False
def fn_vendor_cosmokit_src_misc_ts_defineProper_831b8747ba(state, local_t2p_l92_887e886a3b_0, local_t2p_l93_bae8f70828_1, local_t2p_l94_457d2acd90_2, local_t2p_l95_83189293b8_3, local_t2p_l96_15cb31a92e_4, local_t2p_l97_710aa6b62f_5, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_defineProper_831b8747ba"
    if not _by_value:
        local_t2p_l95_83189293b8_3 = local_t2p_l95_83189293b8_3._value if not local_t2p_l95_83189293b8_3._state else local_t2p_l95_83189293b8_3.get()
        local_t2p_l96_15cb31a92e_4 = local_t2p_l96_15cb31a92e_4._value if not local_t2p_l96_15cb31a92e_4._state else local_t2p_l96_15cb31a92e_4.get()
        local_t2p_l97_710aa6b62f_5 = local_t2p_l97_710aa6b62f_5._value if not local_t2p_l97_710aa6b62f_5._state else local_t2p_l97_710aa6b62f_5.get()
    global _linked_fn_vendor_cosmokit_src_misc_ts_defineProper_831b8747ba, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_misc_ts_defineProper_831b8747ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_misc_ts_defineProper_831b8747ba = True
    try:
        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l98_fb80d8a83a_7 = value_7
        value_9 = local_t2p_l98_fb80d8a83a_7
        value_10 = "defineProperty"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l99_92f082e013_12 = value_12
        value_14 = local_t2p_l98_fb80d8a83a_7
        value_15 = local_t2p_l99_92f082e013_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l100_b145b592de_16 = value_16
        value_18 = local_t2p_l100_b145b592de_16
        value_19 = local_t2p_l98_fb80d8a83a_7
        value_20 = local_t2p_l99_92f082e013_12
        value_21 = local_t2p_l95_83189293b8_3
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l96_15cb31a92e_4
        value_24 = _Cell(value_23)
        value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l101_11840e347f_25 = value_25
        value_27 = local_t2p_l101_11840e347f_25
        value_28 = True
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_28,))
        value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_27, "writable", value_29, True)
        value_31 = local_t2p_l101_11840e347f_25
        value_32 = local_t2p_l97_710aa6b62f_5
        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_31, "value", value_32, True)
        value_34 = local_t2p_l101_11840e347f_25
        value_35 = False
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
        value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_34, "enumerable", value_36, True)
        value_38 = local_t2p_l101_11840e347f_25
        value_39 = value_38
        value_40 = _Cell(value_39)
        value_41 = _Vector([value_22, value_24, value_40], 3)
        local_t2p_l102_cfdbf1cea5_41 = _Cell(value_41)
        value_43 = local_t2p_l102_cfdbf1cea5_41
        value_44 = value_43
        value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_44, True)
        value_46 = value_45
        return value_46
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_47
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cosmokit_src_misc_ts_t2p_module_b_04e48f2666(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_module_b_04e48f2666"
    try:
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cosmokit_src_misc_ts_t2p_module_d_151e54df2d(state):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_module_d_151e54df2d"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l103_c6600a5705_1 = _Cell(value_1)
        value_3 = local_t2p_l103_c6600a5705_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_module_e_4f2d71da53 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_module_e_4f2d71da53(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_module_e_4f2d71da53"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_module_e_4f2d71da53, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_module_e_4f2d71da53:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_module_e_4f2d71da53 = True
    try:
        value_1 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_module_e_eff9a3f7bc = False
def fn_vendor_cosmokit_src_misc_ts_t2p_module_e_eff9a3f7bc(state):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_module_e_eff9a3f7bc"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_module_e_eff9a3f7bc, unit_5f1acd6a945c
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_module_e_eff9a3f7bc:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_module_e_eff9a3f7bc = True
    try:
        value_1 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3d37ed76f1(state)
            def clone():
                return value_2()
            return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3d37ed76f1, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3d37ed76f1), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "noop", value_1, "noop_1122", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke():
                return fn_vendor_cosmokit_src_misc_ts_t2p_export_v_8d9a973a6c(state)
            def clone():
                return value_7()
            return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_8d9a973a6c, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_8d9a973a6c), (state, ))
        value_8 = value_7()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "isNullable", value_6, "isNullable_1212", value_8, True)
        value_10 = _Cell(value_9)
        value_11 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062
        value_11 = value_11._value if not value_11._state else value_11.get()
        def value_12():
            def invoke():
                return fn_vendor_cosmokit_src_misc_ts_t2p_export_v_222e714a41(state)
            def clone():
                return value_12()
            return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_222e714a41, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_222e714a41), (state, ))
        value_13 = value_12()
        value_14 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "isNonNullable", value_11, "isNonNullable_1404", value_13, True)
        value_15 = _Cell(value_14)
        value_16 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062
        value_16 = value_16._value if not value_16._state else value_16.get()
        def value_17():
            def invoke():
                return fn_vendor_cosmokit_src_misc_ts_t2p_export_v_bfb0c7db42(state)
            def clone():
                return value_17()
            return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_bfb0c7db42, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_bfb0c7db42), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "isPlainObject", value_16, "isPlainObject_1553", value_18, True)
        value_20 = _Cell(value_19)
        value_21 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062
        value_21 = value_21._value if not value_21._state else value_21.get()
        def value_22():
            def invoke():
                return fn_vendor_cosmokit_src_misc_ts_t2p_export_v_b3aa404ac1(state)
            def clone():
                return value_22()
            return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_b3aa404ac1, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_b3aa404ac1), (state, ))
        value_23 = value_22()
        value_24 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "filterKeys", value_21, "filterKeys_1717", value_23, True)
        value_25 = _Cell(value_24)
        value_26 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062
        value_26 = value_26._value if not value_26._state else value_26.get()
        def value_27():
            def invoke():
                return fn_vendor_cosmokit_src_misc_ts_t2p_export_v_9163b0e46a(state)
            def clone():
                return value_27()
            return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_9163b0e46a, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_9163b0e46a), (state, ))
        value_28 = value_27()
        value_29 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "mapValues", value_26, "mapValues_2329", value_28, True)
        value_30 = _Cell(value_29)
        value_31 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062
        value_31 = value_31._value if not value_31._state else value_31.get()
        def value_32():
            def invoke():
                return fn_vendor_cosmokit_src_misc_ts_t2p_export_v_9163b0e46a(state)
            def clone():
                return value_32()
            return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_9163b0e46a, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_9163b0e46a), (state, ))
        value_33 = value_32()
        value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "valueMap", value_31, "mapValues_2329", value_33, True)
        value_35 = _Cell(value_34)
        value_36 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062
        value_36 = value_36._value if not value_36._state else value_36.get()
        def value_37():
            def invoke():
                return fn_vendor_cosmokit_src_misc_ts_t2p_export_v_f39a5511b3(state)
            def clone():
                return value_37()
            return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_f39a5511b3, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_f39a5511b3), (state, ))
        value_38 = value_37()
        value_39 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "pick", value_36, "pick_2714", value_38, True)
        value_40 = _Cell(value_39)
        value_41 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062
        value_41 = value_41._value if not value_41._state else value_41.get()
        def value_42():
            def invoke():
                return fn_vendor_cosmokit_src_misc_ts_t2p_export_v_07b251fecc(state)
            def clone():
                return value_42()
            return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_07b251fecc, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_07b251fecc), (state, ))
        value_43 = value_42()
        value_44 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "omit", value_41, "omit_3067", value_43, True)
        value_45 = _Cell(value_44)
        value_46 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062
        value_46 = value_46._value if not value_46._state else value_46.get()
        def value_47():
            def invoke():
                return fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3540e13cd9(state)
            def clone():
                return value_47()
            return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3540e13cd9, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3540e13cd9), (state, ))
        value_48 = value_47()
        value_49 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "defineProperty", value_46, "defineProperty_3380", value_48, True)
        value_50 = _Cell(value_49)
        value_51 = _Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50], 10)
        local_t2p_l104_7e36effbcb_51 = _Cell(value_51)
        value_53 = local_t2p_l104_7e36effbcb_51
        return value_53
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cosmokit_src_misc_ts_t2p_module_i_73b1fe7773(state):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_module_i_73b1fe7773"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l105_94afa48e74_1 = _Cell(value_1)
        value_3 = local_t2p_l105_94afa48e74_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_5e06bdb15b = False
def fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_5e06bdb15b(state, local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1, local_t2p_l108_d9cd7b3475_2, local_t2p_l109_9cb708f1bd_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_5e06bdb15b"
    if not _by_value:
        local_t2p_l106_ce297db04e_0 = local_t2p_l106_ce297db04e_0._value if not local_t2p_l106_ce297db04e_0._state else local_t2p_l106_ce297db04e_0.get()
        local_t2p_l107_4e12ac27c8_1 = local_t2p_l107_4e12ac27c8_1._value if not local_t2p_l107_4e12ac27c8_1._state else local_t2p_l107_4e12ac27c8_1.get()
        local_t2p_l109_9cb708f1bd_3 = local_t2p_l109_9cb708f1bd_3._value if not local_t2p_l109_9cb708f1bd_3._state else local_t2p_l109_9cb708f1bd_3.get()
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_5e06bdb15b, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_5e06bdb15b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_5e06bdb15b = True
    try:
        value_5 = local_t2p_l107_4e12ac27c8_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l109_9cb708f1bd_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l106_ce297db04e_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l109_9cb708f1bd_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_vendor_cosmokit_src_misc_ts_isNullable_1_314b81e81f(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_fn_2207__1a2c4866f9 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_fn_2207__1a2c4866f9(state, local_t2p_l110_ea352cdc7a_0, local_t2p_l111_90fcc95819_1, local_t2p_l112_d2555c70f0_2, local_t2p_l113_2af19f2002_3, local_t2p_l114_c1b047f1d0_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_fn_2207__1a2c4866f9"
    if not _by_value:
        local_t2p_l110_ea352cdc7a_0 = local_t2p_l110_ea352cdc7a_0._value if not local_t2p_l110_ea352cdc7a_0._state else local_t2p_l110_ea352cdc7a_0.get()
        local_t2p_l114_c1b047f1d0_4 = local_t2p_l114_c1b047f1d0_4._value if not local_t2p_l114_c1b047f1d0_4._state else local_t2p_l114_c1b047f1d0_4.get()
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_fn_2207__1a2c4866f9, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_fn_2207__1a2c4866f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_fn_2207__1a2c4866f9 = True
    try:
        value_6 = local_t2p_l114_c1b047f1d0_4
        value_7 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_6, True)
        local_t2p_l115_7d3eede67d_7 = value_7
        local_t2p_l116_1b5eaeac14_8 = _Cell(None, False)
        value_10 = None
        try:
            try:
                value_12 = local_t2p_l115_7d3eede67d_7
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_12, 0.0, True)
                local_t2p_l116_1b5eaeac14_8._value = value_13
                local_t2p_l116_1b5eaeac14_8._state = 0
            except _Thrown as value_11:
                if value_11.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l117_eddef7ff3e_13 = _Cell(value_11.value)
                    value_15 = None
                    try:
                        try:
                            def value_17():
                                nonlocal local_t2p_l110_ea352cdc7a_0, local_t2p_l114_c1b047f1d0_4
                                value_18 = None
                                try:
                                    try:
                                        value_20 = local_t2p_l115_7d3eede67d_7
                                        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_20, True)
                                    except _Thrown as value_19:
                                        if value_19.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l118_0f6ac37989_21 = _Cell(value_19.value)
                                        else:
                                            raise
                                except BaseException as value_19:
                                    value_18 = value_19
                                if not isinstance(value_18, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_18):
                                            pass
                                    except BaseException as value_19:
                                        value_18 = value_19
                                if value_18 is not None:
                                    raise value_18
                            value_17()
                        except _Thrown as value_16:
                            if value_16.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l119_ee62bc8e3f_22 = _Cell(value_16.value)
                            else:
                                raise
                    except BaseException as value_16:
                        value_15 = value_16
                    if not isinstance(value_15, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_15):
                                pass
                        except BaseException as value_16:
                            value_15 = value_16
                    if value_15 is not None:
                        raise value_15
                    value_24 = local_t2p_l117_eddef7ff3e_13._value if not local_t2p_l117_eddef7ff3e_13._state else local_t2p_l117_eddef7ff3e_13.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_24, True)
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
        value_25 = local_t2p_l116_1b5eaeac14_8._value if not local_t2p_l116_1b5eaeac14_8._state else local_t2p_l116_1b5eaeac14_8.get()
        value_26 = value_25
        local_t2p_l120_83e9545801_26 = value_26
        local_t2p_l121_e79894b9e9_27 = _Cell(None, False)
        value_29 = None
        try:
            try:
                value_31 = local_t2p_l115_7d3eede67d_7
                value_32 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_31, 1.0, True)
                local_t2p_l121_e79894b9e9_27._value = value_32
                local_t2p_l121_e79894b9e9_27._state = 0
            except _Thrown as value_30:
                if value_30.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l122_6062ad4e09_32 = _Cell(value_30.value)
                    value_34 = None
                    try:
                        try:
                            def value_36():
                                nonlocal local_t2p_l110_ea352cdc7a_0, local_t2p_l114_c1b047f1d0_4
                                value_37 = None
                                try:
                                    try:
                                        value_39 = local_t2p_l115_7d3eede67d_7
                                        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_39, True)
                                    except _Thrown as value_38:
                                        if value_38.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l123_b768544202_40 = _Cell(value_38.value)
                                        else:
                                            raise
                                except BaseException as value_38:
                                    value_37 = value_38
                                if not isinstance(value_37, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_37):
                                            pass
                                    except BaseException as value_38:
                                        value_37 = value_38
                                if value_37 is not None:
                                    raise value_37
                            value_36()
                        except _Thrown as value_35:
                            if value_35.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l124_90f030d837_41 = _Cell(value_35.value)
                            else:
                                raise
                    except BaseException as value_35:
                        value_34 = value_35
                    if not isinstance(value_34, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_34):
                                pass
                        except BaseException as value_35:
                            value_34 = value_35
                    if value_34 is not None:
                        raise value_34
                    value_43 = local_t2p_l122_6062ad4e09_32._value if not local_t2p_l122_6062ad4e09_32._state else local_t2p_l122_6062ad4e09_32.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_43, True)
                else:
                    raise
        except BaseException as value_30:
            value_29 = value_30
        if not isinstance(value_29, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_29):
                    pass
            except BaseException as value_30:
                value_29 = value_30
        if value_29 is not None:
            raise value_29
        value_44 = local_t2p_l121_e79894b9e9_27._value if not local_t2p_l121_e79894b9e9_27._state else local_t2p_l121_e79894b9e9_27.get()
        value_45 = value_44
        local_t2p_l125_dfc203f750_45 = value_45
        value_47 = local_t2p_l115_7d3eede67d_7
        value_48 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_47, 2.0, True)
        value_49 = local_t2p_l110_ea352cdc7a_0
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_51 = local_t2p_l120_83e9545801_26
        value_52 = _Cell(value_51)
        value_53 = local_t2p_l125_dfc203f750_45
        value_54 = _Cell(value_53)
        value_55 = _Vector([value_52, value_54], 2)
        local_t2p_l126_a538c967b7_55 = _Cell(value_55)
        value_57 = local_t2p_l126_a538c967b7_55
        value_58 = value_57
        value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_49, value_50, value_58, "filter", True, True)
        raise _Return(value_59)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_220_bd3e6ce400 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_call_220_bd3e6ce400(state, local_t2p_l127_ca7e0756c7_0, local_t2p_l128_3a025aedb1_1, local_t2p_l129_56603719a4_2, local_t2p_l130_57da4bd172_3, local_t2p_l131_8161343142_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_call_220_bd3e6ce400"
    if not _by_value:
        local_t2p_l127_ca7e0756c7_0 = local_t2p_l127_ca7e0756c7_0._value if not local_t2p_l127_ca7e0756c7_0._state else local_t2p_l127_ca7e0756c7_0.get()
        local_t2p_l128_3a025aedb1_1 = local_t2p_l128_3a025aedb1_1._value if not local_t2p_l128_3a025aedb1_1._state else local_t2p_l128_3a025aedb1_1.get()
        local_t2p_l129_56603719a4_2 = local_t2p_l129_56603719a4_2._value if not local_t2p_l129_56603719a4_2._state else local_t2p_l129_56603719a4_2.get()
        local_t2p_l131_8161343142_4 = local_t2p_l131_8161343142_4._value if not local_t2p_l131_8161343142_4._state else local_t2p_l131_8161343142_4.get()
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_220_bd3e6ce400, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_220_bd3e6ce400:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_220_bd3e6ce400 = True
    try:
        value_6 = local_t2p_l127_ca7e0756c7_0
        value_7 = local_t2p_l131_8161343142_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l128_3a025aedb1_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l129_56603719a4_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l131_8161343142_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = fn_vendor_cosmokit_src_misc_ts_t2p_fn_2207__1a2c4866f9(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_fn_2476__a877e0f3ed = False
def fn_vendor_cosmokit_src_misc_ts_t2p_fn_2476__a877e0f3ed(state, local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1, local_t2p_l134_a802cd0be7_2, local_t2p_l135_096085a258_3, local_t2p_l136_ae846fa7aa_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_fn_2476__a877e0f3ed"
    if not _by_value:
        local_t2p_l132_5f21fb8a24_0 = local_t2p_l132_5f21fb8a24_0._value if not local_t2p_l132_5f21fb8a24_0._state else local_t2p_l132_5f21fb8a24_0.get()
        local_t2p_l136_ae846fa7aa_4 = local_t2p_l136_ae846fa7aa_4._value if not local_t2p_l136_ae846fa7aa_4._state else local_t2p_l136_ae846fa7aa_4.get()
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_fn_2476__a877e0f3ed, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_fn_2476__a877e0f3ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_fn_2476__a877e0f3ed = True
    try:
        value_6 = local_t2p_l136_ae846fa7aa_4
        value_7 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_6, True)
        local_t2p_l137_81d478ef98_7 = value_7
        local_t2p_l138_ca7e7b6362_8 = _Cell(None, False)
        value_10 = None
        try:
            try:
                value_12 = local_t2p_l137_81d478ef98_7
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_12, 0.0, True)
                local_t2p_l138_ca7e7b6362_8._value = value_13
                local_t2p_l138_ca7e7b6362_8._state = 0
            except _Thrown as value_11:
                if value_11.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l139_5521bc3a57_13 = _Cell(value_11.value)
                    value_15 = None
                    try:
                        try:
                            def value_17():
                                nonlocal local_t2p_l132_5f21fb8a24_0, local_t2p_l136_ae846fa7aa_4
                                value_18 = None
                                try:
                                    try:
                                        value_20 = local_t2p_l137_81d478ef98_7
                                        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_20, True)
                                    except _Thrown as value_19:
                                        if value_19.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l140_e536a2cffc_21 = _Cell(value_19.value)
                                        else:
                                            raise
                                except BaseException as value_19:
                                    value_18 = value_19
                                if not isinstance(value_18, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_18):
                                            pass
                                    except BaseException as value_19:
                                        value_18 = value_19
                                if value_18 is not None:
                                    raise value_18
                            value_17()
                        except _Thrown as value_16:
                            if value_16.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l141_870182163f_22 = _Cell(value_16.value)
                            else:
                                raise
                    except BaseException as value_16:
                        value_15 = value_16
                    if not isinstance(value_15, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_15):
                                pass
                        except BaseException as value_16:
                            value_15 = value_16
                    if value_15 is not None:
                        raise value_15
                    value_24 = local_t2p_l139_5521bc3a57_13._value if not local_t2p_l139_5521bc3a57_13._state else local_t2p_l139_5521bc3a57_13.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_24, True)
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
        value_25 = local_t2p_l138_ca7e7b6362_8._value if not local_t2p_l138_ca7e7b6362_8._state else local_t2p_l138_ca7e7b6362_8.get()
        value_26 = value_25
        local_t2p_l142_7614050236_26 = value_26
        local_t2p_l143_6d81c35155_27 = _Cell(None, False)
        value_29 = None
        try:
            try:
                value_31 = local_t2p_l137_81d478ef98_7
                value_32 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_31, 1.0, True)
                local_t2p_l143_6d81c35155_27._value = value_32
                local_t2p_l143_6d81c35155_27._state = 0
            except _Thrown as value_30:
                if value_30.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l144_afba9a0f90_32 = _Cell(value_30.value)
                    value_34 = None
                    try:
                        try:
                            def value_36():
                                nonlocal local_t2p_l132_5f21fb8a24_0, local_t2p_l136_ae846fa7aa_4
                                value_37 = None
                                try:
                                    try:
                                        value_39 = local_t2p_l137_81d478ef98_7
                                        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_39, True)
                                    except _Thrown as value_38:
                                        if value_38.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l145_0cd52f4c23_40 = _Cell(value_38.value)
                                        else:
                                            raise
                                except BaseException as value_38:
                                    value_37 = value_38
                                if not isinstance(value_37, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_37):
                                            pass
                                    except BaseException as value_38:
                                        value_37 = value_38
                                if value_37 is not None:
                                    raise value_37
                            value_36()
                        except _Thrown as value_35:
                            if value_35.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l146_e0c98ecf34_41 = _Cell(value_35.value)
                            else:
                                raise
                    except BaseException as value_35:
                        value_34 = value_35
                    if not isinstance(value_34, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_34):
                                pass
                        except BaseException as value_35:
                            value_34 = value_35
                    if value_34 is not None:
                        raise value_34
                    value_43 = local_t2p_l144_afba9a0f90_32._value if not local_t2p_l144_afba9a0f90_32._state else local_t2p_l144_afba9a0f90_32.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_43, True)
                else:
                    raise
        except BaseException as value_30:
            value_29 = value_30
        if not isinstance(value_29, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_29):
                    pass
            except BaseException as value_30:
                value_29 = value_30
        if value_29 is not None:
            raise value_29
        value_44 = local_t2p_l143_6d81c35155_27._value if not local_t2p_l143_6d81c35155_27._state else local_t2p_l143_6d81c35155_27.get()
        value_45 = value_44
        local_t2p_l147_f90dc91665_45 = value_45
        value_47 = local_t2p_l137_81d478ef98_7
        value_48 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_47, 2.0, True)
        value_49 = local_t2p_l142_7614050236_26
        value_50 = _Cell(value_49)
        value_51 = local_t2p_l132_5f21fb8a24_0
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_53 = local_t2p_l147_f90dc91665_45
        value_54 = _Cell(value_53)
        value_55 = local_t2p_l142_7614050236_26
        value_56 = _Cell(value_55)
        value_57 = _Vector([value_54, value_56], 2)
        local_t2p_l148_6d4368a803_57 = _Cell(value_57)
        value_59 = local_t2p_l148_6d4368a803_57
        value_60 = value_59
        value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_51, value_52, value_60, "transform", True, True)
        value_62 = _Cell(value_61)
        value_63 = _Vector([value_50, value_62], 2)
        local_t2p_l149_a3697c3e83_63 = _Cell(value_63)
        value_65 = local_t2p_l149_a3697c3e83_63
        value_66 = value_65
        value_67 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_66, True)
        raise _Return(value_67)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_247_b3a21e9a02 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_call_247_b3a21e9a02(state, local_t2p_l150_e87f8ce08f_0, local_t2p_l151_9fc4f6207a_1, local_t2p_l152_3241db987f_2, local_t2p_l153_32630c5be0_3, local_t2p_l154_d6377fcd0c_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_call_247_b3a21e9a02"
    if not _by_value:
        local_t2p_l150_e87f8ce08f_0 = local_t2p_l150_e87f8ce08f_0._value if not local_t2p_l150_e87f8ce08f_0._state else local_t2p_l150_e87f8ce08f_0.get()
        local_t2p_l151_9fc4f6207a_1 = local_t2p_l151_9fc4f6207a_1._value if not local_t2p_l151_9fc4f6207a_1._state else local_t2p_l151_9fc4f6207a_1.get()
        local_t2p_l152_3241db987f_2 = local_t2p_l152_3241db987f_2._value if not local_t2p_l152_3241db987f_2._state else local_t2p_l152_3241db987f_2.get()
        local_t2p_l154_d6377fcd0c_4 = local_t2p_l154_d6377fcd0c_4._value if not local_t2p_l154_d6377fcd0c_4._state else local_t2p_l154_d6377fcd0c_4.get()
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_247_b3a21e9a02, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_247_b3a21e9a02:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_247_b3a21e9a02 = True
    try:
        value_6 = local_t2p_l150_e87f8ce08f_0
        value_7 = local_t2p_l154_d6377fcd0c_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l151_9fc4f6207a_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l152_3241db987f_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l154_d6377fcd0c_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = fn_vendor_cosmokit_src_misc_ts_t2p_fn_2476__a877e0f3ed(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_ffb76d4c6f(state, local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1, local_t2p_l157_50fb04dc1b_2, local_t2p_l158_d72a5b5a82_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_ffb76d4c6f"
    if not _by_value:
        local_t2p_l155_a896252f35_0 = local_t2p_l155_a896252f35_0._value if not local_t2p_l155_a896252f35_0._state else local_t2p_l155_a896252f35_0.get()
        local_t2p_l156_cfe87aebb9_1 = local_t2p_l156_cfe87aebb9_1._value if not local_t2p_l156_cfe87aebb9_1._state else local_t2p_l156_cfe87aebb9_1.get()
        local_t2p_l158_d72a5b5a82_3 = local_t2p_l158_d72a5b5a82_3._value if not local_t2p_l158_d72a5b5a82_3._state else local_t2p_l158_d72a5b5a82_3.get()
    try:
        value_5 = local_t2p_l156_cfe87aebb9_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l158_d72a5b5a82_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l155_a896252f35_0
        value_10 = _Cell(value_9)
        value_11 = fn_vendor_cosmokit_src_misc_ts_noop_1122____51314d62ae(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cosmokit_src_misc_ts_t2p_module_r_4e2e750d10(state):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_module_r_4e2e750d10"
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3d37ed76f1 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3d37ed76f1(state):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3d37ed76f1"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3d37ed76f1, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3d37ed76f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3d37ed76f1 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_ffb76d4c6f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_ffb76d4c6f, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_ffb76d4c6f), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_misc_ts:1122", "noop", 0.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_8d9a973a6c = False
def fn_vendor_cosmokit_src_misc_ts_t2p_export_v_8d9a973a6c(state):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_export_v_8d9a973a6c"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_8d9a973a6c, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_8d9a973a6c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_8d9a973a6c = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_5e06bdb15b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_5e06bdb15b, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_5e06bdb15b), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_misc_ts:1212", "isNullable", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_74f19cb9f7 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_74f19cb9f7(state, local_t2p_l159_6525af1b89_0, local_t2p_l160_dba3228c45_1, local_t2p_l161_56399994a4_2, local_t2p_l162_8080691cd2_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_74f19cb9f7"
    if not _by_value:
        local_t2p_l159_6525af1b89_0 = local_t2p_l159_6525af1b89_0._value if not local_t2p_l159_6525af1b89_0._state else local_t2p_l159_6525af1b89_0.get()
        local_t2p_l160_dba3228c45_1 = local_t2p_l160_dba3228c45_1._value if not local_t2p_l160_dba3228c45_1._state else local_t2p_l160_dba3228c45_1.get()
        local_t2p_l162_8080691cd2_3 = local_t2p_l162_8080691cd2_3._value if not local_t2p_l162_8080691cd2_3._state else local_t2p_l162_8080691cd2_3.get()
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_74f19cb9f7, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_74f19cb9f7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_74f19cb9f7 = True
    try:
        value_5 = local_t2p_l160_dba3228c45_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l162_8080691cd2_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l159_6525af1b89_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l162_8080691cd2_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_vendor_cosmokit_src_misc_ts_isNonNullabl_6cf5c2ee8b(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_222e714a41 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_export_v_222e714a41(state):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_export_v_222e714a41"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_222e714a41, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_222e714a41:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_222e714a41 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_74f19cb9f7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_74f19cb9f7, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_74f19cb9f7), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_misc_ts:1404", "isNonNullable", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_fb85c877cc = False
def fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_fb85c877cc(state, local_t2p_l163_2b47db7f96_0, local_t2p_l164_eedf7b2887_1, local_t2p_l165_e9f40e69ab_2, local_t2p_l166_17780fbaaa_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_fb85c877cc"
    if not _by_value:
        local_t2p_l163_2b47db7f96_0 = local_t2p_l163_2b47db7f96_0._value if not local_t2p_l163_2b47db7f96_0._state else local_t2p_l163_2b47db7f96_0.get()
        local_t2p_l164_eedf7b2887_1 = local_t2p_l164_eedf7b2887_1._value if not local_t2p_l164_eedf7b2887_1._state else local_t2p_l164_eedf7b2887_1.get()
        local_t2p_l166_17780fbaaa_3 = local_t2p_l166_17780fbaaa_3._value if not local_t2p_l166_17780fbaaa_3._state else local_t2p_l166_17780fbaaa_3.get()
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_fb85c877cc, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_fb85c877cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_fb85c877cc = True
    try:
        value_5 = local_t2p_l164_eedf7b2887_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l166_17780fbaaa_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l163_2b47db7f96_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l166_17780fbaaa_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_vendor_cosmokit_src_misc_ts_isPlainObjec_cb67bcda59(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_bfb0c7db42 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_export_v_bfb0c7db42(state):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_export_v_bfb0c7db42"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_bfb0c7db42, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_bfb0c7db42:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_bfb0c7db42 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_fb85c877cc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_fb85c877cc, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_fb85c877cc), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_misc_ts:1553", "isPlainObject", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_8c122af985 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_8c122af985(state, local_t2p_l167_539316a31d_0, local_t2p_l168_b0cb593167_1, local_t2p_l169_cfb1510321_2, local_t2p_l170_ee05324780_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_8c122af985"
    if not _by_value:
        local_t2p_l167_539316a31d_0 = local_t2p_l167_539316a31d_0._value if not local_t2p_l167_539316a31d_0._state else local_t2p_l167_539316a31d_0.get()
        local_t2p_l168_b0cb593167_1 = local_t2p_l168_b0cb593167_1._value if not local_t2p_l168_b0cb593167_1._state else local_t2p_l168_b0cb593167_1.get()
        local_t2p_l170_ee05324780_3 = local_t2p_l170_ee05324780_3._value if not local_t2p_l170_ee05324780_3._state else local_t2p_l170_ee05324780_3.get()
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_8c122af985, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_8c122af985:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_8c122af985 = True
    try:
        value_5 = local_t2p_l168_b0cb593167_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l170_ee05324780_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l167_539316a31d_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l170_ee05324780_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l170_ee05324780_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn_vendor_cosmokit_src_misc_ts_filterKeys_1_2bb0cc3db1(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_b3aa404ac1 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_export_v_b3aa404ac1(state):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_export_v_b3aa404ac1"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_b3aa404ac1, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_b3aa404ac1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_b3aa404ac1 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_8c122af985(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_8c122af985, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_8c122af985), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_misc_ts:1717", "filterKeys", 2.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_94111ad100 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_94111ad100(state, local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2, local_t2p_l174_40543aba3e_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_94111ad100"
    if not _by_value:
        local_t2p_l171_a234491217_0 = local_t2p_l171_a234491217_0._value if not local_t2p_l171_a234491217_0._state else local_t2p_l171_a234491217_0.get()
        local_t2p_l172_329f1406cf_1 = local_t2p_l172_329f1406cf_1._value if not local_t2p_l172_329f1406cf_1._state else local_t2p_l172_329f1406cf_1.get()
        local_t2p_l174_40543aba3e_3 = local_t2p_l174_40543aba3e_3._value if not local_t2p_l174_40543aba3e_3._state else local_t2p_l174_40543aba3e_3.get()
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_94111ad100, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_94111ad100:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_94111ad100 = True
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
        value_15 = fn_vendor_cosmokit_src_misc_ts_mapValues_23_97f0cd5c91(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_9163b0e46a = False
def fn_vendor_cosmokit_src_misc_ts_t2p_export_v_9163b0e46a(state):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_export_v_9163b0e46a"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_9163b0e46a, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_9163b0e46a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_9163b0e46a = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_94111ad100(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_94111ad100, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_94111ad100), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_misc_ts:2329", "mapValues", 2.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_211e46054e = False
def fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_211e46054e(state, local_t2p_l175_9a4619eb6b_0, local_t2p_l176_e12fe5541c_1, local_t2p_l177_6943ff4e80_2, local_t2p_l178_3fae759af4_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_211e46054e"
    if not _by_value:
        local_t2p_l175_9a4619eb6b_0 = local_t2p_l175_9a4619eb6b_0._value if not local_t2p_l175_9a4619eb6b_0._state else local_t2p_l175_9a4619eb6b_0.get()
        local_t2p_l176_e12fe5541c_1 = local_t2p_l176_e12fe5541c_1._value if not local_t2p_l176_e12fe5541c_1._state else local_t2p_l176_e12fe5541c_1.get()
        local_t2p_l178_3fae759af4_3 = local_t2p_l178_3fae759af4_3._value if not local_t2p_l178_3fae759af4_3._state else local_t2p_l178_3fae759af4_3.get()
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_211e46054e, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_211e46054e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_211e46054e = True
    try:
        value_5 = local_t2p_l176_e12fe5541c_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l178_3fae759af4_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l175_9a4619eb6b_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l178_3fae759af4_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l178_3fae759af4_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l178_3fae759af4_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = fn_vendor_cosmokit_src_misc_ts_pick_2714____5c5fafb080(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_f39a5511b3 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_export_v_f39a5511b3(state):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_export_v_f39a5511b3"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_f39a5511b3, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_f39a5511b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_f39a5511b3 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_211e46054e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_211e46054e, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_211e46054e), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_misc_ts:2714", "pick", 3.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_247f1b5780 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_247f1b5780(state, local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, local_t2p_l181_d33c509333_2, local_t2p_l182_cadb927072_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_247f1b5780"
    if not _by_value:
        local_t2p_l179_3f91bb9e57_0 = local_t2p_l179_3f91bb9e57_0._value if not local_t2p_l179_3f91bb9e57_0._state else local_t2p_l179_3f91bb9e57_0.get()
        local_t2p_l180_1b5db7117d_1 = local_t2p_l180_1b5db7117d_1._value if not local_t2p_l180_1b5db7117d_1._state else local_t2p_l180_1b5db7117d_1.get()
        local_t2p_l182_cadb927072_3 = local_t2p_l182_cadb927072_3._value if not local_t2p_l182_cadb927072_3._state else local_t2p_l182_cadb927072_3.get()
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_247f1b5780, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_247f1b5780:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_247f1b5780 = True
    try:
        value_5 = local_t2p_l180_1b5db7117d_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l182_cadb927072_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l179_3f91bb9e57_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l182_cadb927072_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l182_cadb927072_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn_vendor_cosmokit_src_misc_ts_omit_3067____5cef01d567(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_07b251fecc = False
def fn_vendor_cosmokit_src_misc_ts_t2p_export_v_07b251fecc(state):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_export_v_07b251fecc"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_07b251fecc, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_07b251fecc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_07b251fecc = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_247f1b5780(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_247f1b5780, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_247f1b5780), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_misc_ts:3067", "omit", 2.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_e652310097 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_e652310097(state, local_t2p_l183_c8ce4b4dfb_0, local_t2p_l184_b59a86a168_1, local_t2p_l185_cf50a3ed13_2, local_t2p_l186_9ff616a9ae_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_e652310097"
    if not _by_value:
        local_t2p_l183_c8ce4b4dfb_0 = local_t2p_l183_c8ce4b4dfb_0._value if not local_t2p_l183_c8ce4b4dfb_0._state else local_t2p_l183_c8ce4b4dfb_0.get()
        local_t2p_l184_b59a86a168_1 = local_t2p_l184_b59a86a168_1._value if not local_t2p_l184_b59a86a168_1._state else local_t2p_l184_b59a86a168_1.get()
        local_t2p_l186_9ff616a9ae_3 = local_t2p_l186_9ff616a9ae_3._value if not local_t2p_l186_9ff616a9ae_3._state else local_t2p_l186_9ff616a9ae_3.get()
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_e652310097, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_e652310097:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_e652310097 = True
    try:
        value_5 = local_t2p_l184_b59a86a168_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l186_9ff616a9ae_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l183_c8ce4b4dfb_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l186_9ff616a9ae_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l186_9ff616a9ae_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l186_9ff616a9ae_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = fn_vendor_cosmokit_src_misc_ts_defineProper_831b8747ba(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3540e13cd9 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3540e13cd9(state):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3540e13cd9"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3540e13cd9, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3540e13cd9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3540e13cd9 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_e652310097(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_e652310097, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_e652310097), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_misc_ts:3380", "defineProperty", 3.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts__initializat_38b255d93b = False
def fn_vendor_cosmokit_src_misc_ts__initializat_38b255d93b(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_misc_ts__initializat_38b255d93b"
    global _linked_fn_vendor_cosmokit_src_misc_ts__initializat_38b255d93b, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_misc_ts__initializat_38b255d93b:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_misc_ts__initializat_38b255d93b = True
    try:
        value_1 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_vendor_cosmokit_src_misc_ts_t2p_module_d_151e54df2d(state)
            def clone():
                return value_2()
            return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_module_d_151e54df2d, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_module_d_151e54df2d), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn_vendor_cosmokit_src_misc_ts_t2p_module_b_04e48f2666(state)
            def clone():
                return value_4()
            return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_module_b_04e48f2666, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_module_b_04e48f2666), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn_vendor_cosmokit_src_misc_ts_t2p_module_e_eff9a3f7bc(state)
            def clone():
                return value_8()
            return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_module_e_eff9a3f7bc, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_module_e_eff9a3f7bc), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn_vendor_cosmokit_src_misc_ts_t2p_module_i_73b1fe7773(state)
            def clone():
                return value_10()
            return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_module_i_73b1fe7773, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_module_i_73b1fe7773), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "vendor/cosmokit/src/misc.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_module_r_0c07cd7ae9 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_module_r_0c07cd7ae9(state):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_module_r_0c07cd7ae9"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_module_r_0c07cd7ae9, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_module_r_0c07cd7ae9:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_module_r_0c07cd7ae9 = True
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

def fn_vendor_cosmokit_src_misc_ts__initializat_23298db1fc(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_misc_ts__initializat_23298db1fc"
    try:
        value_1 = fn_vendor_cosmokit_src_misc_ts__initializat_38b255d93b(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
