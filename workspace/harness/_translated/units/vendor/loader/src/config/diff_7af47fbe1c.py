# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_diff_ts_isSchem_92580d09d1 = False
def fn_vendor_loader_src_config_diff_ts_isSchem_92580d09d1(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_diff_ts_isSchem_92580d09d1"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
    global _linked_fn_vendor_loader_src_config_diff_ts_isSchem_92580d09d1, unit_3d0c4d3b503e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_diff_ts_isSchem_92580d09d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_diff_ts_isSchem_92580d09d1 = True
    try:
        value_5 = local_t2p_l4_683efe3e44_3
        local_t2p_l5_b0cb50bf84_5 = value_5
        value_7 = local_t2p_l5_b0cb50bf84_5
        value_8 = value_7.tag
        value_9 = value_8 == 0
        value_10 = value_9
        if not value_9:
            value_11 = local_t2p_l5_b0cb50bf84_5
            value_12 = value_11.tag
            value_13 = value_12 == 1
            value_10 = value_13
        if value_10:
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_14 = value_15
        else:
            value_16 = local_t2p_l5_b0cb50bf84_5
            value_17 = "~standard"
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
            value_19 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_16, value_18, True)
            value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "vendor", True)
            value_14 = value_20
        value_21 = value_14
        value_22 = "schemastery"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_21, value_23, True)
        value_25 = value_24
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
        return value_26
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_diff_ts_isRecor_c6bf24752f = False
def fn_vendor_loader_src_config_diff_ts_isRecor_c6bf24752f(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2, local_t2p_l9_48b1474cb7_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_diff_ts_isRecor_c6bf24752f"
    if not _by_value:
        local_t2p_l9_48b1474cb7_3 = local_t2p_l9_48b1474cb7_3._value if not local_t2p_l9_48b1474cb7_3._state else local_t2p_l9_48b1474cb7_3.get()
    global _linked_fn_vendor_loader_src_config_diff_ts_isRecor_c6bf24752f, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f0ba9b9a908a, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_diff_ts_isRecor_c6bf24752f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_diff_ts_isRecor_c6bf24752f = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "prototype", False, True)
        local_t2p_l10_bfb1783f2d_5 = value_5
        value_7 = local_t2p_l9_48b1474cb7_3
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_7, True)
        value_9 = not (value_8)
        value_10 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
        local_t2p_l11_3de17e38ad_11 = _Cell(value_11)
        while True:
            value_13 = True
            if not value_13:
                break
            try:
                value_14 = local_t2p_l11_3de17e38ad_11._value if not local_t2p_l11_3de17e38ad_11._state else local_t2p_l11_3de17e38ad_11.get()
                value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
                value_16 = not (value_15)
                if value_16:
                    value_17 = local_t2p_l9_48b1474cb7_3
                    value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_17, True)
                    value_19 = value_18
                    value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                    value_21 = "object"
                    value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                    value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_20, value_22, True)
                    value_24 = not (value_23)
                    value_25 = value_24
                    value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
                    local_t2p_l11_3de17e38ad_11._value = value_26
                    local_t2p_l11_3de17e38ad_11._state = 0
                else:
                    raise _Break()
                value_27 = local_t2p_l11_3de17e38ad_11._value if not local_t2p_l11_3de17e38ad_11._state else local_t2p_l11_3de17e38ad_11.get()
                value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_27, True)
                value_29 = not (value_28)
                if value_29:
                    value_30 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7
                    value_30 = value_30._value if not value_30._state else value_30.get()
                    value_31 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_30, "isJsExpr", "isJsExpr", True)
                    value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_33 = local_t2p_l9_48b1474cb7_3
                    value_34 = _Cell(value_33)
                    value_35 = _Vector([value_34], 1)
                    local_t2p_l12_ce5cecb714_35 = _Cell(value_35)
                    value_37 = local_t2p_l12_ce5cecb714_35
                    value_38 = value_37
                    value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_31, value_32, value_38, "isJsExpr", True, True)
                    local_t2p_l11_3de17e38ad_11._value = value_39
                    local_t2p_l11_3de17e38ad_11._state = 0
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
        value_40 = local_t2p_l11_3de17e38ad_11._value if not local_t2p_l11_3de17e38ad_11._state else local_t2p_l11_3de17e38ad_11.get()
        value_41 = value_40
        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_41, True)
        if value_42:
            value_43 = False
            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
            return value_44
        else:
            pass
        value_45 = local_t2p_l10_bfb1783f2d_5
        value_46 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l13_7c5e0b83ce_46 = value_46
        value_48 = local_t2p_l13_7c5e0b83ce_46
        value_49 = "getPrototypeOf"
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
        value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_48, value_50, True)
        local_t2p_l14_1e0578a88a_51 = value_51
        value_53 = local_t2p_l13_7c5e0b83ce_46
        value_54 = local_t2p_l14_1e0578a88a_51
        value_55 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_53, value_54, True)
        local_t2p_l15_c11a0aeb31_55 = value_55
        value_57 = local_t2p_l15_c11a0aeb31_55
        value_58 = local_t2p_l13_7c5e0b83ce_46
        value_59 = local_t2p_l14_1e0578a88a_51
        value_60 = local_t2p_l9_48b1474cb7_3
        value_61 = _Cell(value_60)
        value_62 = _Vector([value_61], 1)
        local_t2p_l16_0ee134e0ea_62 = _Cell(value_62)
        value_64 = local_t2p_l16_0ee134e0ea_62
        value_65 = value_64
        value_66 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_57, value_58, value_59, value_65, True)
        value_67 = value_66
        value_68 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_45, value_67, True)
        value_69 = local_t2p_l10_bfb1783f2d_5
        value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69, True)
        value_71 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_71, "prototype", True)
        value_73 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_70, value_72, True)
        value_74 = value_73
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_74,))
        local_t2p_l17_abcbcd630c_75 = value_75
        value_77 = local_t2p_l17_abcbcd630c_75
        value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_77, True)
        if value_78:
            value_80 = local_t2p_l17_abcbcd630c_75
            value_79 = value_80
        else:
            value_81 = local_t2p_l10_bfb1783f2d_5
            value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_81, True)
            value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_84 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_82, value_83, True)
            value_85 = value_84
            value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_85,))
            value_79 = value_86
        value_87 = value_79
        return value_87
        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_88
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_diff_ts_equal_6_1d1ca294dc = False
def fn_vendor_loader_src_config_diff_ts_equal_6_1d1ca294dc(state, local_t2p_l18_8601e4b9fd_0, local_t2p_l19_4c1a73dcb3_1, local_t2p_l20_414de710bd_2, local_t2p_l21_5df930dc86_3, local_t2p_l22_ac72df1520_4, local_t2p_l23_70c7383ef8_5, local_t2p_l24_80c640f929_6, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_diff_ts_equal_6_1d1ca294dc"
    if not _by_value:
        local_t2p_l21_5df930dc86_3 = local_t2p_l21_5df930dc86_3._value if not local_t2p_l21_5df930dc86_3._state else local_t2p_l21_5df930dc86_3.get()
        local_t2p_l22_ac72df1520_4 = local_t2p_l22_ac72df1520_4._value if not local_t2p_l22_ac72df1520_4._state else local_t2p_l22_ac72df1520_4.get()
        local_t2p_l23_70c7383ef8_5 = local_t2p_l23_70c7383ef8_5._value if not local_t2p_l23_70c7383ef8_5._state else local_t2p_l23_70c7383ef8_5.get()
        local_t2p_l24_80c640f929_6 = local_t2p_l24_80c640f929_6._value if not local_t2p_l24_80c640f929_6._state else local_t2p_l24_80c640f929_6.get()
    global _linked_fn_vendor_loader_src_config_diff_ts_equal_6_1d1ca294dc, unit_232313f05355, unit_51fda80c043a, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_diff_ts_equal_6_1d1ca294dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_diff_ts_equal_6_1d1ca294dc = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "left", False, True)
        local_t2p_l25_e68f9c066f_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "right", False, True)
        local_t2p_l26_3953cfda15_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "dict", False, True)
        local_t2p_l27_bbe1d21ecf_12 = value_12
        value_14 = local_t2p_l23_70c7383ef8_5
        local_t2p_l28_fa5f01525c_14 = value_14
        value_16 = local_t2p_l28_fa5f01525c_14
        value_17 = value_16.tag
        value_18 = value_17 == 0
        value_19 = value_18
        if not value_18:
            value_20 = local_t2p_l28_fa5f01525c_14
            value_21 = value_20.tag
            value_22 = value_21 == 1
            value_19 = value_22
        if value_19:
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_23 = value_24
        else:
            value_25 = local_t2p_l28_fa5f01525c_14
            value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "meta", True)
            local_t2p_l29_4c5d1997b2_26 = value_26
            value_28 = local_t2p_l29_4c5d1997b2_26
            value_29 = value_28.tag
            value_30 = value_29 == 0
            value_31 = value_30
            if not value_30:
                value_32 = local_t2p_l29_4c5d1997b2_26
                value_33 = value_32.tag
                value_34 = value_33 == 1
                value_31 = value_34
            if value_31:
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_35 = value_36
            else:
                value_37 = local_t2p_l29_4c5d1997b2_26
                value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "volatile", True)
                value_35 = value_38
            value_39 = value_35
            value_23 = value_39
        value_40 = value_23
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_40, True)
        if value_41:
            value_42 = True
            value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_42,))
            raise _Return(value_43)
        else:
            pass
        value_44 = local_t2p_l23_70c7383ef8_5
        local_t2p_l30_f4b3324412_44 = value_44
        value_46 = local_t2p_l30_f4b3324412_44
        value_47 = value_46.tag
        value_48 = value_47 == 0
        value_49 = value_48
        if not value_48:
            value_50 = local_t2p_l30_f4b3324412_44
            value_51 = value_50.tag
            value_52 = value_51 == 1
            value_49 = value_52
        if value_49:
            value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_53 = value_54
        else:
            value_55 = local_t2p_l30_f4b3324412_44
            value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_55, "type", True)
            value_53 = value_56
        value_57 = value_53
        value_58 = "object"
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
        value_60 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_57, value_59, True)
        value_61 = not (value_60)
        value_62 = value_61
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_62,))
        local_t2p_l31_c45a39a612_63 = _Cell(value_63)
        while True:
            value_65 = True
            if not value_65:
                break
            try:
                value_66 = local_t2p_l31_c45a39a612_63._value if not local_t2p_l31_c45a39a612_63._state else local_t2p_l31_c45a39a612_63.get()
                value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_66, True)
                value_68 = not (value_67)
                if value_68:
                    def value_69():
                        nonlocal local_t2p_l21_5df930dc86_3, local_t2p_l22_ac72df1520_4, local_t2p_l23_70c7383ef8_5, local_t2p_l24_80c640f929_6
                        value_70 = local_t2p_l23_70c7383ef8_5
                        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_70, "dict", True)
                        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_71, True)
                        value_73 = not (value_72)
                        value_74 = value_73
                        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_74,))
                        local_t2p_l31_c45a39a612_63._value = value_75
                        local_t2p_l31_c45a39a612_63._state = 0
                    value_69()
                else:
                    def value_76():
                        nonlocal local_t2p_l21_5df930dc86_3, local_t2p_l22_ac72df1520_4, local_t2p_l23_70c7383ef8_5, local_t2p_l24_80c640f929_6
                        raise _Break()
                    value_76()
                value_77 = local_t2p_l31_c45a39a612_63._value if not local_t2p_l31_c45a39a612_63._state else local_t2p_l31_c45a39a612_63.get()
                value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_77, True)
                value_79 = not (value_78)
                if value_79:
                    def value_80():
                        nonlocal local_t2p_l21_5df930dc86_3, local_t2p_l22_ac72df1520_4, local_t2p_l23_70c7383ef8_5, local_t2p_l24_80c640f929_6
                        value_81 = local_t2p_l24_80c640f929_6
                        local_t2p_l32_adacdc6612_81 = value_81
                        value_83 = local_t2p_l32_adacdc6612_81
                        value_84 = "has"
                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                        value_86 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_83, value_85, True)
                        local_t2p_l33_2273933e52_86 = value_86
                        value_88 = local_t2p_l32_adacdc6612_81
                        value_89 = local_t2p_l33_2273933e52_86
                        value_90 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_88, value_89, True)
                        local_t2p_l34_ff37ecc8ca_90 = value_90
                        value_92 = local_t2p_l34_ff37ecc8ca_90
                        value_93 = local_t2p_l32_adacdc6612_81
                        value_94 = local_t2p_l33_2273933e52_86
                        value_95 = local_t2p_l23_70c7383ef8_5
                        value_96 = _Cell(value_95)
                        value_97 = _Vector([value_96], 1)
                        local_t2p_l35_b2aa569bbd_97 = _Cell(value_97)
                        value_99 = local_t2p_l35_b2aa569bbd_97
                        value_100 = value_99
                        value_101 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_92, value_93, value_94, value_100, True)
                        value_102 = value_101
                        local_t2p_l31_c45a39a612_63._value = value_102
                        local_t2p_l31_c45a39a612_63._state = 0
                    value_80()
                else:
                    def value_103():
                        nonlocal local_t2p_l21_5df930dc86_3, local_t2p_l22_ac72df1520_4, local_t2p_l23_70c7383ef8_5, local_t2p_l24_80c640f929_6
                        raise _Break()
                    value_103()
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
        value_104 = local_t2p_l31_c45a39a612_63._value if not local_t2p_l31_c45a39a612_63._state else local_t2p_l31_c45a39a612_63.get()
        value_105 = value_104
        value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_105, True)
        if value_106:
            value_107 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
            value_107 = value_107._value if not value_107._state else value_107.get()
            value_108 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_107, "deepEqual", "deepEqual", True)
            value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_110 = local_t2p_l21_5df930dc86_3
            value_111 = _Cell(value_110)
            value_112 = local_t2p_l22_ac72df1520_4
            value_113 = _Cell(value_112)
            value_114 = True
            value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_114,))
            value_116 = _Cell(value_115)
            value_117 = _Vector([value_111, value_113, value_116], 3)
            local_t2p_l36_817f2a98e4_117 = _Cell(value_117)
            value_119 = local_t2p_l36_817f2a98e4_117
            value_120 = value_119
            value_121 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_108, value_109, value_120, "deepEqual", True, True)
            raise _Return(value_121)
        else:
            pass
        value_122 = local_t2p_l25_e68f9c066f_8
        value_123 = local_t2p_l21_5df930dc86_3
        local_t2p_l37_91a9f6584d_123 = value_123
        value_125 = local_t2p_l37_91a9f6584d_123
        value_126 = value_125.tag
        value_127 = value_126 == 0
        value_128 = value_127
        if not value_127:
            value_129 = local_t2p_l37_91a9f6584d_123
            value_130 = value_129.tag
            value_131 = value_130 == 1
            value_128 = value_131
        if value_128:
            value_133 = local_t2p_l23_70c7383ef8_5
            value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_133, "meta", True)
            local_t2p_l38_1ba6fabe56_134 = value_134
            value_136 = local_t2p_l38_1ba6fabe56_134
            value_137 = value_136.tag
            value_138 = value_137 == 0
            value_139 = value_138
            if not value_138:
                value_140 = local_t2p_l38_1ba6fabe56_134
                value_141 = value_140.tag
                value_142 = value_141 == 1
                value_139 = value_142
            if value_139:
                value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_143 = value_144
            else:
                value_145 = local_t2p_l38_1ba6fabe56_134
                value_146 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_145, "default", True)
                value_143 = value_146
            value_147 = value_143
            value_132 = value_147
        else:
            value_148 = local_t2p_l37_91a9f6584d_123
            value_132 = value_148
        value_149 = value_132
        value_150 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_122, value_149, True)
        value_151 = local_t2p_l26_3953cfda15_10
        value_152 = local_t2p_l22_ac72df1520_4
        local_t2p_l39_f5e4bdac94_152 = value_152
        value_154 = local_t2p_l39_f5e4bdac94_152
        value_155 = value_154.tag
        value_156 = value_155 == 0
        value_157 = value_156
        if not value_156:
            value_158 = local_t2p_l39_f5e4bdac94_152
            value_159 = value_158.tag
            value_160 = value_159 == 1
            value_157 = value_160
        if value_157:
            value_162 = local_t2p_l23_70c7383ef8_5
            value_163 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_162, "meta", True)
            local_t2p_l40_8779ef86a9_163 = value_163
            value_165 = local_t2p_l40_8779ef86a9_163
            value_166 = value_165.tag
            value_167 = value_166 == 0
            value_168 = value_167
            if not value_167:
                value_169 = local_t2p_l40_8779ef86a9_163
                value_170 = value_169.tag
                value_171 = value_170 == 1
                value_168 = value_171
            if value_168:
                value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_172 = value_173
            else:
                value_174 = local_t2p_l40_8779ef86a9_163
                value_175 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_174, "default", True)
                value_172 = value_175
            value_176 = value_172
            value_161 = value_176
        else:
            value_177 = local_t2p_l39_f5e4bdac94_152
            value_161 = value_177
        value_178 = value_161
        value_179 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_151, value_178, True)
        def value_180():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_loader_src_config_diff_ts_t2p_cal_fdee8fda0b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_180()
            return _Function(fn_vendor_loader_src_config_diff_ts_t2p_cal_fdee8fda0b, invoke, clone, state._function_code(fn_vendor_loader_src_config_diff_ts_t2p_cal_fdee8fda0b), (state, ))
        value_181 = value_180()
        value_182 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_loader_src_config_diff_ts:437", "isRecord", 1.0, "", True, True, value_181, True)
        value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_184 = local_t2p_l25_e68f9c066f_8
        value_185 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_184, True)
        value_186 = _Cell(value_185)
        value_187 = _Vector([value_186], 1)
        local_t2p_l41_2e65edf862_187 = _Cell(value_187)
        value_189 = local_t2p_l41_2e65edf862_187
        value_190 = value_189
        value_191 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_182, value_183, value_190, "isRecord", True, True)
        value_192 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_191, True)
        value_193 = not (value_192)
        value_194 = value_193
        value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_194,))
        local_t2p_l42_cf6373f4d7_195 = value_195
        value_197 = local_t2p_l42_cf6373f4d7_195
        value_198 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_197, True)
        if value_198:
            value_200 = local_t2p_l42_cf6373f4d7_195
            value_199 = value_200
        else:
            def value_201():
                def invoke(argument0, argument1, argument2, argument3):
                    return fn_vendor_loader_src_config_diff_ts_t2p_cal_fdee8fda0b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_201()
                return _Function(fn_vendor_loader_src_config_diff_ts_t2p_cal_fdee8fda0b, invoke, clone, state._function_code(fn_vendor_loader_src_config_diff_ts_t2p_cal_fdee8fda0b), (state, ))
            value_202 = value_201()
            value_203 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_loader_src_config_diff_ts:437", "isRecord", 1.0, "", True, True, value_202, True)
            value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_205 = local_t2p_l26_3953cfda15_10
            value_206 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_205, True)
            value_207 = _Cell(value_206)
            value_208 = _Vector([value_207], 1)
            local_t2p_l43_afdf41e8b9_208 = _Cell(value_208)
            value_210 = local_t2p_l43_afdf41e8b9_208
            value_211 = value_210
            value_212 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_203, value_204, value_211, "isRecord", True, True)
            value_213 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_212, True)
            value_214 = not (value_213)
            value_215 = value_214
            value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_215,))
            value_199 = value_216
        value_217 = value_199
        value_218 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_217, True)
        if value_218:
            value_219 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
            value_219 = value_219._value if not value_219._state else value_219.get()
            value_220 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_219, "deepEqual", "deepEqual", True)
            value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_222 = local_t2p_l25_e68f9c066f_8
            value_223 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_222, True)
            value_224 = _Cell(value_223)
            value_225 = local_t2p_l26_3953cfda15_10
            value_226 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_225, True)
            value_227 = _Cell(value_226)
            value_228 = True
            value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_228,))
            value_230 = _Cell(value_229)
            value_231 = _Vector([value_224, value_227, value_230], 3)
            local_t2p_l44_98e87f3811_231 = _Cell(value_231)
            value_233 = local_t2p_l44_98e87f3811_231
            value_234 = value_233
            value_235 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_220, value_221, value_234, "deepEqual", True, True)
            raise _Return(value_235)
        else:
            pass
        value_236 = local_t2p_l23_70c7383ef8_5
        value_237 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_236, True)
        local_t2p_l45_43479e4ff3_237 = value_237
        value_239 = local_t2p_l27_bbe1d21ecf_12
        value_240 = local_t2p_l45_43479e4ff3_237
        value_241 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_240, "dict", True)
        value_242 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_239, value_241, True)
        value_243 = local_t2p_l24_80c640f929_6
        local_t2p_l46_1d7e83e9bb_243 = value_243
        value_245 = local_t2p_l46_1d7e83e9bb_243
        value_246 = "add"
        value_247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_246,))
        value_248 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_245, value_247, True)
        local_t2p_l47_e24738c294_248 = value_248
        value_250 = local_t2p_l46_1d7e83e9bb_243
        value_251 = local_t2p_l47_e24738c294_248
        value_252 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_250, value_251, True)
        local_t2p_l48_6e13c3f6c3_252 = value_252
        value_254 = local_t2p_l48_6e13c3f6c3_252
        value_255 = local_t2p_l46_1d7e83e9bb_243
        value_256 = local_t2p_l47_e24738c294_248
        value_257 = local_t2p_l23_70c7383ef8_5
        value_258 = _Cell(value_257)
        value_259 = _Vector([value_258], 1)
        local_t2p_l49_dfa465f779_259 = _Cell(value_259)
        value_261 = local_t2p_l49_dfa465f779_259
        value_262 = value_261
        value_263 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_254, value_255, value_256, value_262, True)
        value_264 = value_263
        value_265 = None
        try:
            try:
                value_267 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                local_t2p_l50_a93244f920_267 = value_267
                value_269 = local_t2p_l50_a93244f920_267
                value_270 = "keys"
                value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_270,))
                value_272 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_269, value_271, True)
                local_t2p_l51_495981ac44_272 = value_272
                value_274 = local_t2p_l50_a93244f920_267
                value_275 = local_t2p_l51_495981ac44_272
                value_276 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_274, value_275, True)
                local_t2p_l52_4223434bf1_276 = value_276
                value_278 = local_t2p_l52_4223434bf1_276
                value_279 = local_t2p_l50_a93244f920_267
                value_280 = local_t2p_l51_495981ac44_272
                def value_281():
                    nonlocal local_t2p_l21_5df930dc86_3, local_t2p_l22_ac72df1520_4, local_t2p_l23_70c7383ef8_5, local_t2p_l24_80c640f929_6
                    value_282 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                    local_t2p_l53_5fc9cb59f5_282 = value_282
                    value_284 = local_t2p_l53_5fc9cb59f5_282
                    value_285 = local_t2p_l25_e68f9c066f_8
                    value_286 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_285, True)
                    value_287 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_284, value_286, True)
                    value_288 = local_t2p_l53_5fc9cb59f5_282
                    value_289 = local_t2p_l26_3953cfda15_10
                    value_290 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_289, True)
                    value_291 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_288, value_290, True)
                    value_292 = local_t2p_l53_5fc9cb59f5_282
                    value_293 = value_292
                    value_294 = _Cell(value_293)
                    value_295 = _Vector([value_294], 1)
                    local_t2p_l54_0591951947_295 = _Cell(value_295)
                    value_297 = local_t2p_l54_0591951947_295
                    value_298 = value_297
                    return value_298
                value_299 = value_281()
                value_300 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_278, value_279, value_280, value_299, True)
                value_301 = value_300
                local_t2p_l55_88de113ff7_301 = value_301
                value_303 = local_t2p_l55_88de113ff7_301
                value_304 = "every"
                value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_304,))
                value_306 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_303, value_305, True)
                local_t2p_l56_3eec12e389_306 = value_306
                value_308 = local_t2p_l55_88de113ff7_301
                value_309 = local_t2p_l56_3eec12e389_306
                value_310 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_308, value_309, True)
                local_t2p_l57_b6d032597d_310 = value_310
                value_312 = local_t2p_l57_b6d032597d_310
                value_313 = local_t2p_l55_88de113ff7_301
                value_314 = local_t2p_l56_3eec12e389_306
                value_315 = local_t2p_l24_80c640f929_6
                value_316 = _Cell(value_315)
                value_317 = local_t2p_l25_e68f9c066f_8
                value_318 = _Cell(value_317)
                value_319 = local_t2p_l26_3953cfda15_10
                value_320 = _Cell(value_319)
                value_321 = local_t2p_l27_bbe1d21ecf_12
                value_322 = _Cell(value_321)
                def value_323(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return fn_vendor_loader_src_config_diff_ts_t2p_cal_7aef18d70d(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_324 = capture0._value if not capture0._state else capture0.get()
                        value_325 = _storage._copy_e18b50ad06c684(value_324, True)
                        value_326 = _Cell(value_325)
                        value_327 = capture1._value if not capture1._state else capture1.get()
                        value_328 = _Cell(value_327)
                        value_329 = capture2._value if not capture2._state else capture2.get()
                        value_330 = _Cell(value_329)
                        value_331 = capture3._value if not capture3._state else capture3.get()
                        value_332 = _Cell(value_331)
                        return value_323(value_326, value_328, value_330, value_332)
                    return _Function(fn_vendor_loader_src_config_diff_ts_t2p_cal_7aef18d70d, invoke, clone, state._function_code(fn_vendor_loader_src_config_diff_ts_t2p_cal_7aef18d70d), (state, capture0, capture1, capture2, capture3,))
                value_333 = value_323(value_316, value_318, value_320, value_322)
                value_334 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_333, True)
                value_335 = _Cell(value_334)
                value_336 = _Vector([value_335], 1)
                local_t2p_l58_6c79e4146d_336 = _Cell(value_336)
                value_338 = local_t2p_l58_6c79e4146d_336
                value_339 = value_338
                value_340 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_312, value_313, value_314, value_339, True)
                value_341 = value_340
                raise _Return(value_341)
            except _Thrown as value_266:
                raise
        except BaseException as value_266:
            value_265 = value_266
        if not isinstance(value_265, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_265):
                    value_342 = local_t2p_l24_80c640f929_6
                    local_t2p_l59_1390630493_342 = value_342
                    value_344 = local_t2p_l59_1390630493_342
                    value_345 = "delete"
                    value_346 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_345,))
                    value_347 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_344, value_346, True)
                    local_t2p_l60_9f8a8b22eb_347 = value_347
                    value_349 = local_t2p_l59_1390630493_342
                    value_350 = local_t2p_l60_9f8a8b22eb_347
                    value_351 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_349, value_350, True)
                    local_t2p_l61_2f58a2b6a6_351 = value_351
                    value_353 = local_t2p_l61_2f58a2b6a6_351
                    value_354 = local_t2p_l59_1390630493_342
                    value_355 = local_t2p_l60_9f8a8b22eb_347
                    value_356 = local_t2p_l23_70c7383ef8_5
                    value_357 = _Cell(value_356)
                    value_358 = _Vector([value_357], 1)
                    local_t2p_l62_b3013a9588_358 = _Cell(value_358)
                    value_360 = local_t2p_l62_b3013a9588_358
                    value_361 = value_360
                    value_362 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_353, value_354, value_355, value_361, True)
                    value_363 = value_362
            except BaseException as value_266:
                value_265 = value_266
        if value_265 is not None:
            raise value_265
        value_364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_364)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_diff_ts_equalEx_83d8595990 = False
