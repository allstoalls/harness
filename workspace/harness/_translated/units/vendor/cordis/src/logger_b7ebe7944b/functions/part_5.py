# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1517__50d1beb120 = False
def fn_vendor_cordis_src_logger_ts_t2p_fn_1517__50d1beb120(state, local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1, local_t2p_l80_57d75c6e32_2, local_t2p_l81_ac80d6242e_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_fn_1517__50d1beb120"
    if not _by_value:
        local_t2p_l81_ac80d6242e_3 = local_t2p_l81_ac80d6242e_3._value if not local_t2p_l81_ac80d6242e_3._state else local_t2p_l81_ac80d6242e_3.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1517__50d1beb120, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1517__50d1beb120:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1517__50d1beb120 = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
        local_t2p_l82_620cd159b2_5 = value_5
        value_7 = local_t2p_l82_620cd159b2_5
        value_8 = "stringify"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l83_8862fa430a_10 = value_10
        value_12 = local_t2p_l82_620cd159b2_5
        value_13 = local_t2p_l83_8862fa430a_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l84_b80febd6a6_14 = value_14
        value_16 = local_t2p_l84_b80febd6a6_14
        value_17 = local_t2p_l82_620cd159b2_5
        value_18 = local_t2p_l83_8862fa430a_10
        value_19 = local_t2p_l81_ac80d6242e_3
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_20], 1)
        local_t2p_l85_d19e62c43f_21 = _Cell(value_21)
        value_23 = local_t2p_l85_d19e62c43f_21
        value_24 = value_23
        value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_24, True)
        value_26 = value_25
        return value_26
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1556__66a024cdab = False
def fn_vendor_cordis_src_logger_ts_t2p_fn_1556__66a024cdab(state, local_t2p_l90_7eadb0def4_0, local_t2p_l91_73f9084c56_1, local_t2p_l92_887e886a3b_2, local_t2p_l93_bae8f70828_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_fn_1556__66a024cdab"
    if not _by_value:
        local_t2p_l93_bae8f70828_3 = local_t2p_l93_bae8f70828_3._value if not local_t2p_l93_bae8f70828_3._state else local_t2p_l93_bae8f70828_3.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1556__66a024cdab, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1556__66a024cdab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1556__66a024cdab = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
        local_t2p_l94_457d2acd90_5 = value_5
        value_7 = local_t2p_l94_457d2acd90_5
        value_8 = "stringify"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l95_83189293b8_10 = value_10
        value_12 = local_t2p_l94_457d2acd90_5
        value_13 = local_t2p_l95_83189293b8_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l96_15cb31a92e_14 = value_14
        value_16 = local_t2p_l96_15cb31a92e_14
        value_17 = local_t2p_l94_457d2acd90_5
        value_18 = local_t2p_l95_83189293b8_10
        value_19 = local_t2p_l93_bae8f70828_3
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_20], 1)
        local_t2p_l97_710aa6b62f_21 = _Cell(value_21)
        value_23 = local_t2p_l97_710aa6b62f_21
        value_24 = value_23
        value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_24, True)
        value_26 = value_25
        return value_26
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_fn_3467__ba41022883 = False
def fn_vendor_cordis_src_logger_ts_t2p_fn_3467__ba41022883(state, local_t2p_l162_8080691cd2_0, local_t2p_l163_2b47db7f96_1, local_t2p_l164_eedf7b2887_2, local_t2p_l165_e9f40e69ab_3, local_t2p_l166_17780fbaaa_4, local_t2p_l167_539316a31d_5, local_t2p_l168_b0cb593167_6, local_t2p_l169_cfb1510321_7, local_t2p_l170_ee05324780_8, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_fn_3467__ba41022883"
    if not _by_value:
        local_t2p_l163_2b47db7f96_1 = local_t2p_l163_2b47db7f96_1._value if not local_t2p_l163_2b47db7f96_1._state else local_t2p_l163_2b47db7f96_1.get()
        local_t2p_l164_eedf7b2887_2 = local_t2p_l164_eedf7b2887_2._value if not local_t2p_l164_eedf7b2887_2._state else local_t2p_l164_eedf7b2887_2.get()
        local_t2p_l165_e9f40e69ab_3 = local_t2p_l165_e9f40e69ab_3._value if not local_t2p_l165_e9f40e69ab_3._state else local_t2p_l165_e9f40e69ab_3.get()
        local_t2p_l169_cfb1510321_7 = local_t2p_l169_cfb1510321_7._value if not local_t2p_l169_cfb1510321_7._state else local_t2p_l169_cfb1510321_7.get()
        local_t2p_l170_ee05324780_8 = local_t2p_l170_ee05324780_8._value if not local_t2p_l170_ee05324780_8._state else local_t2p_l170_ee05324780_8.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_3467__ba41022883, unit_276400ce220d, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_3467__ba41022883:
        from harness._translated.units.vendor.cordis.src import logger_b7ebe7944b as unit_276400ce220d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_3467__ba41022883 = True
    try:
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "formatter", False, True)
        local_t2p_l171_a234491217_10 = value_10
        value_12 = local_t2p_l169_cfb1510321_7
        value_13 = "%%"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_12, value_14, True)
        value_16 = value_15
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17, True)
        if value_18:
            value_19 = "%"
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
            return value_20
        else:
            pass
        value_21 = local_t2p_l171_a234491217_10
        value_22 = local_t2p_l163_2b47db7f96_1
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "formatters", True)
        local_t2p_l172_329f1406cf_23 = value_23
        value_25 = local_t2p_l172_329f1406cf_23
        value_26 = value_25.tag
        value_27 = value_26 == 0
        value_28 = value_27
        if not value_27:
            value_29 = local_t2p_l172_329f1406cf_23
            value_30 = value_29.tag
            value_31 = value_30 == 1
            value_28 = value_31
        if value_28:
            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_32 = value_33
        else:
            value_34 = local_t2p_l172_329f1406cf_23
            value_35 = local_t2p_l170_ee05324780_8
            value_36 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_34, value_35, True)
            value_32 = value_36
        value_37 = value_32
        local_t2p_l173_06567c6827_37 = value_37
        value_39 = local_t2p_l173_06567c6827_37
        value_40 = value_39.tag
        value_41 = value_40 == 0
        value_42 = value_41
        if not value_41:
            value_43 = local_t2p_l173_06567c6827_37
            value_44 = value_43.tag
            value_45 = value_44 == 1
            value_42 = value_45
        if value_42:
            value_47 = state.global_vendor_cordis_src_logger_ts_defaultForma_cfbddf59f9
            value_47 = value_47._value if not value_47._state else value_47.get()
            value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_47, "defaultFormatters", True)
            value_49 = local_t2p_l170_ee05324780_8
            value_50 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_48, value_49, True)
            value_46 = value_50
        else:
            value_51 = local_t2p_l173_06567c6827_37
            value_46 = value_51
        value_52 = value_46
        value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_52, True)
        value_54 = local_t2p_l171_a234491217_10
        value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
        value_56 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_55, True)
        value_57 = value_56
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
        value_59 = "function"
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
        value_61 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_58, value_60, True)
        value_62 = value_61
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_62,))
        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_63, True)
        if value_64:
            value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "value", False, True)
            local_t2p_l174_40543aba3e_65 = value_65
            value_67 = local_t2p_l174_40543aba3e_65
            value_68 = local_t2p_l165_e9f40e69ab_3
            value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68, True)
            local_t2p_l175_9a4619eb6b_69 = value_69
            value_71 = local_t2p_l175_9a4619eb6b_69
            value_72 = "shift"
            value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
            value_74 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_71, value_73, True)
            local_t2p_l176_e12fe5541c_74 = value_74
            value_76 = local_t2p_l175_9a4619eb6b_69
            value_77 = local_t2p_l176_e12fe5541c_74
            value_78 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_76, value_77, True)
            local_t2p_l177_6943ff4e80_78 = value_78
            value_80 = local_t2p_l177_6943ff4e80_78
            value_81 = local_t2p_l175_9a4619eb6b_69
            value_82 = local_t2p_l176_e12fe5541c_74
            value_83 = _Vector([], 0)
            local_t2p_l178_3fae759af4_83 = _Cell(value_83)
            value_85 = local_t2p_l178_3fae759af4_83
            value_86 = value_85
            value_87 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_80, value_81, value_82, value_86, True)
            value_88 = value_87
            value_89 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_67, value_88, True)
            value_90 = local_t2p_l171_a234491217_10
            value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_90, True)
            value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_93 = local_t2p_l174_40543aba3e_65
            value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_93, True)
            value_95 = _Cell(value_94)
            value_96 = local_t2p_l163_2b47db7f96_1
            value_97 = _Cell(value_96)
            value_98 = local_t2p_l164_eedf7b2887_2
            value_99 = _Cell(value_98)
            value_100 = _Vector([value_95, value_97, value_99], 3)
            local_t2p_l179_3f91bb9e57_100 = _Cell(value_100)
            value_102 = local_t2p_l179_3f91bb9e57_100
            value_103 = value_102
            value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_91, value_92, value_103, "formatter", True, True)
            return value_104
        else:
            pass
        value_105 = local_t2p_l169_cfb1510321_7
        return value_105
        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_106
        return None
    except _Return as returned:
        return returned.value
