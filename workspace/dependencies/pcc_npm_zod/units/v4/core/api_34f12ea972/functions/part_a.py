# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_6dba2bb442 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6dba2bb442(state, local_t2p_l77_93acd82ba8_0, local_t2p_l78_74f2c69a00_1, local_t2p_l79_e582939d8a_2, local_t2p_l80_57d75c6e32_3, local_t2p_l81_ac80d6242e_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6dba2bb442"
    if not _by_value:
        local_t2p_l80_57d75c6e32_3 = local_t2p_l80_57d75c6e32_3._value if not local_t2p_l80_57d75c6e32_3._state else local_t2p_l80_57d75c6e32_3.get()
        local_t2p_l81_ac80d6242e_4 = local_t2p_l81_ac80d6242e_4._value if not local_t2p_l81_ac80d6242e_4._state else local_t2p_l81_ac80d6242e_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6dba2bb442, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6dba2bb442:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6dba2bb442 = True
    try:
        value_6 = local_t2p_l80_57d75c6e32_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l82_620cd159b2_7 = value_7
        value_9 = local_t2p_l82_620cd159b2_7
        value_10 = "string"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l82_620cd159b2_7
        value_14 = "uuid"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "format", value_15, True)
        value_17 = local_t2p_l82_620cd159b2_7
        value_18 = "string_format"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "check", value_19, True)
        value_21 = local_t2p_l82_620cd159b2_7
        value_22 = False
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "abort", value_23, True)
        value_25 = local_t2p_l82_620cd159b2_7
        value_26 = "v6"
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_25, "version", value_27, True)
        value_29 = local_t2p_l82_620cd159b2_7
        value_30 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_30 = value_30._value if not value_30._state else value_30.get()
        value_31 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_30, True)
        local_t2p_l83_8862fa430a_31 = value_31
        value_33 = local_t2p_l83_8862fa430a_31
        value_34 = "normalizeParams"
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
        value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_33, value_35, True)
        local_t2p_l84_b80febd6a6_36 = value_36
        value_38 = local_t2p_l83_8862fa430a_31
        value_39 = local_t2p_l84_b80febd6a6_36
        value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_38, value_39, True)
        local_t2p_l85_d19e62c43f_40 = value_40
        value_42 = local_t2p_l85_d19e62c43f_40
        value_43 = local_t2p_l83_8862fa430a_31
        value_44 = local_t2p_l84_b80febd6a6_36
        value_45 = local_t2p_l81_ac80d6242e_4
        value_46 = _Cell(value_45)
        value_47 = _Vector([value_46], 1)
        local_t2p_l86_e42fdd540d_47 = _Cell(value_47)
        value_49 = local_t2p_l86_e42fdd540d_47
        value_50 = value_49
        value_51 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_42, value_43, value_44, value_50, True)
        value_52 = value_51
        value_53 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_29, value_52, True)
        value_54 = local_t2p_l82_620cd159b2_7
        value_55 = value_54
        value_56 = _Cell(value_55)
        value_57 = _Vector([value_56], 1)
        local_t2p_l87_b8501ed3b0_57 = _Cell(value_57)
        value_59 = local_t2p_l87_b8501ed3b0_57
        value_60 = value_59
        value_61 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_60, True)
        return value_61
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_62
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4cd51062c8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4cd51062c8(state, local_t2p_l143_6d81c35155_0, local_t2p_l144_afba9a0f90_1, local_t2p_l145_0cd52f4c23_2, local_t2p_l146_e0c98ecf34_3, local_t2p_l147_f90dc91665_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4cd51062c8"
    if not _by_value:
        local_t2p_l146_e0c98ecf34_3 = local_t2p_l146_e0c98ecf34_3._value if not local_t2p_l146_e0c98ecf34_3._state else local_t2p_l146_e0c98ecf34_3.get()
        local_t2p_l147_f90dc91665_4 = local_t2p_l147_f90dc91665_4._value if not local_t2p_l147_f90dc91665_4._state else local_t2p_l147_f90dc91665_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4cd51062c8, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4cd51062c8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4cd51062c8 = True
    try:
        value_6 = local_t2p_l146_e0c98ecf34_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l148_6d4368a803_7 = value_7
        value_9 = local_t2p_l148_6d4368a803_7
        value_10 = "string"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l148_6d4368a803_7
        value_14 = "cuid2"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "format", value_15, True)
        value_17 = local_t2p_l148_6d4368a803_7
        value_18 = "string_format"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "check", value_19, True)
        value_21 = local_t2p_l148_6d4368a803_7
        value_22 = False
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "abort", value_23, True)
        value_25 = local_t2p_l148_6d4368a803_7
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_26, True)
        local_t2p_l149_a3697c3e83_27 = value_27
        value_29 = local_t2p_l149_a3697c3e83_27
        value_30 = "normalizeParams"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l150_e87f8ce08f_32 = value_32
        value_34 = local_t2p_l149_a3697c3e83_27
        value_35 = local_t2p_l150_e87f8ce08f_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l151_9fc4f6207a_36 = value_36
        value_38 = local_t2p_l151_9fc4f6207a_36
        value_39 = local_t2p_l149_a3697c3e83_27
        value_40 = local_t2p_l150_e87f8ce08f_32
        value_41 = local_t2p_l147_f90dc91665_4
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l152_3241db987f_43 = _Cell(value_43)
        value_45 = local_t2p_l152_3241db987f_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_46, True)
        value_48 = value_47
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_25, value_48, True)
        value_50 = local_t2p_l148_6d4368a803_7
        value_51 = value_50
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l153_32630c5be0_53 = _Cell(value_53)
        value_55 = local_t2p_l153_32630c5be0_53
        value_56 = value_55
        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_56, True)
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a18fa062b6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a18fa062b6(state, local_t2p_l209_724b6680cc_0, local_t2p_l210_0f00f135c2_1, local_t2p_l211_804722c2e7_2, local_t2p_l212_c44a312e45_3, local_t2p_l213_82c75efeee_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a18fa062b6"
    if not _by_value:
        local_t2p_l212_c44a312e45_3 = local_t2p_l212_c44a312e45_3._value if not local_t2p_l212_c44a312e45_3._state else local_t2p_l212_c44a312e45_3.get()
        local_t2p_l213_82c75efeee_4 = local_t2p_l213_82c75efeee_4._value if not local_t2p_l213_82c75efeee_4._state else local_t2p_l213_82c75efeee_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a18fa062b6, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a18fa062b6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a18fa062b6 = True
    try:
        value_6 = local_t2p_l212_c44a312e45_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l214_0cab2ba1c0_7 = value_7
        value_9 = local_t2p_l214_0cab2ba1c0_7
        value_10 = "string"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l214_0cab2ba1c0_7
        value_14 = "mac"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "format", value_15, True)
        value_17 = local_t2p_l214_0cab2ba1c0_7
        value_18 = "string_format"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "check", value_19, True)
        value_21 = local_t2p_l214_0cab2ba1c0_7
        value_22 = False
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "abort", value_23, True)
        value_25 = local_t2p_l214_0cab2ba1c0_7
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_26, True)
        local_t2p_l215_d22d0faa12_27 = value_27
        value_29 = local_t2p_l215_d22d0faa12_27
        value_30 = "normalizeParams"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l216_8c17a7d239_32 = value_32
        value_34 = local_t2p_l215_d22d0faa12_27
        value_35 = local_t2p_l216_8c17a7d239_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l217_b4ca42f6f8_36 = value_36
        value_38 = local_t2p_l217_b4ca42f6f8_36
        value_39 = local_t2p_l215_d22d0faa12_27
        value_40 = local_t2p_l216_8c17a7d239_32
        value_41 = local_t2p_l213_82c75efeee_4
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l218_d0778f7314_43 = _Cell(value_43)
        value_45 = local_t2p_l218_d0778f7314_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_46, True)
        value_48 = value_47
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_25, value_48, True)
        value_50 = local_t2p_l214_0cab2ba1c0_7
        value_51 = value_50
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l219_02df5149c4_53 = _Cell(value_53)
        value_55 = local_t2p_l219_02df5149c4_53
        value_56 = value_55
        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_56, True)
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_733e8db290 = False
def fn____npm_cache_packages_e149b34141797f1bdf_733e8db290(state, local_t2p_l231_a364d5672e_0, local_t2p_l232_30d45adcf1_1, local_t2p_l233_e0ea624ee3_2, local_t2p_l234_99f8724dff_3, local_t2p_l235_26c22d455c_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_733e8db290"
    if not _by_value:
        local_t2p_l234_99f8724dff_3 = local_t2p_l234_99f8724dff_3._value if not local_t2p_l234_99f8724dff_3._state else local_t2p_l234_99f8724dff_3.get()
        local_t2p_l235_26c22d455c_4 = local_t2p_l235_26c22d455c_4._value if not local_t2p_l235_26c22d455c_4._state else local_t2p_l235_26c22d455c_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_733e8db290, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_733e8db290:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_733e8db290 = True
    try:
        value_6 = local_t2p_l234_99f8724dff_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l236_fe30b3e5b5_7 = value_7
        value_9 = local_t2p_l236_fe30b3e5b5_7
        value_10 = "string"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l236_fe30b3e5b5_7
        value_14 = "cidrv6"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "format", value_15, True)
        value_17 = local_t2p_l236_fe30b3e5b5_7
        value_18 = "string_format"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "check", value_19, True)
        value_21 = local_t2p_l236_fe30b3e5b5_7
        value_22 = False
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "abort", value_23, True)
        value_25 = local_t2p_l236_fe30b3e5b5_7
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_26, True)
        local_t2p_l237_c486ecb3d7_27 = value_27
        value_29 = local_t2p_l237_c486ecb3d7_27
        value_30 = "normalizeParams"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l238_82cc8a8f4f_32 = value_32
        value_34 = local_t2p_l237_c486ecb3d7_27
        value_35 = local_t2p_l238_82cc8a8f4f_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l239_4a1fc9c484_36 = value_36
        value_38 = local_t2p_l239_4a1fc9c484_36
        value_39 = local_t2p_l237_c486ecb3d7_27
        value_40 = local_t2p_l238_82cc8a8f4f_32
        value_41 = local_t2p_l235_26c22d455c_4
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l240_b2de68daa3_43 = _Cell(value_43)
        value_45 = local_t2p_l240_b2de68daa3_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_46, True)
        value_48 = value_47
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_25, value_48, True)
        value_50 = local_t2p_l236_fe30b3e5b5_7
        value_51 = value_50
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l241_ea025e53d8_53 = _Cell(value_53)
        value_55 = local_t2p_l241_ea025e53d8_53
        value_56 = value_55
        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_56, True)
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a36223140c = False
def fn____npm_cache_packages_e149b34141797f1bdf_a36223140c(state, local_t2p_l242_b6edf2537f_0, local_t2p_l243_ca8ea9adc4_1, local_t2p_l244_a1c0e986e2_2, local_t2p_l245_2dbae27358_3, local_t2p_l246_0cb76d6b74_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a36223140c"
    if not _by_value:
        local_t2p_l245_2dbae27358_3 = local_t2p_l245_2dbae27358_3._value if not local_t2p_l245_2dbae27358_3._state else local_t2p_l245_2dbae27358_3.get()
        local_t2p_l246_0cb76d6b74_4 = local_t2p_l246_0cb76d6b74_4._value if not local_t2p_l246_0cb76d6b74_4._state else local_t2p_l246_0cb76d6b74_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a36223140c, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a36223140c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a36223140c = True
    try:
        value_6 = local_t2p_l245_2dbae27358_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l247_8ba40fafca_7 = value_7
        value_9 = local_t2p_l247_8ba40fafca_7
        value_10 = "string"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l247_8ba40fafca_7
        value_14 = "base64"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "format", value_15, True)
        value_17 = local_t2p_l247_8ba40fafca_7
        value_18 = "string_format"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "check", value_19, True)
        value_21 = local_t2p_l247_8ba40fafca_7
        value_22 = False
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "abort", value_23, True)
        value_25 = local_t2p_l247_8ba40fafca_7
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_26, True)
        local_t2p_l248_babe08786a_27 = value_27
        value_29 = local_t2p_l248_babe08786a_27
        value_30 = "normalizeParams"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l249_fdaedc4341_32 = value_32
        value_34 = local_t2p_l248_babe08786a_27
        value_35 = local_t2p_l249_fdaedc4341_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l250_56655f14ae_36 = value_36
        value_38 = local_t2p_l250_56655f14ae_36
        value_39 = local_t2p_l248_babe08786a_27
        value_40 = local_t2p_l249_fdaedc4341_32
        value_41 = local_t2p_l246_0cb76d6b74_4
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l251_ee109d0e5e_43 = _Cell(value_43)
        value_45 = local_t2p_l251_ee109d0e5e_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_46, True)
        value_48 = value_47
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_25, value_48, True)
        value_50 = local_t2p_l247_8ba40fafca_7
        value_51 = value_50
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l252_8ef0626be3_53 = _Cell(value_53)
        value_55 = local_t2p_l252_8ef0626be3_53
        value_56 = value_55
        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_56, True)
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_128071a12e = False
def fn____npm_cache_packages_e149b34141797f1bdf_128071a12e(state, local_t2p_l319_55f9447d0a_0, local_t2p_l320_011cf9de93_1, local_t2p_l321_fbd27d887b_2, local_t2p_l322_de35ee4485_3, local_t2p_l323_ed570822ba_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_128071a12e"
    if not _by_value:
        local_t2p_l322_de35ee4485_3 = local_t2p_l322_de35ee4485_3._value if not local_t2p_l322_de35ee4485_3._state else local_t2p_l322_de35ee4485_3.get()
        local_t2p_l323_ed570822ba_4 = local_t2p_l323_ed570822ba_4._value if not local_t2p_l323_ed570822ba_4._state else local_t2p_l323_ed570822ba_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_128071a12e, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_128071a12e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_128071a12e = True
    try:
        value_6 = local_t2p_l322_de35ee4485_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l324_b4cf9a5979_7 = value_7
        value_9 = local_t2p_l324_b4cf9a5979_7
        value_10 = "string"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l324_b4cf9a5979_7
        value_14 = "date"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "format", value_15, True)
        value_17 = local_t2p_l324_b4cf9a5979_7
        value_18 = "string_format"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "check", value_19, True)
        value_21 = local_t2p_l324_b4cf9a5979_7
        value_22 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_22 = value_22._value if not value_22._state else value_22.get()
        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_22, True)
        local_t2p_l325_70cef00322_23 = value_23
        value_25 = local_t2p_l325_70cef00322_23
        value_26 = "normalizeParams"
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_25, value_27, True)
        local_t2p_l326_c078a6d1d4_28 = value_28
        value_30 = local_t2p_l325_70cef00322_23
        value_31 = local_t2p_l326_c078a6d1d4_28
        value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_30, value_31, True)
        local_t2p_l327_e6eb69a503_32 = value_32
        value_34 = local_t2p_l327_e6eb69a503_32
        value_35 = local_t2p_l325_70cef00322_23
        value_36 = local_t2p_l326_c078a6d1d4_28
        value_37 = local_t2p_l323_ed570822ba_4
        value_38 = _Cell(value_37)
        value_39 = _Vector([value_38], 1)
        local_t2p_l328_670452ffce_39 = _Cell(value_39)
        value_41 = local_t2p_l328_670452ffce_39
        value_42 = value_41
        value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_34, value_35, value_36, value_42, True)
        value_44 = value_43
        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_21, value_44, True)
        value_46 = local_t2p_l324_b4cf9a5979_7
        value_47 = value_46
        value_48 = _Cell(value_47)
        value_49 = _Vector([value_48], 1)
        local_t2p_l329_66e44cccec_49 = _Cell(value_49)
        value_51 = local_t2p_l329_66e44cccec_49
        value_52 = value_51
        value_53 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_52, True)
        return value_53
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_54
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_06dd9cde65 = False
def fn____npm_cache_packages_e149b34141797f1bdf_06dd9cde65(state, local_t2p_l433_9754cc4ce1_0, local_t2p_l434_82ee72bd7a_1, local_t2p_l435_db9aa165d2_2, local_t2p_l436_f9299e6a57_3, local_t2p_l437_889804e607_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_06dd9cde65"
    if not _by_value:
        local_t2p_l436_f9299e6a57_3 = local_t2p_l436_f9299e6a57_3._value if not local_t2p_l436_f9299e6a57_3._state else local_t2p_l436_f9299e6a57_3.get()
        local_t2p_l437_889804e607_4 = local_t2p_l437_889804e607_4._value if not local_t2p_l437_889804e607_4._state else local_t2p_l437_889804e607_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_06dd9cde65, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_06dd9cde65:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_06dd9cde65 = True
    try:
        value_6 = local_t2p_l436_f9299e6a57_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l438_aa2616c465_7 = value_7
        value_9 = local_t2p_l438_aa2616c465_7
        value_10 = "boolean"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l438_aa2616c465_7
        value_14 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_14 = value_14._value if not value_14._state else value_14.get()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_14, True)
        local_t2p_l439_3c123da189_15 = value_15
        value_17 = local_t2p_l439_3c123da189_15
        value_18 = "normalizeParams"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_17, value_19, True)
        local_t2p_l440_8d797c0d3a_20 = value_20
        value_22 = local_t2p_l439_3c123da189_15
        value_23 = local_t2p_l440_8d797c0d3a_20
        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_22, value_23, True)
        local_t2p_l441_8510a59661_24 = value_24
        value_26 = local_t2p_l441_8510a59661_24
        value_27 = local_t2p_l439_3c123da189_15
        value_28 = local_t2p_l440_8d797c0d3a_20
        value_29 = local_t2p_l437_889804e607_4
        value_30 = _Cell(value_29)
        value_31 = _Vector([value_30], 1)
        local_t2p_l442_981916214f_31 = _Cell(value_31)
        value_33 = local_t2p_l442_981916214f_31
        value_34 = value_33
        value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_26, value_27, value_28, value_34, True)
        value_36 = value_35
        value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_13, value_36, True)
        value_38 = local_t2p_l438_aa2616c465_7
        value_39 = value_38
        value_40 = _Cell(value_39)
        value_41 = _Vector([value_40], 1)
        local_t2p_l443_7cdff1acde_41 = _Cell(value_41)
        value_43 = local_t2p_l443_7cdff1acde_41
        value_44 = value_43
        value_45 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_44, True)
        return value_45
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_46
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bfe7f2bd01 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bfe7f2bd01(state, local_t2p_l555_dfdcbc3755_0, local_t2p_l556_15b400df29_1, local_t2p_l557_e2803761bd_2, local_t2p_l558_a50ee4c0e6_3, local_t2p_l559_2c535902bc_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bfe7f2bd01"
    if not _by_value:
        local_t2p_l558_a50ee4c0e6_3 = local_t2p_l558_a50ee4c0e6_3._value if not local_t2p_l558_a50ee4c0e6_3._state else local_t2p_l558_a50ee4c0e6_3.get()
        local_t2p_l559_2c535902bc_4 = local_t2p_l559_2c535902bc_4._value if not local_t2p_l559_2c535902bc_4._state else local_t2p_l559_2c535902bc_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bfe7f2bd01, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bfe7f2bd01:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bfe7f2bd01 = True
    try:
        value_6 = local_t2p_l558_a50ee4c0e6_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l560_5d6fc149fa_7 = value_7
        value_9 = local_t2p_l560_5d6fc149fa_7
        value_10 = "void"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l560_5d6fc149fa_7
        value_14 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_14 = value_14._value if not value_14._state else value_14.get()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_14, True)
        local_t2p_l561_b018810c9d_15 = value_15
        value_17 = local_t2p_l561_b018810c9d_15
        value_18 = "normalizeParams"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_17, value_19, True)
        local_t2p_l562_5ff29ab6b7_20 = value_20
        value_22 = local_t2p_l561_b018810c9d_15
        value_23 = local_t2p_l562_5ff29ab6b7_20
        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_22, value_23, True)
        local_t2p_l563_4270d02cdb_24 = value_24
        value_26 = local_t2p_l563_4270d02cdb_24
        value_27 = local_t2p_l561_b018810c9d_15
        value_28 = local_t2p_l562_5ff29ab6b7_20
        value_29 = local_t2p_l559_2c535902bc_4
        value_30 = _Cell(value_29)
        value_31 = _Vector([value_30], 1)
        local_t2p_l564_efa1141083_31 = _Cell(value_31)
        value_33 = local_t2p_l564_efa1141083_31
        value_34 = value_33
        value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_26, value_27, value_28, value_34, True)
        value_36 = value_35
        value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_13, value_36, True)
        value_38 = local_t2p_l560_5d6fc149fa_7
        value_39 = value_38
        value_40 = _Cell(value_39)
        value_41 = _Vector([value_40], 1)
        local_t2p_l565_579a05e406_41 = _Cell(value_41)
        value_43 = local_t2p_l565_579a05e406_41
        value_44 = value_43
        value_45 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_44, True)
        return value_45
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_46
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_115f858ea8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_115f858ea8(state, local_t2p_l674_d1ce2788bf_0, local_t2p_l675_4094721b58_1, local_t2p_l676_0cbaeab165_2, local_t2p_l677_94601467aa_3, local_t2p_l678_6c87c6a3ff_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_115f858ea8"
    if not _by_value:
        local_t2p_l677_94601467aa_3 = local_t2p_l677_94601467aa_3._value if not local_t2p_l677_94601467aa_3._state else local_t2p_l677_94601467aa_3.get()
        local_t2p_l678_6c87c6a3ff_4 = local_t2p_l678_6c87c6a3ff_4._value if not local_t2p_l678_6c87c6a3ff_4._state else local_t2p_l678_6c87c6a3ff_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_115f858ea8, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf0af30de88f, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_115f858ea8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_115f858ea8 = True
    try:
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_8c89678a12
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6, True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "$ZodCheckMaxSize", True)
        value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l679_59386d15de_9 = value_9
        value_11 = local_t2p_l679_59386d15de_9
        value_12 = "max_size"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_11, "check", value_13, True)
        value_15 = local_t2p_l679_59386d15de_9
        value_16 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_16 = value_16._value if not value_16._state else value_16.get()
        value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_16, True)
        local_t2p_l680_60d4bff0cf_17 = value_17
        value_19 = local_t2p_l680_60d4bff0cf_17
        value_20 = "normalizeParams"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_19, value_21, True)
        local_t2p_l681_68a5fc9c41_22 = value_22
        value_24 = local_t2p_l680_60d4bff0cf_17
        value_25 = local_t2p_l681_68a5fc9c41_22
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_25, True)
        local_t2p_l682_ba80ab6d2f_26 = value_26
        value_28 = local_t2p_l682_ba80ab6d2f_26
        value_29 = local_t2p_l680_60d4bff0cf_17
        value_30 = local_t2p_l681_68a5fc9c41_22
        value_31 = local_t2p_l678_6c87c6a3ff_4
        value_32 = _Cell(value_31)
        value_33 = _Vector([value_32], 1)
        local_t2p_l683_80b808841d_33 = _Cell(value_33)
        value_35 = local_t2p_l683_80b808841d_33
        value_36 = value_35
        value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_29, value_30, value_36, True)
        value_38 = value_37
        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_15, value_38, True)
        value_40 = local_t2p_l679_59386d15de_9
        value_41 = local_t2p_l677_94601467aa_3
        value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_40, "maximum", value_41, True)
        value_43 = local_t2p_l679_59386d15de_9
        value_44 = value_43
        value_45 = _Cell(value_44)
        value_46 = _Vector([value_45], 1)
        local_t2p_l684_6b13b4dad6_46 = _Cell(value_46)
        value_48 = local_t2p_l684_6b13b4dad6_46
        value_49 = value_48
        value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_8, value_49, True)
        return value_50
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_51
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a73058e4c9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a73058e4c9(state, local_t2p_l696_cdc11a75b6_0, local_t2p_l697_7c5a81d2ed_1, local_t2p_l698_842daee19c_2, local_t2p_l699_7be156771c_3, local_t2p_l700_7aaa304b72_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a73058e4c9"
    if not _by_value:
        local_t2p_l699_7be156771c_3 = local_t2p_l699_7be156771c_3._value if not local_t2p_l699_7be156771c_3._state else local_t2p_l699_7be156771c_3.get()
        local_t2p_l700_7aaa304b72_4 = local_t2p_l700_7aaa304b72_4._value if not local_t2p_l700_7aaa304b72_4._state else local_t2p_l700_7aaa304b72_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a73058e4c9, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf0af30de88f, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a73058e4c9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a73058e4c9 = True
    try:
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_8c89678a12
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6, True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "$ZodCheckSizeEquals", True)
        value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l701_5f794eb7c4_9 = value_9
        value_11 = local_t2p_l701_5f794eb7c4_9
        value_12 = "size_equals"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_11, "check", value_13, True)
        value_15 = local_t2p_l701_5f794eb7c4_9
        value_16 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_16 = value_16._value if not value_16._state else value_16.get()
        value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_16, True)
        local_t2p_l702_aeca9e656a_17 = value_17
        value_19 = local_t2p_l702_aeca9e656a_17
        value_20 = "normalizeParams"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_19, value_21, True)
        local_t2p_l703_80f3c30de0_22 = value_22
        value_24 = local_t2p_l702_aeca9e656a_17
        value_25 = local_t2p_l703_80f3c30de0_22
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_25, True)
        local_t2p_l704_98633b8250_26 = value_26
        value_28 = local_t2p_l704_98633b8250_26
        value_29 = local_t2p_l702_aeca9e656a_17
        value_30 = local_t2p_l703_80f3c30de0_22
        value_31 = local_t2p_l700_7aaa304b72_4
        value_32 = _Cell(value_31)
        value_33 = _Vector([value_32], 1)
        local_t2p_l705_e7f5534963_33 = _Cell(value_33)
        value_35 = local_t2p_l705_e7f5534963_33
        value_36 = value_35
        value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_29, value_30, value_36, True)
        value_38 = value_37
        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_15, value_38, True)
        value_40 = local_t2p_l701_5f794eb7c4_9
        value_41 = local_t2p_l699_7be156771c_3
        value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_40, "size", value_41, True)
        value_43 = local_t2p_l701_5f794eb7c4_9
        value_44 = value_43
        value_45 = _Cell(value_44)
        value_46 = _Vector([value_45], 1)
        local_t2p_l706_09657225a7_46 = _Cell(value_46)
        value_48 = local_t2p_l706_09657225a7_46
        value_49 = value_48
        value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_8, value_49, True)
        return value_50
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_51
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c1bbeb8109 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c1bbeb8109(state, local_t2p_l762_958dc011ef_0, local_t2p_l763_8a8c0ae1d2_1, local_t2p_l764_cc48d4c60a_2, local_t2p_l765_375e29e749_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c1bbeb8109"
    if not _by_value:
        local_t2p_l765_375e29e749_3 = local_t2p_l765_375e29e749_3._value if not local_t2p_l765_375e29e749_3._state else local_t2p_l765_375e29e749_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c1bbeb8109, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf0af30de88f, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c1bbeb8109:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c1bbeb8109 = True
    try:
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_8c89678a12
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_5, True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "$ZodCheckUpperCase", True)
        value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l766_b9767ceb6a_8 = value_8
        value_10 = local_t2p_l766_b9767ceb6a_8
        value_11 = "string_format"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_10, "check", value_12, True)
        value_14 = local_t2p_l766_b9767ceb6a_8
        value_15 = "uppercase"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_14, "format", value_16, True)
        value_18 = local_t2p_l766_b9767ceb6a_8
        value_19 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_19 = value_19._value if not value_19._state else value_19.get()
        value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_19, True)
        local_t2p_l767_4e0b331f2b_20 = value_20
        value_22 = local_t2p_l767_4e0b331f2b_20
        value_23 = "normalizeParams"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
        local_t2p_l768_78a200b398_25 = value_25
        value_27 = local_t2p_l767_4e0b331f2b_20
        value_28 = local_t2p_l768_78a200b398_25
        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
        local_t2p_l769_9461ad846f_29 = value_29
        value_31 = local_t2p_l769_9461ad846f_29
        value_32 = local_t2p_l767_4e0b331f2b_20
        value_33 = local_t2p_l768_78a200b398_25
        value_34 = local_t2p_l765_375e29e749_3
        value_35 = _Cell(value_34)
        value_36 = _Vector([value_35], 1)
        local_t2p_l770_844ab64cac_36 = _Cell(value_36)
        value_38 = local_t2p_l770_844ab64cac_36
        value_39 = value_38
        value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_39, True)
        value_41 = value_40
        value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_18, value_41, True)
        value_43 = local_t2p_l766_b9767ceb6a_8
        value_44 = value_43
        value_45 = _Cell(value_44)
        value_46 = _Vector([value_45], 1)
        local_t2p_l771_ef86241590_46 = _Cell(value_46)
        value_48 = local_t2p_l771_ef86241590_46
        value_49 = value_48
        value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_7, value_49, True)
        return value_50
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_51
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d4eafbe746 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d4eafbe746(state, local_t2p_l1071_f0f9021633_0, local_t2p_l1072_381d99d455_1, local_t2p_l1073_d3f4cd62d8_2, local_t2p_l1074_a84142884e_3, local_t2p_l1075_ffeb29e619_4, local_t2p_l1076_f52cbb6b74_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d4eafbe746"
    if not _by_value:
        local_t2p_l1074_a84142884e_3 = local_t2p_l1074_a84142884e_3._value if not local_t2p_l1074_a84142884e_3._state else local_t2p_l1074_a84142884e_3.get()
        local_t2p_l1075_ffeb29e619_4 = local_t2p_l1075_ffeb29e619_4._value if not local_t2p_l1075_ffeb29e619_4._state else local_t2p_l1075_ffeb29e619_4.get()
        local_t2p_l1076_f52cbb6b74_5 = local_t2p_l1076_f52cbb6b74_5._value if not local_t2p_l1076_f52cbb6b74_5._state else local_t2p_l1076_f52cbb6b74_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d4eafbe746, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d4eafbe746:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d4eafbe746 = True
    try:
        value_7 = local_t2p_l1074_a84142884e_3
        value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1077_62f6da52b6_8 = value_8
        value_10 = local_t2p_l1077_62f6da52b6_8
        value_11 = "nonoptional"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_10, "type", value_12, True)
        value_14 = local_t2p_l1077_62f6da52b6_8
        value_15 = local_t2p_l1075_ffeb29e619_4
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_14, "innerType", value_15, True)
        value_17 = local_t2p_l1077_62f6da52b6_8
        value_18 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_18 = value_18._value if not value_18._state else value_18.get()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_18, True)
        local_t2p_l1078_67d9741ce8_19 = value_19
        value_21 = local_t2p_l1078_67d9741ce8_19
        value_22 = "normalizeParams"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_21, value_23, True)
        local_t2p_l1079_9cc8432b89_24 = value_24
        value_26 = local_t2p_l1078_67d9741ce8_19
        value_27 = local_t2p_l1079_9cc8432b89_24
        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_27, True)
        local_t2p_l1080_1e6d6bb388_28 = value_28
        value_30 = local_t2p_l1080_1e6d6bb388_28
        value_31 = local_t2p_l1078_67d9741ce8_19
        value_32 = local_t2p_l1079_9cc8432b89_24
        value_33 = local_t2p_l1076_f52cbb6b74_5
        value_34 = _Cell(value_33)
        value_35 = _Vector([value_34], 1)
        local_t2p_l1081_3a73078b19_35 = _Cell(value_35)
        value_37 = local_t2p_l1081_3a73078b19_35
        value_38 = value_37
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_30, value_31, value_32, value_38, True)
        value_40 = value_39
        value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_17, value_40, True)
        value_42 = local_t2p_l1077_62f6da52b6_8
        value_43 = value_42
        value_44 = _Cell(value_43)
        value_45 = _Vector([value_44], 1)
        local_t2p_l1082_f5e6d694dc_45 = _Cell(value_45)
        value_47 = local_t2p_l1082_f5e6d694dc_45
        value_48 = value_47
        value_49 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_7, value_48, True)
        return value_49
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_50
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3c9bc81399 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3c9bc81399(state, local_t2p_l1136_47c7ec5d96_0, local_t2p_l1137_12b0df9f81_1, local_t2p_l1138_803c20f5a9_2, local_t2p_l1139_adc0719576_3, local_t2p_l1140_d1dba124eb_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3c9bc81399"
    if not _by_value:
        local_t2p_l1139_adc0719576_3 = local_t2p_l1139_adc0719576_3._value if not local_t2p_l1139_adc0719576_3._state else local_t2p_l1139_adc0719576_3.get()
        local_t2p_l1140_d1dba124eb_4 = local_t2p_l1140_d1dba124eb_4._value if not local_t2p_l1140_d1dba124eb_4._state else local_t2p_l1140_d1dba124eb_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3c9bc81399, unit_232313f05355, unit_73e301235121, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3c9bc81399:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3c9bc81399 = True
    try:
        value_6 = local_t2p_l1139_adc0719576_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1141_7fa8b14fcb_7 = value_7
        value_9 = local_t2p_l1141_7fa8b14fcb_7
        value_10 = "promise"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l1141_7fa8b14fcb_7
        value_14 = local_t2p_l1140_d1dba124eb_4
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "innerType", value_14, True)
        value_16 = local_t2p_l1141_7fa8b14fcb_7
        value_17 = value_16
        value_18 = _Cell(value_17)
        value_19 = _Vector([value_18], 1)
        local_t2p_l1142_1894439895_19 = _Cell(value_19)
        value_21 = local_t2p_l1142_1894439895_19
        value_22 = value_21
        value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_22, True)
        return value_23
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_24
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9a8b6897a8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9a8b6897a8(state, local_t2p_l1507_9728d5a870_0, local_t2p_l1508_b6b480bde9_1, local_t2p_l1509_b53483743d_2, local_t2p_l1510_6138a3bfe8_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9a8b6897a8"
    if not _by_value:
        local_t2p_l1507_9728d5a870_0 = local_t2p_l1507_9728d5a870_0._value if not local_t2p_l1507_9728d5a870_0._state else local_t2p_l1507_9728d5a870_0.get()
        local_t2p_l1508_b6b480bde9_1 = local_t2p_l1508_b6b480bde9_1._value if not local_t2p_l1508_b6b480bde9_1._state else local_t2p_l1508_b6b480bde9_1.get()
        local_t2p_l1510_6138a3bfe8_3 = local_t2p_l1510_6138a3bfe8_3._value if not local_t2p_l1510_6138a3bfe8_3._state else local_t2p_l1510_6138a3bfe8_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9a8b6897a8, unit_d83b3a878cfc
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9a8b6897a8:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_6 as unit_d83b3a878cfc
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9a8b6897a8 = True
    try:
        value_5 = local_t2p_l1510_6138a3bfe8_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1507_9728d5a870_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1508_b6b480bde9_1
        value_10 = _Cell(value_9)
        value_11 = unit_d83b3a878cfc.fn____npm_cache_packages_e149b34141797f1bdf_96e5eb4cfc(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_158e89fba1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_158e89fba1(state, local_t2p_l1626_4b7331ba58_0, local_t2p_l1627_840b758a66_1, local_t2p_l1628_92e2eb1007_2, local_t2p_l1629_225115dc4e_3, local_t2p_l1630_53c0918757_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_158e89fba1"
    if not _by_value:
        local_t2p_l1626_4b7331ba58_0 = local_t2p_l1626_4b7331ba58_0._value if not local_t2p_l1626_4b7331ba58_0._state else local_t2p_l1626_4b7331ba58_0.get()
        local_t2p_l1627_840b758a66_1 = local_t2p_l1627_840b758a66_1._value if not local_t2p_l1627_840b758a66_1._state else local_t2p_l1627_840b758a66_1.get()
        local_t2p_l1628_92e2eb1007_2 = local_t2p_l1628_92e2eb1007_2._value if not local_t2p_l1628_92e2eb1007_2._state else local_t2p_l1628_92e2eb1007_2.get()
        local_t2p_l1630_53c0918757_4 = local_t2p_l1630_53c0918757_4._value if not local_t2p_l1630_53c0918757_4._state else local_t2p_l1630_53c0918757_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_158e89fba1, unit_51fda80c043a, unit_ee3ad2c3b464
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_158e89fba1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_3 as unit_ee3ad2c3b464
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_158e89fba1 = True
    try:
        value_6 = local_t2p_l1626_4b7331ba58_0
        value_7 = local_t2p_l1630_53c0918757_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1627_840b758a66_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1628_92e2eb1007_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1630_53c0918757_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_ee3ad2c3b464.fn____npm_cache_packages_e149b34141797f1bdf_1a465fceb7(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bffc432d9b = False
def fn____npm_cache_packages_e149b34141797f1bdf_bffc432d9b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bffc432d9b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bffc432d9b, unit_73e301235121, unit_d58cc8437eec
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bffc432d9b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_1 as unit_d58cc8437eec
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bffc432d9b = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d58cc8437eec.fn____npm_cache_packages_e149b34141797f1bdf_7933f099c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_d58cc8437eec.fn____npm_cache_packages_e149b34141797f1bdf_7933f099c2, invoke, clone, state._function_code(unit_d58cc8437eec.fn____npm_cache_packages_e149b34141797f1bdf_7933f099c2), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:887", "_guid", 2.0, "function _guid(Class, params) {\n    return new Class({\n        type: \"string\",\n        format: \"guid\",\n        check: \"string_format\",\n        abort: false,\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e4ed1c328b = False
def fn____npm_cache_packages_e149b34141797f1bdf_e4ed1c328b(state, local_t2p_l1651_c6cff4643a_0, local_t2p_l1652_9702237bc9_1, local_t2p_l1653_8a65f493a7_2, local_t2p_l1654_2f434f69d8_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e4ed1c328b"
    if not _by_value:
        local_t2p_l1651_c6cff4643a_0 = local_t2p_l1651_c6cff4643a_0._value if not local_t2p_l1651_c6cff4643a_0._state else local_t2p_l1651_c6cff4643a_0.get()
        local_t2p_l1652_9702237bc9_1 = local_t2p_l1652_9702237bc9_1._value if not local_t2p_l1652_9702237bc9_1._state else local_t2p_l1652_9702237bc9_1.get()
        local_t2p_l1654_2f434f69d8_3 = local_t2p_l1654_2f434f69d8_3._value if not local_t2p_l1654_2f434f69d8_3._state else local_t2p_l1654_2f434f69d8_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4ed1c328b, unit_51fda80c043a, unit_7841458abb62
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4ed1c328b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_4 as unit_7841458abb62
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4ed1c328b = True
    try:
        value_5 = local_t2p_l1652_9702237bc9_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1654_2f434f69d8_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1651_c6cff4643a_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1654_2f434f69d8_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1654_2f434f69d8_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_7841458abb62.fn____npm_cache_packages_e149b34141797f1bdf_00188d5a39(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_aa7687746c = False
def fn____npm_cache_packages_e149b34141797f1bdf_aa7687746c(state, local_t2p_l1663_6fcafa651f_0, local_t2p_l1664_c9faccc141_1, local_t2p_l1665_b144d6a97b_2, local_t2p_l1666_30135c028e_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aa7687746c"
    if not _by_value:
        local_t2p_l1663_6fcafa651f_0 = local_t2p_l1663_6fcafa651f_0._value if not local_t2p_l1663_6fcafa651f_0._state else local_t2p_l1663_6fcafa651f_0.get()
        local_t2p_l1664_c9faccc141_1 = local_t2p_l1664_c9faccc141_1._value if not local_t2p_l1664_c9faccc141_1._state else local_t2p_l1664_c9faccc141_1.get()
        local_t2p_l1666_30135c028e_3 = local_t2p_l1666_30135c028e_3._value if not local_t2p_l1666_30135c028e_3._state else local_t2p_l1666_30135c028e_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa7687746c, unit_51fda80c043a, unit_d83b3a878cfc
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa7687746c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_6 as unit_d83b3a878cfc
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa7687746c = True
    try:
        value_5 = local_t2p_l1664_c9faccc141_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1666_30135c028e_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1663_6fcafa651f_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1666_30135c028e_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1666_30135c028e_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_d83b3a878cfc.fn____npm_cache_packages_e149b34141797f1bdf_be6e4fe443(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_aa6b128ba3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_aa6b128ba3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aa6b128ba3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa6b128ba3, unit_5f2b0be46afa, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa6b128ba3:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_7 as unit_5f2b0be46afa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa6b128ba3 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_83f45d87f3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_83f45d87f3, invoke, clone, state._function_code(unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_83f45d87f3), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:4031", "_ksuid", 2.0, "function _ksuid(Class, params) {\n    return new Class({\n        type: \"string\",\n        format: \"ksuid\",\n        check: \"string_format\",\n        abort: false,\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3e7ea11407 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3e7ea11407(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3e7ea11407"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e7ea11407, unit_73e301235121, unit_d58cc8437eec
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e7ea11407:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_1 as unit_d58cc8437eec
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e7ea11407 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d58cc8437eec.fn____npm_cache_packages_e149b34141797f1bdf_7dd42c476d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_d58cc8437eec.fn____npm_cache_packages_e149b34141797f1bdf_7dd42c476d, invoke, clone, state._function_code(unit_d58cc8437eec.fn____npm_cache_packages_e149b34141797f1bdf_7dd42c476d), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:5230", "_cidrv6", 2.0, "function _cidrv6(Class, params) {\n    return new Class({\n        type: \"string\",\n        format: \"cidrv6\",\n        check: \"string_format\",\n        abort: false,\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_03e24157ae = False
def fn____npm_cache_packages_e149b34141797f1bdf_03e24157ae(state, local_t2p_l1723_8c3b309948_0, local_t2p_l1724_6f8d172757_1, local_t2p_l1725_8f6917fb6b_2, local_t2p_l1726_00abcf0e1f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_03e24157ae"
    if not _by_value:
        local_t2p_l1723_8c3b309948_0 = local_t2p_l1723_8c3b309948_0._value if not local_t2p_l1723_8c3b309948_0._state else local_t2p_l1723_8c3b309948_0.get()
        local_t2p_l1724_6f8d172757_1 = local_t2p_l1724_6f8d172757_1._value if not local_t2p_l1724_6f8d172757_1._state else local_t2p_l1724_6f8d172757_1.get()
        local_t2p_l1726_00abcf0e1f_3 = local_t2p_l1726_00abcf0e1f_3._value if not local_t2p_l1726_00abcf0e1f_3._state else local_t2p_l1726_00abcf0e1f_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_03e24157ae, unit_51fda80c043a, unit_997d38d68e54
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_03e24157ae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_c as unit_997d38d68e54
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_03e24157ae = True
    try:
        value_5 = local_t2p_l1724_6f8d172757_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1726_00abcf0e1f_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1723_8c3b309948_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1726_00abcf0e1f_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1726_00abcf0e1f_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_14fdda112c(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_038eeff9d6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_038eeff9d6(state, local_t2p_l1739_18e2cbe73b_0, local_t2p_l1740_c799d710c8_1, local_t2p_l1741_52cb2ec999_2, local_t2p_l1742_86d2310fff_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_038eeff9d6"
    if not _by_value:
        local_t2p_l1739_18e2cbe73b_0 = local_t2p_l1739_18e2cbe73b_0._value if not local_t2p_l1739_18e2cbe73b_0._state else local_t2p_l1739_18e2cbe73b_0.get()
        local_t2p_l1740_c799d710c8_1 = local_t2p_l1740_c799d710c8_1._value if not local_t2p_l1740_c799d710c8_1._state else local_t2p_l1740_c799d710c8_1.get()
        local_t2p_l1742_86d2310fff_3 = local_t2p_l1742_86d2310fff_3._value if not local_t2p_l1742_86d2310fff_3._state else local_t2p_l1742_86d2310fff_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_038eeff9d6, unit_51fda80c043a, unit_cbf8e0083660
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_038eeff9d6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_e as unit_cbf8e0083660
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_038eeff9d6 = True
    try:
        value_5 = local_t2p_l1740_c799d710c8_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1742_86d2310fff_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1739_18e2cbe73b_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1742_86d2310fff_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1742_86d2310fff_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_cbf8e0083660.fn____npm_cache_packages_e149b34141797f1bdf_318dfd9eeb(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1a616c4fc1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1a616c4fc1(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1a616c4fc1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a616c4fc1, unit_73e301235121, unit_997d38d68e54
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a616c4fc1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_c as unit_997d38d68e54
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a616c4fc1 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_fe5edfb169(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_fe5edfb169, invoke, clone, state._function_code(unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_fe5edfb169), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:7815", "_isoDuration", 2.0, "function _isoDuration(Class, params) {\n    return new Class({\n        type: \"string\",\n        format: \"duration\",\n        check: \"string_format\",\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ff12b0a1af = False
def fn____npm_cache_packages_e149b34141797f1bdf_ff12b0a1af(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ff12b0a1af"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ff12b0a1af, unit_73e301235121, unit_d58cc8437eec
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ff12b0a1af:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_1 as unit_d58cc8437eec
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ff12b0a1af = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d58cc8437eec.fn____npm_cache_packages_e149b34141797f1bdf_0e28ab88db(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_d58cc8437eec.fn____npm_cache_packages_e149b34141797f1bdf_0e28ab88db, invoke, clone, state._function_code(unit_d58cc8437eec.fn____npm_cache_packages_e149b34141797f1bdf_0e28ab88db), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:8213", "_coercedNumber", 2.0, "function _coercedNumber(Class, params) {\n    return new Class(snapshotChecks({ type: \"number\", coerce: true, checks: [], ...util.normalizeParams(params) }));\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ef2acb50bd = False
def fn____npm_cache_packages_e149b34141797f1bdf_ef2acb50bd(state, local_t2p_l1835_90b486be38_0, local_t2p_l1836_728bf8f32b_1, local_t2p_l1837_6226aaa3da_2, local_t2p_l1838_93c4bf17fb_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ef2acb50bd"
    if not _by_value:
        local_t2p_l1835_90b486be38_0 = local_t2p_l1835_90b486be38_0._value if not local_t2p_l1835_90b486be38_0._state else local_t2p_l1835_90b486be38_0.get()
        local_t2p_l1836_728bf8f32b_1 = local_t2p_l1836_728bf8f32b_1._value if not local_t2p_l1836_728bf8f32b_1._state else local_t2p_l1836_728bf8f32b_1.get()
        local_t2p_l1838_93c4bf17fb_3 = local_t2p_l1838_93c4bf17fb_3._value if not local_t2p_l1838_93c4bf17fb_3._state else local_t2p_l1838_93c4bf17fb_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef2acb50bd, unit_51fda80c043a, unit_5f2b0be46afa
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef2acb50bd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_7 as unit_5f2b0be46afa
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef2acb50bd = True
    try:
        value_5 = local_t2p_l1836_728bf8f32b_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1838_93c4bf17fb_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1835_90b486be38_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1838_93c4bf17fb_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1838_93c4bf17fb_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_bb9c303add(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5c80469087 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5c80469087(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5c80469087"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c80469087, unit_73e301235121, unit_ee3ad2c3b464
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c80469087:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_3 as unit_ee3ad2c3b464
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c80469087 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_ee3ad2c3b464.fn____npm_cache_packages_e149b34141797f1bdf_005c92ca58(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_ee3ad2c3b464.fn____npm_cache_packages_e149b34141797f1bdf_005c92ca58, invoke, clone, state._function_code(unit_ee3ad2c3b464.fn____npm_cache_packages_e149b34141797f1bdf_005c92ca58), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:16175", "_startsWith", 2.0, "function _startsWith(prefix, params) {\n    return new checks.$ZodCheckStartsWith({\n        check: \"string_format\",\n        format: \"starts_with\",\n        ...util.normalizeParams(params),\n        prefix,\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ed7224c958 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ed7224c958(state, local_t2p_l1979_35e71cff7b_0, local_t2p_l1980_83959ea4b5_1, local_t2p_l1981_c0379a5fc1_2, local_t2p_l1982_6cf48d280e_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ed7224c958"
    if not _by_value:
        local_t2p_l1979_35e71cff7b_0 = local_t2p_l1979_35e71cff7b_0._value if not local_t2p_l1979_35e71cff7b_0._state else local_t2p_l1979_35e71cff7b_0.get()
        local_t2p_l1980_83959ea4b5_1 = local_t2p_l1980_83959ea4b5_1._value if not local_t2p_l1980_83959ea4b5_1._state else local_t2p_l1980_83959ea4b5_1.get()
        local_t2p_l1982_6cf48d280e_3 = local_t2p_l1982_6cf48d280e_3._value if not local_t2p_l1982_6cf48d280e_3._state else local_t2p_l1982_6cf48d280e_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed7224c958, unit_51fda80c043a, unit_c155941f91e8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed7224c958:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_8 as unit_c155941f91e8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed7224c958 = True
    try:
        value_5 = local_t2p_l1980_83959ea4b5_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1982_6cf48d280e_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1979_35e71cff7b_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1982_6cf48d280e_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1982_6cf48d280e_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1982_6cf48d280e_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_c155941f91e8.fn____npm_cache_packages_e149b34141797f1bdf_c4fb4717bb(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5212f192f5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5212f192f5(state, local_t2p_l1991_c8a5228dd7_0, local_t2p_l1992_067d0656f1_1, local_t2p_l1993_5c4acc44af_2, local_t2p_l1994_71b75ba5a0_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5212f192f5"
    if not _by_value:
        local_t2p_l1991_c8a5228dd7_0 = local_t2p_l1991_c8a5228dd7_0._value if not local_t2p_l1991_c8a5228dd7_0._state else local_t2p_l1991_c8a5228dd7_0.get()
        local_t2p_l1992_067d0656f1_1 = local_t2p_l1992_067d0656f1_1._value if not local_t2p_l1992_067d0656f1_1._state else local_t2p_l1992_067d0656f1_1.get()
        local_t2p_l1994_71b75ba5a0_3 = local_t2p_l1994_71b75ba5a0_3._value if not local_t2p_l1994_71b75ba5a0_3._state else local_t2p_l1994_71b75ba5a0_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5212f192f5, unit_51fda80c043a, unit_7841458abb62
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5212f192f5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_4 as unit_7841458abb62
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5212f192f5 = True
    try:
        value_5 = local_t2p_l1992_067d0656f1_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1994_71b75ba5a0_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1991_c8a5228dd7_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1994_71b75ba5a0_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1994_71b75ba5a0_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1994_71b75ba5a0_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_7841458abb62.fn____npm_cache_packages_e149b34141797f1bdf_81b1bd27d7(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7e955ac635 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7e955ac635(state, local_t2p_l2039_f8881fe749_0, local_t2p_l2040_d7a048bb7f_1, local_t2p_l2041_07167ea18e_2, local_t2p_l2042_9a17d679af_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7e955ac635"
    if not _by_value:
        local_t2p_l2039_f8881fe749_0 = local_t2p_l2039_f8881fe749_0._value if not local_t2p_l2039_f8881fe749_0._state else local_t2p_l2039_f8881fe749_0.get()
        local_t2p_l2040_d7a048bb7f_1 = local_t2p_l2040_d7a048bb7f_1._value if not local_t2p_l2040_d7a048bb7f_1._state else local_t2p_l2040_d7a048bb7f_1.get()
        local_t2p_l2042_9a17d679af_3 = local_t2p_l2042_9a17d679af_3._value if not local_t2p_l2042_9a17d679af_3._state else local_t2p_l2042_9a17d679af_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e955ac635, unit_51fda80c043a, unit_c5833279ab71
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e955ac635:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_2 as unit_c5833279ab71
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e955ac635 = True
    try:
        value_5 = local_t2p_l2040_d7a048bb7f_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2042_9a17d679af_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2039_f8881fe749_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2042_9a17d679af_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2042_9a17d679af_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_c5833279ab71.fn____npm_cache_packages_e149b34141797f1bdf_2dc4290c1f(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value