def fn_vendor_loader_src_config_diff_ts_equalEx_83d8595990(state, local_t2p_l63_db453540ac_0, local_t2p_l64_adcd6ff785_1, local_t2p_l65_f9c133897b_2, local_t2p_l66_5e235f308e_3, local_t2p_l67_c324e1f797_4, local_t2p_l68_7c1e8a52bd_5, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_diff_ts_equalEx_83d8595990"
    if not _by_value:
        local_t2p_l66_5e235f308e_3 = local_t2p_l66_5e235f308e_3._value if not local_t2p_l66_5e235f308e_3._state else local_t2p_l66_5e235f308e_3.get()
        local_t2p_l67_c324e1f797_4 = local_t2p_l67_c324e1f797_4._value if not local_t2p_l67_c324e1f797_4._state else local_t2p_l67_c324e1f797_4.get()
        local_t2p_l68_7c1e8a52bd_5 = local_t2p_l68_7c1e8a52bd_5._value if not local_t2p_l68_7c1e8a52bd_5._state else local_t2p_l68_7c1e8a52bd_5.get()
    global _linked_fn_vendor_loader_src_config_diff_ts_equalEx_83d8595990, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_diff_ts_equalEx_83d8595990:
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_diff_ts_equalEx_83d8595990 = True
    try:
        def value_7():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_loader_src_config_diff_ts_t2p_cal_2218bdd618(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_7()
            return _Function(fn_vendor_loader_src_config_diff_ts_t2p_cal_2218bdd618, invoke, clone, state._function_code(fn_vendor_loader_src_config_diff_ts_t2p_cal_2218bdd618), (state, ))
        value_8 = value_7()
        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_loader_src_config_diff_ts:301", "isSchemastery", 1.0, "", True, True, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l68_7c1e8a52bd_5
        value_12 = _Cell(value_11)
        value_13 = _Vector([value_12], 1)
        local_t2p_l69_b7c6e616fa_13 = _Cell(value_13)
        value_15 = local_t2p_l69_b7c6e616fa_13
        value_16 = value_15
        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_16, "isSchemastery", True, True)
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17, True)
        if value_18:
            def value_20():
                def invoke(argument0, argument1, argument2, argument3):
                    return fn_vendor_loader_src_config_diff_ts_t2p_cal_1a4a351ee0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_20()
                return _Function(fn_vendor_loader_src_config_diff_ts_t2p_cal_1a4a351ee0, invoke, clone, state._function_code(fn_vendor_loader_src_config_diff_ts_t2p_cal_1a4a351ee0), (state, ))
            value_21 = value_20()
            value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_loader_src_config_diff_ts:696", "equal", 4.0, "", True, True, value_21, True)
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_24 = local_t2p_l66_5e235f308e_3
            value_25 = _Cell(value_24)
            value_26 = local_t2p_l67_c324e1f797_4
            value_27 = _Cell(value_26)
            value_28 = local_t2p_l68_7c1e8a52bd_5
            value_29 = _Cell(value_28)
            value_30 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
            value_31 = _Vector([], 0)
            local_t2p_l70_df915044d4_31 = _Cell(value_31)
            value_33 = local_t2p_l70_df915044d4_31
            value_34 = value_33
            value_35 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_30, value_34, True)
            value_36 = _Cell(value_35)
            value_37 = _Vector([value_25, value_27, value_29, value_36], 4)
            local_t2p_l71_410ee583b3_37 = _Cell(value_37)
            value_39 = local_t2p_l71_410ee583b3_37
            value_40 = value_39
            value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_22, value_23, value_40, "equal", True, True)
            value_19 = value_41
        else:
            value_42 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
            value_42 = value_42._value if not value_42._state else value_42.get()
            value_43 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_42, "deepEqual", "deepEqual", True)
            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_45 = local_t2p_l66_5e235f308e_3
            value_46 = _Cell(value_45)
            value_47 = local_t2p_l67_c324e1f797_4
            value_48 = _Cell(value_47)
            value_49 = True
            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_49,))
            value_51 = _Cell(value_50)
            value_52 = _Vector([value_46, value_48, value_51], 3)
            local_t2p_l72_8a8b358134_52 = _Cell(value_52)
            value_54 = local_t2p_l72_8a8b358134_52
            value_55 = value_54
            value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_43, value_44, value_55, "deepEqual", True, True)
            value_19 = value_56
        return value_19
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_57
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_loader_src_config_diff_ts_t2p_mod_75c1d40d14(state) -> None:
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_mod_75c1d40d14"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_2b6e64658f = False
def fn_vendor_loader_src_config_diff_ts_t2p_mod_2b6e64658f(state):
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_mod_2b6e64658f"
    global _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_2b6e64658f, unit_5eff9a3dc39c, unit_f0ba9b9a908a
    if not _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_2b6e64658f:
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_2b6e64658f = True
    try:
        value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_2, value_4], 2)
        local_t2p_l73_0c46b7f83c_5 = _Cell(value_5)
        value_7 = local_t2p_l73_0c46b7f83c_5
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_a1018917fb = False
def fn_vendor_loader_src_config_diff_ts_t2p_mod_a1018917fb(state) -> None:
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_mod_a1018917fb"
    global _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_a1018917fb, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_a1018917fb:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_a1018917fb = True
    try:
        value_1 = state.global_vendor_loader_src_config_diff_ts_t2p_mod_9a546c0f71
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_vendor_loader_src_config_diff_ts_t2p_mod_9a546c0f71
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_vendor_loader_src_config_diff_ts_t2p_mod_9a546c0f71
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_7042250315 = False
def fn_vendor_loader_src_config_diff_ts_t2p_mod_7042250315(state):
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_mod_7042250315"
    global _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_7042250315, unit_5f1acd6a945c
    if not _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_7042250315:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_7042250315 = True
    try:
        value_1 = state.global_vendor_loader_src_config_diff_ts_t2p_mod_9a546c0f71
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_vendor_loader_src_config_diff_ts_t2p_exp_41d0130264(state)
            def clone():
                return value_2()
            return _Function(fn_vendor_loader_src_config_diff_ts_t2p_exp_41d0130264, invoke, clone, state._function_code(fn_vendor_loader_src_config_diff_ts_t2p_exp_41d0130264), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "equalExceptVolatile", value_1, "equalExceptVolatile_1962", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = _Vector([value_5], 1)
        local_t2p_l74_dfd2936577_6 = _Cell(value_6)
        value_8 = local_t2p_l74_dfd2936577_6
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_055d6fd6d3 = False
def fn_vendor_loader_src_config_diff_ts_t2p_mod_055d6fd6d3(state):
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_mod_055d6fd6d3"
    global _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_055d6fd6d3, unit_5f1acd6a945c
    if not _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_055d6fd6d3:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_055d6fd6d3 = True
    try:
        def value_1():
            def invoke():
                return fn_vendor_loader_src_config_diff_ts_t2p_mod_c7765a4db3(state)
            def clone():
                return value_1()
            return _Function(fn_vendor_loader_src_config_diff_ts_t2p_mod_c7765a4db3, invoke, clone, state._function_code(fn_vendor_loader_src_config_diff_ts_t2p_mod_c7765a4db3), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "deepEqual", "@deepseek-ai/cosmokit", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return fn_vendor_loader_src_config_diff_ts_t2p_mod_e40944d74b(state)
            def clone():
                return value_5()
            return _Function(fn_vendor_loader_src_config_diff_ts_t2p_mod_e40944d74b, invoke, clone, state._function_code(fn_vendor_loader_src_config_diff_ts_t2p_mod_e40944d74b), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "isJsExpr", "./utils.ts", value_6, True)
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_4, value_8], 2)
        local_t2p_l75_8904cfc5f1_9 = _Cell(value_9)
        value_11 = local_t2p_l75_8904cfc5f1_9
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_c7765a4db3 = False
def fn_vendor_loader_src_config_diff_ts_t2p_mod_c7765a4db3(state):
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_mod_c7765a4db3"
    global _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_c7765a4db3, unit_5eff9a3dc39c
    if not _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_c7765a4db3:
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_c7765a4db3 = True
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_e40944d74b = False
def fn_vendor_loader_src_config_diff_ts_t2p_mod_e40944d74b(state):
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_mod_e40944d74b"
    global _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_e40944d74b, unit_f0ba9b9a908a
    if not _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_e40944d74b:
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_e40944d74b = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_fdee8fda0b = False
def fn_vendor_loader_src_config_diff_ts_t2p_cal_fdee8fda0b(state, local_t2p_l76_7abea40ec6_0, local_t2p_l77_93acd82ba8_1, local_t2p_l78_74f2c69a00_2, local_t2p_l79_e582939d8a_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_cal_fdee8fda0b"
    if not _by_value:
        local_t2p_l76_7abea40ec6_0 = local_t2p_l76_7abea40ec6_0._value if not local_t2p_l76_7abea40ec6_0._state else local_t2p_l76_7abea40ec6_0.get()
        local_t2p_l77_93acd82ba8_1 = local_t2p_l77_93acd82ba8_1._value if not local_t2p_l77_93acd82ba8_1._state else local_t2p_l77_93acd82ba8_1.get()
        local_t2p_l79_e582939d8a_3 = local_t2p_l79_e582939d8a_3._value if not local_t2p_l79_e582939d8a_3._state else local_t2p_l79_e582939d8a_3.get()
    global _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_fdee8fda0b, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_fdee8fda0b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_fdee8fda0b = True
    try:
        value_5 = local_t2p_l77_93acd82ba8_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l79_e582939d8a_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l76_7abea40ec6_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l79_e582939d8a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_vendor_loader_src_config_diff_ts_isRecor_c6bf24752f(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_1a4a351ee0 = False
def fn_vendor_loader_src_config_diff_ts_t2p_cal_1a4a351ee0(state, local_t2p_l80_57d75c6e32_0, local_t2p_l81_ac80d6242e_1, local_t2p_l82_620cd159b2_2, local_t2p_l83_8862fa430a_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_cal_1a4a351ee0"
    if not _by_value:
        local_t2p_l80_57d75c6e32_0 = local_t2p_l80_57d75c6e32_0._value if not local_t2p_l80_57d75c6e32_0._state else local_t2p_l80_57d75c6e32_0.get()
        local_t2p_l81_ac80d6242e_1 = local_t2p_l81_ac80d6242e_1._value if not local_t2p_l81_ac80d6242e_1._state else local_t2p_l81_ac80d6242e_1.get()
        local_t2p_l83_8862fa430a_3 = local_t2p_l83_8862fa430a_3._value if not local_t2p_l83_8862fa430a_3._state else local_t2p_l83_8862fa430a_3.get()
    global _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_1a4a351ee0, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_1a4a351ee0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_1a4a351ee0 = True
    try:
        value_5 = local_t2p_l81_ac80d6242e_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l83_8862fa430a_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l80_57d75c6e32_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l83_8862fa430a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l83_8862fa430a_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l83_8862fa430a_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l83_8862fa430a_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = fn_vendor_loader_src_config_diff_ts_equal_6_1d1ca294dc(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_diff_ts_t2p_fn__586df20ce7 = False
def fn_vendor_loader_src_config_diff_ts_t2p_fn__586df20ce7(state, local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l86_e42fdd540d_2, local_t2p_l87_b8501ed3b0_3, local_t2p_l88_53a4f681e3_4, local_t2p_l89_8ab40717a2_5, local_t2p_l90_7eadb0def4_6, local_t2p_l91_73f9084c56_7, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_fn__586df20ce7"
    if not _by_value:
        local_t2p_l84_b80febd6a6_0 = local_t2p_l84_b80febd6a6_0._value if not local_t2p_l84_b80febd6a6_0._state else local_t2p_l84_b80febd6a6_0.get()
        local_t2p_l85_d19e62c43f_1 = local_t2p_l85_d19e62c43f_1._value if not local_t2p_l85_d19e62c43f_1._state else local_t2p_l85_d19e62c43f_1.get()
        local_t2p_l86_e42fdd540d_2 = local_t2p_l86_e42fdd540d_2._value if not local_t2p_l86_e42fdd540d_2._state else local_t2p_l86_e42fdd540d_2.get()
        local_t2p_l87_b8501ed3b0_3 = local_t2p_l87_b8501ed3b0_3._value if not local_t2p_l87_b8501ed3b0_3._state else local_t2p_l87_b8501ed3b0_3.get()
        local_t2p_l91_73f9084c56_7 = local_t2p_l91_73f9084c56_7._value if not local_t2p_l91_73f9084c56_7._state else local_t2p_l91_73f9084c56_7.get()
    global _linked_fn_vendor_loader_src_config_diff_ts_t2p_fn__586df20ce7, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_diff_ts_t2p_fn__586df20ce7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_diff_ts_t2p_fn__586df20ce7 = True
    try:
        def value_9():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_loader_src_config_diff_ts_t2p_cal_1a4a351ee0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_9()
            return _Function(fn_vendor_loader_src_config_diff_ts_t2p_cal_1a4a351ee0, invoke, clone, state._function_code(fn_vendor_loader_src_config_diff_ts_t2p_cal_1a4a351ee0), (state, ))
        value_10 = value_9()
        value_11 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_loader_src_config_diff_ts:696", "equal", 4.0, "", True, True, value_10, True)
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = local_t2p_l85_d19e62c43f_1
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13, True)
        value_15 = local_t2p_l91_73f9084c56_7
        value_16 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_14, value_15, True)
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l86_e42fdd540d_2
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_18, True)
        value_20 = local_t2p_l91_73f9084c56_7
        value_21 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_19, value_20, True)
        value_22 = _Cell(value_21)
        value_23 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l92_887e886a3b_23 = value_23
        value_25 = local_t2p_l92_887e886a3b_23
        value_26 = "hasOwn"
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_25, value_27, True)
        local_t2p_l93_bae8f70828_28 = value_28
        value_30 = local_t2p_l92_887e886a3b_23
        value_31 = local_t2p_l93_bae8f70828_28
        value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_30, value_31, True)
        local_t2p_l94_457d2acd90_32 = value_32
        value_34 = local_t2p_l94_457d2acd90_32
        value_35 = local_t2p_l92_887e886a3b_23
        value_36 = local_t2p_l93_bae8f70828_28
        value_37 = local_t2p_l87_b8501ed3b0_3
        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37, True)
        value_39 = _Cell(value_38)
        value_40 = local_t2p_l91_73f9084c56_7
        value_41 = _Cell(value_40)
        value_42 = _Vector([value_39, value_41], 2)
        local_t2p_l95_83189293b8_42 = _Cell(value_42)
        value_44 = local_t2p_l95_83189293b8_42
        value_45 = value_44
        value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_34, value_35, value_36, value_45, True)
        value_47 = value_46
        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47, True)
        if value_48:
            value_50 = local_t2p_l87_b8501ed3b0_3
            value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50, True)
            value_52 = local_t2p_l91_73f9084c56_7
            value_53 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_51, value_52, True)
            value_49 = value_53
        else:
            value_54 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            value_49 = value_54
        value_55 = _Cell(value_49)
        value_56 = local_t2p_l84_b80febd6a6_0
        value_57 = _Cell(value_56)
        value_58 = _Vector([value_17, value_22, value_55, value_57], 4)
        local_t2p_l96_15cb31a92e_58 = _Cell(value_58)
        value_60 = local_t2p_l96_15cb31a92e_58
        value_61 = value_60
        value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_11, value_12, value_61, "equal", True, True)
        return value_62
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_7aef18d70d = False
def fn_vendor_loader_src_config_diff_ts_t2p_cal_7aef18d70d(state, local_t2p_l97_710aa6b62f_0, local_t2p_l98_fb80d8a83a_1, local_t2p_l99_92f082e013_2, local_t2p_l100_b145b592de_3, local_t2p_l101_11840e347f_4, local_t2p_l102_cfdbf1cea5_5, local_t2p_l103_c6600a5705_6, local_t2p_l104_7e36effbcb_7, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_cal_7aef18d70d"
    if not _by_value:
        local_t2p_l97_710aa6b62f_0 = local_t2p_l97_710aa6b62f_0._value if not local_t2p_l97_710aa6b62f_0._state else local_t2p_l97_710aa6b62f_0.get()
        local_t2p_l98_fb80d8a83a_1 = local_t2p_l98_fb80d8a83a_1._value if not local_t2p_l98_fb80d8a83a_1._state else local_t2p_l98_fb80d8a83a_1.get()
        local_t2p_l99_92f082e013_2 = local_t2p_l99_92f082e013_2._value if not local_t2p_l99_92f082e013_2._state else local_t2p_l99_92f082e013_2.get()
        local_t2p_l100_b145b592de_3 = local_t2p_l100_b145b592de_3._value if not local_t2p_l100_b145b592de_3._state else local_t2p_l100_b145b592de_3.get()
        local_t2p_l101_11840e347f_4 = local_t2p_l101_11840e347f_4._value if not local_t2p_l101_11840e347f_4._state else local_t2p_l101_11840e347f_4.get()
        local_t2p_l102_cfdbf1cea5_5 = local_t2p_l102_cfdbf1cea5_5._value if not local_t2p_l102_cfdbf1cea5_5._state else local_t2p_l102_cfdbf1cea5_5.get()
        local_t2p_l104_7e36effbcb_7 = local_t2p_l104_7e36effbcb_7._value if not local_t2p_l104_7e36effbcb_7._state else local_t2p_l104_7e36effbcb_7.get()
    global _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_7aef18d70d, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_7aef18d70d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_7aef18d70d = True
    try:
        value_9 = local_t2p_l97_710aa6b62f_0
        value_10 = local_t2p_l98_fb80d8a83a_1
        value_11 = local_t2p_l99_92f082e013_2
        value_12 = local_t2p_l100_b145b592de_3
        value_13 = local_t2p_l104_7e36effbcb_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l101_11840e347f_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l102_cfdbf1cea5_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l104_7e36effbcb_7
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = fn_vendor_loader_src_config_diff_ts_t2p_fn__586df20ce7(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_2218bdd618 = False
def fn_vendor_loader_src_config_diff_ts_t2p_cal_2218bdd618(state, local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1, local_t2p_l107_4e12ac27c8_2, local_t2p_l108_d9cd7b3475_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_cal_2218bdd618"
    if not _by_value:
        local_t2p_l105_94afa48e74_0 = local_t2p_l105_94afa48e74_0._value if not local_t2p_l105_94afa48e74_0._state else local_t2p_l105_94afa48e74_0.get()
        local_t2p_l106_ce297db04e_1 = local_t2p_l106_ce297db04e_1._value if not local_t2p_l106_ce297db04e_1._state else local_t2p_l106_ce297db04e_1.get()
        local_t2p_l108_d9cd7b3475_3 = local_t2p_l108_d9cd7b3475_3._value if not local_t2p_l108_d9cd7b3475_3._state else local_t2p_l108_d9cd7b3475_3.get()
    global _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_2218bdd618, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_2218bdd618:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_2218bdd618 = True
    try:
        value_5 = local_t2p_l106_ce297db04e_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l108_d9cd7b3475_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l105_94afa48e74_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l108_d9cd7b3475_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_vendor_loader_src_config_diff_ts_isSchem_92580d09d1(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_487f32de81 = False
def fn_vendor_loader_src_config_diff_ts_t2p_cal_487f32de81(state, local_t2p_l109_9cb708f1bd_0, local_t2p_l110_ea352cdc7a_1, local_t2p_l111_90fcc95819_2, local_t2p_l112_d2555c70f0_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_cal_487f32de81"
    if not _by_value:
        local_t2p_l109_9cb708f1bd_0 = local_t2p_l109_9cb708f1bd_0._value if not local_t2p_l109_9cb708f1bd_0._state else local_t2p_l109_9cb708f1bd_0.get()
        local_t2p_l110_ea352cdc7a_1 = local_t2p_l110_ea352cdc7a_1._value if not local_t2p_l110_ea352cdc7a_1._state else local_t2p_l110_ea352cdc7a_1.get()
        local_t2p_l112_d2555c70f0_3 = local_t2p_l112_d2555c70f0_3._value if not local_t2p_l112_d2555c70f0_3._state else local_t2p_l112_d2555c70f0_3.get()
    global _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_487f32de81, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_487f32de81:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_487f32de81 = True
    try:
        value_5 = local_t2p_l110_ea352cdc7a_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l112_d2555c70f0_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l109_9cb708f1bd_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l112_d2555c70f0_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l112_d2555c70f0_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l112_d2555c70f0_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = fn_vendor_loader_src_config_diff_ts_equalEx_83d8595990(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_loader_src_config_diff_ts_t2p_mod_7792f26b17(state):
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_mod_7792f26b17"
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_config_diff_ts_t2p_mod_9a546c0f71
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_config_diff_ts_t2p_exp_41d0130264 = False
def fn_vendor_loader_src_config_diff_ts_t2p_exp_41d0130264(state):
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_exp_41d0130264"
    global _linked_fn_vendor_loader_src_config_diff_ts_t2p_exp_41d0130264, unit_73e301235121
    if not _linked_fn_vendor_loader_src_config_diff_ts_t2p_exp_41d0130264:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_loader_src_config_diff_ts_t2p_exp_41d0130264 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_loader_src_config_diff_ts_t2p_cal_487f32de81(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_loader_src_config_diff_ts_t2p_cal_487f32de81, invoke, clone, state._function_code(fn_vendor_loader_src_config_diff_ts_t2p_cal_487f32de81), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_loader_src_config_diff_ts:1962", "equalExceptVolatile", 3.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_diff_ts__initia_77340d6d5d = False
def fn_vendor_loader_src_config_diff_ts__initia_77340d6d5d(state) -> None:
    "Generated function: fn_vendor_loader_src_config_diff_ts__initia_77340d6d5d"
    global _linked_fn_vendor_loader_src_config_diff_ts__initia_77340d6d5d, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_diff_ts__initia_77340d6d5d:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_diff_ts__initia_77340d6d5d = True
    try:
        value_1 = state.global_vendor_loader_src_config_diff_ts_t2p_mod_9a546c0f71
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_vendor_loader_src_config_diff_ts_t2p_mod_2b6e64658f(state)
            def clone():
                return value_2()
            return _Function(fn_vendor_loader_src_config_diff_ts_t2p_mod_2b6e64658f, invoke, clone, state._function_code(fn_vendor_loader_src_config_diff_ts_t2p_mod_2b6e64658f), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn_vendor_loader_src_config_diff_ts_t2p_mod_75c1d40d14(state)
            def clone():
                return value_4()
            return _Function(fn_vendor_loader_src_config_diff_ts_t2p_mod_75c1d40d14, invoke, clone, state._function_code(fn_vendor_loader_src_config_diff_ts_t2p_mod_75c1d40d14), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_vendor_loader_src_config_diff_ts_t2p_mod_9a546c0f71
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn_vendor_loader_src_config_diff_ts_t2p_mod_7042250315(state)
            def clone():
                return value_8()
            return _Function(fn_vendor_loader_src_config_diff_ts_t2p_mod_7042250315, invoke, clone, state._function_code(fn_vendor_loader_src_config_diff_ts_t2p_mod_7042250315), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn_vendor_loader_src_config_diff_ts_t2p_mod_055d6fd6d3(state)
            def clone():
                return value_10()
            return _Function(fn_vendor_loader_src_config_diff_ts_t2p_mod_055d6fd6d3, invoke, clone, state._function_code(fn_vendor_loader_src_config_diff_ts_t2p_mod_055d6fd6d3), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_vendor_loader_src_config_diff_ts_t2p_mod_9a546c0f71
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "vendor/loader/src/config/diff.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_c1f27c58a7 = False
def fn_vendor_loader_src_config_diff_ts_t2p_mod_c1f27c58a7(state):
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_mod_c1f27c58a7"
    global _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_c1f27c58a7, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_c1f27c58a7:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_c1f27c58a7 = True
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

def fn_vendor_loader_src_config_diff_ts__initia_088f8939b1(state) -> None:
    "Generated function: fn_vendor_loader_src_config_diff_ts__initia_088f8939b1"
    try:
        value_1 = fn_vendor_loader_src_config_diff_ts__initia_77340d6d5d(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
