# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_27d29eb045 = False
def fn____npm_cache_packages_e149b34141797f1bdf_27d29eb045(state, local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1, local_t2p_l46_1d7e83e9bb_2, local_t2p_l47_e24738c294_3, local_t2p_l48_6e13c3f6c3_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_27d29eb045"
    if not _by_value:
        local_t2p_l47_e24738c294_3 = local_t2p_l47_e24738c294_3._value if not local_t2p_l47_e24738c294_3._state else local_t2p_l47_e24738c294_3.get()
        local_t2p_l48_6e13c3f6c3_4 = local_t2p_l48_6e13c3f6c3_4._value if not local_t2p_l48_6e13c3f6c3_4._state else local_t2p_l48_6e13c3f6c3_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_27d29eb045, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_27d29eb045:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_27d29eb045 = True
    try:
        value_6 = local_t2p_l47_e24738c294_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l49_dfa465f779_7 = value_7
        value_9 = local_t2p_l49_dfa465f779_7
        value_10 = "string"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l49_dfa465f779_7
        value_14 = "guid"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "format", value_15, True)
        value_17 = local_t2p_l49_dfa465f779_7
        value_18 = "string_format"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "check", value_19, True)
        value_21 = local_t2p_l49_dfa465f779_7
        value_22 = False
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "abort", value_23, True)
        value_25 = local_t2p_l49_dfa465f779_7
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_26, True)
        local_t2p_l50_a93244f920_27 = value_27
        value_29 = local_t2p_l50_a93244f920_27
        value_30 = "normalizeParams"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l51_495981ac44_32 = value_32
        value_34 = local_t2p_l50_a93244f920_27
        value_35 = local_t2p_l51_495981ac44_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l52_4223434bf1_36 = value_36
        value_38 = local_t2p_l52_4223434bf1_36
        value_39 = local_t2p_l50_a93244f920_27
        value_40 = local_t2p_l51_495981ac44_32
        value_41 = local_t2p_l48_6e13c3f6c3_4
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l53_5fc9cb59f5_43 = _Cell(value_43)
        value_45 = local_t2p_l53_5fc9cb59f5_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_46, True)
        value_48 = value_47
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_25, value_48, True)
        value_50 = local_t2p_l49_dfa465f779_7
        value_51 = value_50
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l54_0591951947_53 = _Cell(value_53)
        value_55 = local_t2p_l54_0591951947_53
        value_56 = value_55
        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_56, True)
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7a250c0c04 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7a250c0c04(state, local_t2p_l165_e9f40e69ab_0, local_t2p_l166_17780fbaaa_1, local_t2p_l167_539316a31d_2, local_t2p_l168_b0cb593167_3, local_t2p_l169_cfb1510321_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7a250c0c04"
    if not _by_value:
        local_t2p_l168_b0cb593167_3 = local_t2p_l168_b0cb593167_3._value if not local_t2p_l168_b0cb593167_3._state else local_t2p_l168_b0cb593167_3.get()
        local_t2p_l169_cfb1510321_4 = local_t2p_l169_cfb1510321_4._value if not local_t2p_l169_cfb1510321_4._state else local_t2p_l169_cfb1510321_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7a250c0c04, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7a250c0c04:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7a250c0c04 = True
    try:
        value_6 = local_t2p_l168_b0cb593167_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l170_ee05324780_7 = value_7
        value_9 = local_t2p_l170_ee05324780_7
        value_10 = "string"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l170_ee05324780_7
        value_14 = "xid"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "format", value_15, True)
        value_17 = local_t2p_l170_ee05324780_7
        value_18 = "string_format"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "check", value_19, True)
        value_21 = local_t2p_l170_ee05324780_7
        value_22 = False
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "abort", value_23, True)
        value_25 = local_t2p_l170_ee05324780_7
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_26, True)
        local_t2p_l171_a234491217_27 = value_27
        value_29 = local_t2p_l171_a234491217_27
        value_30 = "normalizeParams"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l172_329f1406cf_32 = value_32
        value_34 = local_t2p_l171_a234491217_27
        value_35 = local_t2p_l172_329f1406cf_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l173_06567c6827_36 = value_36
        value_38 = local_t2p_l173_06567c6827_36
        value_39 = local_t2p_l171_a234491217_27
        value_40 = local_t2p_l172_329f1406cf_32
        value_41 = local_t2p_l169_cfb1510321_4
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l174_40543aba3e_43 = _Cell(value_43)
        value_45 = local_t2p_l174_40543aba3e_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_46, True)
        value_48 = value_47
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_25, value_48, True)
        value_50 = local_t2p_l170_ee05324780_7
        value_51 = value_50
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l175_9a4619eb6b_53 = _Cell(value_53)
        value_55 = local_t2p_l175_9a4619eb6b_53
        value_56 = value_55
        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_56, True)
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2b349bc4bf = False
def fn____npm_cache_packages_e149b34141797f1bdf_2b349bc4bf(state, local_t2p_l220_e44eb8cb0e_0, local_t2p_l221_d6c300ab65_1, local_t2p_l222_6f0d581dde_2, local_t2p_l223_5ab93ccfa9_3, local_t2p_l224_cf6aece5de_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2b349bc4bf"
    if not _by_value:
        local_t2p_l223_5ab93ccfa9_3 = local_t2p_l223_5ab93ccfa9_3._value if not local_t2p_l223_5ab93ccfa9_3._state else local_t2p_l223_5ab93ccfa9_3.get()
        local_t2p_l224_cf6aece5de_4 = local_t2p_l224_cf6aece5de_4._value if not local_t2p_l224_cf6aece5de_4._state else local_t2p_l224_cf6aece5de_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2b349bc4bf, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2b349bc4bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2b349bc4bf = True
    try:
        value_6 = local_t2p_l223_5ab93ccfa9_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l225_a8efe57cb0_7 = value_7
        value_9 = local_t2p_l225_a8efe57cb0_7
        value_10 = "string"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l225_a8efe57cb0_7
        value_14 = "cidrv4"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "format", value_15, True)
        value_17 = local_t2p_l225_a8efe57cb0_7
        value_18 = "string_format"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "check", value_19, True)
        value_21 = local_t2p_l225_a8efe57cb0_7
        value_22 = False
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "abort", value_23, True)
        value_25 = local_t2p_l225_a8efe57cb0_7
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_26, True)
        local_t2p_l226_6c9e9c148d_27 = value_27
        value_29 = local_t2p_l226_6c9e9c148d_27
        value_30 = "normalizeParams"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l227_2d4d13c241_32 = value_32
        value_34 = local_t2p_l226_6c9e9c148d_27
        value_35 = local_t2p_l227_2d4d13c241_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l228_6a7fb1bc94_36 = value_36
        value_38 = local_t2p_l228_6a7fb1bc94_36
        value_39 = local_t2p_l226_6c9e9c148d_27
        value_40 = local_t2p_l227_2d4d13c241_32
        value_41 = local_t2p_l224_cf6aece5de_4
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l229_5aaa784563_43 = _Cell(value_43)
        value_45 = local_t2p_l229_5aaa784563_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_46, True)
        value_48 = value_47
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_25, value_48, True)
        value_50 = local_t2p_l225_a8efe57cb0_7
        value_51 = value_50
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l230_8e22a7c75d_53 = _Cell(value_53)
        value_55 = local_t2p_l230_8e22a7c75d_53
        value_56 = value_55
        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_56, True)
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6c2d9a4d35 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6c2d9a4d35(state, local_t2p_l286_8dc26dbca8_0, local_t2p_l287_01dde00aec_1, local_t2p_l288_8122bdc4d3_2, local_t2p_l289_4cb4af9464_3, local_t2p_l290_3751000242_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6c2d9a4d35"
    if not _by_value:
        local_t2p_l289_4cb4af9464_3 = local_t2p_l289_4cb4af9464_3._value if not local_t2p_l289_4cb4af9464_3._state else local_t2p_l289_4cb4af9464_3.get()
        local_t2p_l290_3751000242_4 = local_t2p_l290_3751000242_4._value if not local_t2p_l290_3751000242_4._state else local_t2p_l290_3751000242_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c2d9a4d35, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c2d9a4d35:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c2d9a4d35 = True
    try:
        value_6 = local_t2p_l289_4cb4af9464_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l291_5809a249c8_7 = value_7
        value_9 = local_t2p_l291_5809a249c8_7
        value_10 = "string"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l291_5809a249c8_7
        value_14 = "iban"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "format", value_15, True)
        value_17 = local_t2p_l291_5809a249c8_7
        value_18 = "string_format"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "check", value_19, True)
        value_21 = local_t2p_l291_5809a249c8_7
        value_22 = False
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "abort", value_23, True)
        value_25 = local_t2p_l291_5809a249c8_7
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_26, True)
        local_t2p_l292_88a9b18506_27 = value_27
        value_29 = local_t2p_l292_88a9b18506_27
        value_30 = "normalizeParams"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l293_f687b2b006_32 = value_32
        value_34 = local_t2p_l292_88a9b18506_27
        value_35 = local_t2p_l293_f687b2b006_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l294_45012bf809_36 = value_36
        value_38 = local_t2p_l294_45012bf809_36
        value_39 = local_t2p_l292_88a9b18506_27
        value_40 = local_t2p_l293_f687b2b006_32
        value_41 = local_t2p_l290_3751000242_4
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l295_2000fa4f39_43 = _Cell(value_43)
        value_45 = local_t2p_l295_2000fa4f39_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_46, True)
        value_48 = value_47
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_25, value_48, True)
        value_50 = local_t2p_l291_5809a249c8_7
        value_51 = value_50
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l296_e9b6d1fa5b_53 = _Cell(value_53)
        value_55 = local_t2p_l296_e9b6d1fa5b_53
        value_56 = value_55
        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_56, True)
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d7c2b225b5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d7c2b225b5(state, local_t2p_l365_dc11485d25_0, local_t2p_l366_a68c10f84e_1, local_t2p_l367_14d9630820_2, local_t2p_l368_362cc58a57_3, local_t2p_l369_94f30f14f9_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d7c2b225b5"
    if not _by_value:
        local_t2p_l368_362cc58a57_3 = local_t2p_l368_362cc58a57_3._value if not local_t2p_l368_362cc58a57_3._state else local_t2p_l368_362cc58a57_3.get()
        local_t2p_l369_94f30f14f9_4 = local_t2p_l369_94f30f14f9_4._value if not local_t2p_l369_94f30f14f9_4._state else local_t2p_l369_94f30f14f9_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7c2b225b5, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5833279ab71, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7c2b225b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_2 as unit_c5833279ab71
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7c2b225b5 = True
    try:
        value_6 = local_t2p_l368_362cc58a57_3
        def value_7():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c5833279ab71.fn____npm_cache_packages_e149b34141797f1bdf_14a2c4ee51(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_7()
            return _Function(unit_c5833279ab71.fn____npm_cache_packages_e149b34141797f1bdf_14a2c4ee51, invoke, clone, state._function_code(unit_c5833279ab71.fn____npm_cache_packages_e149b34141797f1bdf_14a2c4ee51), (state, ))
        value_8 = value_7()
        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:171", "snapshotChecks", 1.0, "function snapshotChecks(def) {\n    if (def.checks)\n        def.checks = [...def.checks];\n    return def;\n}", True, True, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l370_2b87c65c33_11 = value_11
        value_13 = local_t2p_l370_2b87c65c33_11
        value_14 = "number"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "type", value_15, True)
        value_17 = local_t2p_l370_2b87c65c33_11
        value_18 = True
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "coerce", value_19, True)
        value_21 = local_t2p_l370_2b87c65c33_11
        value_22 = _Vector([], 0)
        local_t2p_l371_6ecd3c440e_22 = _Cell(value_22)
        value_24 = local_t2p_l371_6ecd3c440e_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_25, True)
        value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "checks", value_26, True)
        value_28 = local_t2p_l370_2b87c65c33_11
        value_29 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_29 = value_29._value if not value_29._state else value_29.get()
        value_30 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_29, True)
        local_t2p_l372_e9c71ca793_30 = value_30
        value_32 = local_t2p_l372_e9c71ca793_30
        value_33 = "normalizeParams"
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
        value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_32, value_34, True)
        local_t2p_l373_fd1ef3ff75_35 = value_35
        value_37 = local_t2p_l372_e9c71ca793_30
        value_38 = local_t2p_l373_fd1ef3ff75_35
        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_37, value_38, True)
        local_t2p_l374_9ec5c4477e_39 = value_39
        value_41 = local_t2p_l374_9ec5c4477e_39
        value_42 = local_t2p_l372_e9c71ca793_30
        value_43 = local_t2p_l373_fd1ef3ff75_35
        value_44 = local_t2p_l369_94f30f14f9_4
        value_45 = _Cell(value_44)
        value_46 = _Vector([value_45], 1)
        local_t2p_l375_d66d67585e_46 = _Cell(value_46)
        value_48 = local_t2p_l375_d66d67585e_46
        value_49 = value_48
        value_50 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_41, value_42, value_43, value_49, True)
        value_51 = value_50
        value_52 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_28, value_51, True)
        value_53 = local_t2p_l370_2b87c65c33_11
        value_54 = value_53
        value_55 = _Cell(value_54)
        value_56 = _Vector([value_55], 1)
        local_t2p_l376_fb16f85676_56 = _Cell(value_56)
        value_58 = local_t2p_l376_fb16f85676_56
        value_59 = value_58
        value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_59, "snapshotChecks", True, True)
        value_61 = _Cell(value_60)
        value_62 = _Vector([value_61], 1)
        local_t2p_l377_3c3776ac74_62 = _Cell(value_62)
        value_64 = local_t2p_l377_3c3776ac74_62
        value_65 = value_64
        value_66 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_65, True)
        return value_66
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_67
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_14999ee2f9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_14999ee2f9(state, local_t2p_l488_78b76163f2_0, local_t2p_l489_42336b02b8_1, local_t2p_l490_58e23165ad_2, local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_14999ee2f9"
    if not _by_value:
        local_t2p_l491_126243e8fb_3 = local_t2p_l491_126243e8fb_3._value if not local_t2p_l491_126243e8fb_3._state else local_t2p_l491_126243e8fb_3.get()
        local_t2p_l492_e3178678e3_4 = local_t2p_l492_e3178678e3_4._value if not local_t2p_l492_e3178678e3_4._state else local_t2p_l492_e3178678e3_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_14999ee2f9, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_14999ee2f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_14999ee2f9 = True
    try:
        value_6 = local_t2p_l491_126243e8fb_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l493_fa8f39ed4f_7 = value_7
        value_9 = local_t2p_l493_fa8f39ed4f_7
        value_10 = "bigint"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l493_fa8f39ed4f_7
        value_14 = "bigint_format"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "check", value_15, True)
        value_17 = local_t2p_l493_fa8f39ed4f_7
        value_18 = False
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "abort", value_19, True)
        value_21 = local_t2p_l493_fa8f39ed4f_7
        value_22 = "uint64"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "format", value_23, True)
        value_25 = local_t2p_l493_fa8f39ed4f_7
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_26, True)
        local_t2p_l494_ab787e6efb_27 = value_27
        value_29 = local_t2p_l494_ab787e6efb_27
        value_30 = "normalizeParams"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l495_67f356c5ec_32 = value_32
        value_34 = local_t2p_l494_ab787e6efb_27
        value_35 = local_t2p_l495_67f356c5ec_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l496_5b2a6fdfe1_36 = value_36
        value_38 = local_t2p_l496_5b2a6fdfe1_36
        value_39 = local_t2p_l494_ab787e6efb_27
        value_40 = local_t2p_l495_67f356c5ec_32
        value_41 = local_t2p_l492_e3178678e3_4
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l497_ae6655a79d_43 = _Cell(value_43)
        value_45 = local_t2p_l497_ae6655a79d_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_46, True)
        value_48 = value_47
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_25, value_48, True)
        value_50 = local_t2p_l493_fa8f39ed4f_7
        value_51 = value_50
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l498_469f77a78e_53 = _Cell(value_53)
        value_55 = local_t2p_l498_469f77a78e_53
        value_56 = value_55
        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_56, True)
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bb9c303add = False
def fn____npm_cache_packages_e149b34141797f1bdf_bb9c303add(state, local_t2p_l566_9f1d9cc683_0, local_t2p_l567_87123bd059_1, local_t2p_l568_4d938ee070_2, local_t2p_l569_e4066fede4_3, local_t2p_l570_031a6232cd_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bb9c303add"
    if not _by_value:
        local_t2p_l569_e4066fede4_3 = local_t2p_l569_e4066fede4_3._value if not local_t2p_l569_e4066fede4_3._state else local_t2p_l569_e4066fede4_3.get()
        local_t2p_l570_031a6232cd_4 = local_t2p_l570_031a6232cd_4._value if not local_t2p_l570_031a6232cd_4._state else local_t2p_l570_031a6232cd_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb9c303add, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb9c303add:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb9c303add = True
    try:
        value_6 = local_t2p_l569_e4066fede4_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l571_1d9b267f7c_7 = value_7
        value_9 = local_t2p_l571_1d9b267f7c_7
        value_10 = "date"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l571_1d9b267f7c_7
        value_14 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_14 = value_14._value if not value_14._state else value_14.get()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_14, True)
        local_t2p_l572_9c6a68fa26_15 = value_15
        value_17 = local_t2p_l572_9c6a68fa26_15
        value_18 = "normalizeParams"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_17, value_19, True)
        local_t2p_l573_faea95a5e7_20 = value_20
        value_22 = local_t2p_l572_9c6a68fa26_15
        value_23 = local_t2p_l573_faea95a5e7_20
        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_22, value_23, True)
        local_t2p_l574_0796ad2be3_24 = value_24
        value_26 = local_t2p_l574_0796ad2be3_24
        value_27 = local_t2p_l572_9c6a68fa26_15
        value_28 = local_t2p_l573_faea95a5e7_20
        value_29 = local_t2p_l570_031a6232cd_4
        value_30 = _Cell(value_29)
        value_31 = _Vector([value_30], 1)
        local_t2p_l575_47f4bb310b_31 = _Cell(value_31)
        value_33 = local_t2p_l575_47f4bb310b_31
        value_34 = value_33
        value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_26, value_27, value_28, value_34, True)
        value_36 = value_35
        value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_13, value_36, True)
        value_38 = local_t2p_l571_1d9b267f7c_7
        value_39 = value_38
        value_40 = _Cell(value_39)
        value_41 = _Vector([value_40], 1)
        local_t2p_l576_40d0b7954d_41 = _Cell(value_41)
        value_43 = local_t2p_l576_40d0b7954d_41
        value_44 = value_43
        value_45 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_44, True)
        return value_45
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_46
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3fe6e91146 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3fe6e91146(state, local_t2p_l610_8fcb7e5587_0, local_t2p_l611_023b6f0a0f_1, local_t2p_l612_762577214f_2, local_t2p_l613_d8b1291d46_3, local_t2p_l614_a15f3c9119_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3fe6e91146"
    if not _by_value:
        local_t2p_l613_d8b1291d46_3 = local_t2p_l613_d8b1291d46_3._value if not local_t2p_l613_d8b1291d46_3._state else local_t2p_l613_d8b1291d46_3.get()
        local_t2p_l614_a15f3c9119_4 = local_t2p_l614_a15f3c9119_4._value if not local_t2p_l614_a15f3c9119_4._state else local_t2p_l614_a15f3c9119_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3fe6e91146, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf0af30de88f, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3fe6e91146:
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3fe6e91146 = True
    try:
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_8c89678a12
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6, True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "$ZodCheckLessThan", True)
        value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l615_35d3ad9da5_9 = value_9
        value_11 = local_t2p_l615_35d3ad9da5_9
        value_12 = "less_than"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_11, "check", value_13, True)
        value_15 = local_t2p_l615_35d3ad9da5_9
        value_16 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_16 = value_16._value if not value_16._state else value_16.get()
        value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_16, True)
        local_t2p_l616_95e6760c10_17 = value_17
        value_19 = local_t2p_l616_95e6760c10_17
        value_20 = "normalizeParams"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_19, value_21, True)
        local_t2p_l617_d121c3d9aa_22 = value_22
        value_24 = local_t2p_l616_95e6760c10_17
        value_25 = local_t2p_l617_d121c3d9aa_22
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_25, True)
        local_t2p_l618_d76d2823e2_26 = value_26
        value_28 = local_t2p_l618_d76d2823e2_26
        value_29 = local_t2p_l616_95e6760c10_17
        value_30 = local_t2p_l617_d121c3d9aa_22
        value_31 = local_t2p_l614_a15f3c9119_4
        value_32 = _Cell(value_31)
        value_33 = _Vector([value_32], 1)
        local_t2p_l619_1075a75d17_33 = _Cell(value_33)
        value_35 = local_t2p_l619_1075a75d17_33
        value_36 = value_35
        value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_29, value_30, value_36, True)
        value_38 = value_37
        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_15, value_38, True)
        value_40 = local_t2p_l615_35d3ad9da5_9
        value_41 = local_t2p_l613_d8b1291d46_3
        value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_40, "value", value_41, True)
        value_43 = local_t2p_l615_35d3ad9da5_9
        value_44 = True
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_44,))
        value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_43, "inclusive", value_45, True)
        value_47 = local_t2p_l615_35d3ad9da5_9
        value_48 = value_47
        value_49 = _Cell(value_48)
        value_50 = _Vector([value_49], 1)
        local_t2p_l620_e3a4465859_50 = _Cell(value_50)
        value_52 = local_t2p_l620_e3a4465859_50
        value_53 = value_52
        value_54 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_8, value_53, True)
        return value_54
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_55
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a3dd231aec = False
def fn____npm_cache_packages_e149b34141797f1bdf_a3dd231aec(state, local_t2p_l858_b94bc366e1_0, local_t2p_l859_766004e18a_1, local_t2p_l860_be2c5d7a16_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a3dd231aec"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a3dd231aec, unit_73e301235121, unit_978244ecfe9e, unit_a47092e9b420, unit_ac2a4879f67a, unit_d58cc8437eec, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a3dd231aec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_5 as unit_a47092e9b420
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_1 as unit_d58cc8437eec
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a3dd231aec = True
    try:
        def value_4():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a47092e9b420.fn____npm_cache_packages_e149b34141797f1bdf_9b381d7dad(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_4()
            return _Function(unit_a47092e9b420.fn____npm_cache_packages_e149b34141797f1bdf_9b381d7dad, invoke, clone, state._function_code(unit_a47092e9b420.fn____npm_cache_packages_e149b34141797f1bdf_9b381d7dad), (state, ))
        value_5 = value_4()
        value_6 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:17302", "_overwrite", 1.0, "function _overwrite(tx) {\n    return new checks.$ZodCheckOverwrite({\n        check: \"overwrite\",\n        tx,\n    });\n}", True, True, value_5, True)
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        def value_8():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d58cc8437eec.fn____npm_cache_packages_e149b34141797f1bdf_19f938ebf3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_8()
            return _Function(unit_d58cc8437eec.fn____npm_cache_packages_e149b34141797f1bdf_19f938ebf3, invoke, clone, state._function_code(unit_d58cc8437eec.fn____npm_cache_packages_e149b34141797f1bdf_19f938ebf3), (state, ))
        value_9 = value_8()
        value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(input) => input.toUpperCase()", False, True, value_9, True)
        value_11 = _Cell(value_10)
        value_12 = _Vector([value_11], 1)
        local_t2p_l861_4b34706d3a_12 = _Cell(value_12)
        value_14 = local_t2p_l861_4b34706d3a_12
        value_15 = value_14
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_6, value_7, value_15, "_overwrite", True, True)
        return value_16
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2075ac22ab = False
def fn____npm_cache_packages_e149b34141797f1bdf_2075ac22ab(state, local_t2p_l1090_04032e6ced_0, local_t2p_l1091_b2f5ec971b_1, local_t2p_l1092_b1d9b8ff39_2, local_t2p_l1093_c475a4fb51_3, local_t2p_l1094_94c0690383_4, local_t2p_l1095_baf5403672_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2075ac22ab"
    if not _by_value:
        local_t2p_l1093_c475a4fb51_3 = local_t2p_l1093_c475a4fb51_3._value if not local_t2p_l1093_c475a4fb51_3._state else local_t2p_l1093_c475a4fb51_3.get()
        local_t2p_l1094_94c0690383_4 = local_t2p_l1094_94c0690383_4._value if not local_t2p_l1094_94c0690383_4._state else local_t2p_l1094_94c0690383_4.get()
        local_t2p_l1095_baf5403672_5 = local_t2p_l1095_baf5403672_5._value if not local_t2p_l1095_baf5403672_5._state else local_t2p_l1095_baf5403672_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2075ac22ab, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2075ac22ab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2075ac22ab = True
    try:
        value_7 = local_t2p_l1093_c475a4fb51_3
        value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1096_5d05e007d6_8 = value_8
        value_10 = local_t2p_l1096_5d05e007d6_8
        value_11 = "catch"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_10, "type", value_12, True)
        value_14 = local_t2p_l1096_5d05e007d6_8
        value_15 = local_t2p_l1094_94c0690383_4
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_14, "innerType", value_15, True)
        value_17 = local_t2p_l1096_5d05e007d6_8
        value_18 = local_t2p_l1095_baf5403672_5
        value_19 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_18, True)
        value_20 = value_19
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = "function"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_21, value_23, True)
        value_25 = value_24
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
        if value_27:
            value_29 = local_t2p_l1095_baf5403672_5
            value_28 = value_29
        else:
            value_30 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
            value_30 = value_30._value if not value_30._state else value_30.get()
            value_31 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_30, True)
            local_t2p_l1097_e0f447ecb2_31 = value_31
            value_33 = local_t2p_l1097_e0f447ecb2_31
            value_34 = "constantCatch"
            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
            value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_33, value_35, True)
            local_t2p_l1098_5d247c8d0c_36 = value_36
            value_38 = local_t2p_l1097_e0f447ecb2_31
            value_39 = local_t2p_l1098_5d247c8d0c_36
            value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_38, value_39, True)
            local_t2p_l1099_8ad209721c_40 = value_40
            value_42 = local_t2p_l1099_8ad209721c_40
            value_43 = local_t2p_l1097_e0f447ecb2_31
            value_44 = local_t2p_l1098_5d247c8d0c_36
            value_45 = local_t2p_l1095_baf5403672_5
            value_46 = _Cell(value_45)
            value_47 = _Vector([value_46], 1)
            local_t2p_l1100_f951e1fb31_47 = _Cell(value_47)
            value_49 = local_t2p_l1100_f951e1fb31_47
            value_50 = value_49
            value_51 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_42, value_43, value_44, value_50, True)
            value_52 = value_51
            value_28 = value_52
        value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "catchValue", value_28, True)
        value_54 = local_t2p_l1096_5d05e007d6_8
        value_55 = value_54
        value_56 = _Cell(value_55)
        value_57 = _Vector([value_56], 1)
        local_t2p_l1101_34f40f1705_57 = _Cell(value_57)
        value_59 = local_t2p_l1101_34f40f1705_57
        value_60 = value_59
        value_61 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_7, value_60, True)
        return value_61
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_62
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3c3069fee3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3c3069fee3(state, local_t2p_l1181_a60fc97425_0, local_t2p_l1182_251035fd7c_1, local_t2p_l1183_8fe28f77ba_2, local_t2p_l1184_b10d0301a2_3, local_t2p_l1185_7b73861719_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3c3069fee3"
    if not _by_value:
        local_t2p_l1184_b10d0301a2_3 = local_t2p_l1184_b10d0301a2_3._value if not local_t2p_l1184_b10d0301a2_3._state else local_t2p_l1184_b10d0301a2_3.get()
        local_t2p_l1185_7b73861719_4 = local_t2p_l1185_7b73861719_4._value if not local_t2p_l1185_7b73861719_4._state else local_t2p_l1185_7b73861719_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3c3069fee3, unit_232313f05355, unit_27fa1200fdb8, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf0af30de88f, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3c3069fee3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3c3069fee3 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ch", False, True)
        local_t2p_l1186_950a6d2e5f_6 = value_6
        value_8 = local_t2p_l1186_950a6d2e5f_6
        value_9 = state.global____npm_cache_packages_e149b34141797f1bdf_8c89678a12
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_9, True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "$ZodCheck", True)
        value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1187_2a81d63ded_12 = value_12
        value_14 = local_t2p_l1187_2a81d63ded_12
        value_15 = "custom"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_14, "check", value_16, True)
        value_18 = local_t2p_l1187_2a81d63ded_12
        value_19 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_19 = value_19._value if not value_19._state else value_19.get()
        value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_19, True)
        local_t2p_l1188_6e0034f751_20 = value_20
        value_22 = local_t2p_l1188_6e0034f751_20
        value_23 = "normalizeParams"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
        local_t2p_l1189_3bb59b895a_25 = value_25
        value_27 = local_t2p_l1188_6e0034f751_20
        value_28 = local_t2p_l1189_3bb59b895a_25
        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
        local_t2p_l1190_7168b3a1f4_29 = value_29
        value_31 = local_t2p_l1190_7168b3a1f4_29
        value_32 = local_t2p_l1188_6e0034f751_20
        value_33 = local_t2p_l1189_3bb59b895a_25
        value_34 = local_t2p_l1185_7b73861719_4
        value_35 = _Cell(value_34)
        value_36 = _Vector([value_35], 1)
        local_t2p_l1191_f17017950f_36 = _Cell(value_36)
        value_38 = local_t2p_l1191_f17017950f_36
        value_39 = value_38
        value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_39, True)
        value_41 = value_40
        value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_18, value_41, True)
        value_43 = local_t2p_l1187_2a81d63ded_12
        value_44 = value_43
        value_45 = _Cell(value_44)
        value_46 = _Vector([value_45], 1)
        local_t2p_l1192_c7aab0fa79_46 = _Cell(value_46)
        value_48 = local_t2p_l1192_c7aab0fa79_46
        value_49 = value_48
        value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_11, value_49, True)
        value_51 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_50, True)
        value_52 = local_t2p_l1186_950a6d2e5f_6
        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52, True)
        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_53, "_zod", True)
        local_t2p_l1193_dbd913d0dd_54 = value_54
        value_56 = "check"
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
        local_t2p_l1194_eb8a6869ea_57 = value_57
        value_59 = local_t2p_l1184_b10d0301a2_3
        local_t2p_l1195_3eea0226e0_59 = value_59
        value_61 = local_t2p_l1193_dbd913d0dd_54
        value_62 = local_t2p_l1194_eb8a6869ea_57
        value_63 = local_t2p_l1195_3eea0226e0_59
        value_64 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_61, value_62, value_63, True, True)
        value_65 = local_t2p_l1195_3eea0226e0_59
        value_66 = value_65
        value_67 = value_66
        value_68 = local_t2p_l1186_950a6d2e5f_6
        value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68, True)
        return value_69
        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_70
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_78151912c3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_78151912c3(state, local_t2p_l1210_f2562269ef_0, local_t2p_l1211_2004cbb1f3_1, local_t2p_l1212_1a9f128058_2, local_t2p_l1213_2ffbcadcdd_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_78151912c3"
    if not _by_value:
        local_t2p_l1213_2ffbcadcdd_3 = local_t2p_l1213_2ffbcadcdd_3._value if not local_t2p_l1213_2ffbcadcdd_3._state else local_t2p_l1213_2ffbcadcdd_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_78151912c3, unit_0cabd0e8d364, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf0af30de88f, unit_d79bc5f7d0bd, unit_f45ac231a06c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_78151912c3:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_0 as unit_0cabd0e8d364
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_d as unit_f45ac231a06c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_78151912c3 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ch", False, True)
        local_t2p_l1214_d0c12f42cc_5 = value_5
        value_7 = local_t2p_l1214_d0c12f42cc_5
        value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_8c89678a12
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_8, True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "$ZodCheck", True)
        value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1215_3a5ab4ce02_11 = value_11
        value_13 = local_t2p_l1215_3a5ab4ce02_11
        value_14 = "meta"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "check", value_15, True)
        value_17 = local_t2p_l1215_3a5ab4ce02_11
        value_18 = value_17
        value_19 = _Cell(value_18)
        value_20 = _Vector([value_19], 1)
        local_t2p_l1216_857f50a0c3_20 = _Cell(value_20)
        value_22 = local_t2p_l1216_857f50a0c3_20
        value_23 = value_22
        value_24 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_10, value_23, True)
        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_24, True)
        value_26 = local_t2p_l1214_d0c12f42cc_5
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26, True)
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "_zod", True)
        local_t2p_l1217_1b81d688bf_28 = value_28
        value_30 = "onattach"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        local_t2p_l1218_4fbac1cb27_31 = value_31
        value_33 = local_t2p_l1213_2ffbcadcdd_3
        value_34 = _Cell(value_33)
        def value_35(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_f45ac231a06c.fn____npm_cache_packages_e149b34141797f1bdf_9a3cd11254(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_36 = capture0._value if not capture0._state else capture0.get()
                value_37 = _storage._copy_e18b50ad06c684(value_36, True)
                value_38 = _Cell(value_37)
                return value_35(value_38)
            return _Function(unit_f45ac231a06c.fn____npm_cache_packages_e149b34141797f1bdf_9a3cd11254, invoke, clone, state._function_code(unit_f45ac231a06c.fn____npm_cache_packages_e149b34141797f1bdf_9a3cd11254), (state, capture0,))
        value_39 = value_35(value_34)
        value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(inst) => {\n            const existing = registries.globalRegistry.get(inst) ?? {};\n            registries.globalRegistry.add(inst, { ...existing, ...metadata });\n        }", False, True, value_39, True)
        value_41 = _Cell(value_40)
        value_42 = _Vector([value_41], 1)
        local_t2p_l1219_c8cb06d6da_42 = _Cell(value_42)
        value_44 = local_t2p_l1219_c8cb06d6da_42
        value_45 = value_44
        value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_45, True)
        local_t2p_l1220_2a7be5cfb2_46 = value_46
        value_48 = local_t2p_l1217_1b81d688bf_28
        value_49 = local_t2p_l1218_4fbac1cb27_31
        value_50 = local_t2p_l1220_2a7be5cfb2_46
        value_51 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_48, value_49, value_50, True, True)
        value_52 = local_t2p_l1220_2a7be5cfb2_46
        value_53 = value_52
        value_54 = value_53
        value_55 = local_t2p_l1214_d0c12f42cc_5
        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55, True)
        value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_56, "_zod", True)
        local_t2p_l1221_e72ebc42ad_57 = value_57
        value_59 = "check"
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
        local_t2p_l1222_94c6521933_60 = value_60
        def value_62():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_859c822810(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_62()
            return _Function(unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_859c822810, invoke, clone, state._function_code(unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_859c822810), (state, ))
        value_63 = value_62()
        value_64 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "() => { }", False, True, value_63, True)
        local_t2p_l1223_4ef665522d_64 = value_64
        value_66 = local_t2p_l1221_e72ebc42ad_57
        value_67 = local_t2p_l1222_94c6521933_60
        value_68 = local_t2p_l1223_4ef665522d_64
        value_69 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_66, value_67, value_68, True, True)
        value_70 = local_t2p_l1223_4ef665522d_64
        value_71 = value_70
        value_72 = value_71
        value_73 = local_t2p_l1214_d0c12f42cc_5
        value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73, True)
        return value_74
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_75
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_268096308e = False
def fn____npm_cache_packages_e149b34141797f1bdf_268096308e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_268096308e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_268096308e, unit_27fa1200fdb8, unit_c6a971e3d376, unit_cf0af30de88f, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_268096308e:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core import registries_6ce8e88ea1 as unit_c6a971e3d376
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_268096308e = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8c89678a12
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_43669fa668
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = _Cell(value_5)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_2, value_4, value_6, value_8], 4)
        local_t2p_l1302_fa0bc6be84_9 = _Cell(value_9)
        value_11 = local_t2p_l1302_fa0bc6be84_9
        return value_11
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_6d8dbf86d6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6d8dbf86d6"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l1304_72c49bd72d_1 = _Cell(value_1)
        value_3 = local_t2p_l1304_72c49bd72d_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ea97740fef = False
def fn____npm_cache_packages_e149b34141797f1bdf_ea97740fef(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ea97740fef"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ea97740fef, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ea97740fef:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ea97740fef = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_55ffe31859 = False
def fn____npm_cache_packages_e149b34141797f1bdf_55ffe31859(state, local_t2p_l1482_aa6db7a8dd_0, local_t2p_l1483_6c868bb847_1, local_t2p_l1484_3f2dd37de8_2, local_t2p_l1485_573a8904c7_3, local_t2p_l1486_be99b795f5_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_55ffe31859"
    if not _by_value:
        local_t2p_l1482_aa6db7a8dd_0 = local_t2p_l1482_aa6db7a8dd_0._value if not local_t2p_l1482_aa6db7a8dd_0._state else local_t2p_l1482_aa6db7a8dd_0.get()
        local_t2p_l1486_be99b795f5_4 = local_t2p_l1486_be99b795f5_4._value if not local_t2p_l1486_be99b795f5_4._state else local_t2p_l1486_be99b795f5_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_55ffe31859, unit_232313f05355, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c6a971e3d376, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_55ffe31859:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core import registries_6ce8e88ea1 as unit_c6a971e3d376
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_55ffe31859 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "existing", False, True)
        local_t2p_l1487_b1015d86fd_6 = value_6
        value_8 = local_t2p_l1487_b1015d86fd_6
        value_9 = state.global____npm_cache_packages_e149b34141797f1bdf_43669fa668
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_9, True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "globalRegistry", True)
        local_t2p_l1488_22110936e9_11 = value_11
        value_13 = local_t2p_l1488_22110936e9_11
        value_14 = "get"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_13, value_15, True)
        local_t2p_l1489_0387b22330_16 = value_16
        value_18 = local_t2p_l1488_22110936e9_11
        value_19 = local_t2p_l1489_0387b22330_16
        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_18, value_19, True)
        local_t2p_l1490_39ba8a5477_20 = value_20
        value_22 = local_t2p_l1490_39ba8a5477_20
        value_23 = local_t2p_l1488_22110936e9_11
        value_24 = local_t2p_l1489_0387b22330_16
        value_25 = local_t2p_l1486_be99b795f5_4
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_26], 1)
        local_t2p_l1491_dd7adf9f24_27 = _Cell(value_27)
        value_29 = local_t2p_l1491_dd7adf9f24_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_22, value_23, value_24, value_30, True)
        value_32 = value_31
        local_t2p_l1492_348720cefc_32 = value_32
        value_34 = local_t2p_l1492_348720cefc_32
        value_35 = value_34.tag
        value_36 = value_35 == 0
        value_37 = value_36
        if not value_36:
            value_38 = local_t2p_l1492_348720cefc_32
            value_39 = value_38.tag
            value_40 = value_39 == 1
            value_37 = value_40
        if value_37:
            value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l1493_3e03d262cd_42 = value_42
            value_44 = local_t2p_l1493_3e03d262cd_42
            value_45 = value_44
            value_41 = value_45
        else:
            value_46 = local_t2p_l1492_348720cefc_32
            value_41 = value_46
        value_47 = value_41
        value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_47, True)
        value_49 = state.global____npm_cache_packages_e149b34141797f1bdf_43669fa668
        value_49 = value_49._value if not value_49._state else value_49.get()
        value_50 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_49, True)
        value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_50, "globalRegistry", True)
        local_t2p_l1494_94e871ed7a_51 = value_51
        value_53 = local_t2p_l1494_94e871ed7a_51
        value_54 = "add"
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
        value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_53, value_55, True)
        local_t2p_l1495_4f1b626b35_56 = value_56
        value_58 = local_t2p_l1494_94e871ed7a_51
        value_59 = local_t2p_l1495_4f1b626b35_56
        value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_58, value_59, True)
        local_t2p_l1496_8947c97303_60 = value_60
        value_62 = local_t2p_l1496_8947c97303_60
        value_63 = local_t2p_l1494_94e871ed7a_51
        value_64 = local_t2p_l1495_4f1b626b35_56
        value_65 = local_t2p_l1486_be99b795f5_4
        value_66 = _Cell(value_65)
        value_67 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1497_9cb091352b_67 = value_67
        value_69 = local_t2p_l1497_9cb091352b_67
        value_70 = local_t2p_l1487_b1015d86fd_6
        value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70, True)
        value_72 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_69, value_71, True)
        value_73 = local_t2p_l1497_9cb091352b_67
        value_74 = local_t2p_l1482_aa6db7a8dd_0
        value_75 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_73, "description", value_74, True)
        value_76 = local_t2p_l1497_9cb091352b_67
        value_77 = value_76
        value_78 = _Cell(value_77)
        value_79 = _Vector([value_66, value_78], 2)
        local_t2p_l1498_b2674d39a4_79 = _Cell(value_79)
        value_81 = local_t2p_l1498_b2674d39a4_79
        value_82 = value_81
        value_83 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_62, value_63, value_64, value_82, True)
        value_84 = value_83
        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_85
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c92220a1a4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c92220a1a4(state, local_t2p_l1552_aea2c7e525_0, local_t2p_l1553_65593a3de1_1, local_t2p_l1554_cf2f9aaa97_2, local_t2p_l1555_c640b6518d_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c92220a1a4"
    if not _by_value:
        local_t2p_l1555_c640b6518d_3 = local_t2p_l1555_c640b6518d_3._value if not local_t2p_l1555_c640b6518d_3._state else local_t2p_l1555_c640b6518d_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c92220a1a4, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c92220a1a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c92220a1a4 = True
    try:
        value_5 = local_t2p_l1555_c640b6518d_3
        value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_5, True)
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = "string"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        if value_14:
            value_16 = local_t2p_l1555_c640b6518d_3
            local_t2p_l1556_7a531d00b9_16 = value_16
            value_18 = local_t2p_l1556_7a531d00b9_16
            value_19 = "toLowerCase"
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
            value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_18, value_20, True)
            local_t2p_l1557_d39b357e03_21 = value_21
            value_23 = local_t2p_l1556_7a531d00b9_16
            value_24 = local_t2p_l1557_d39b357e03_21
            value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_23, value_24, True)
            local_t2p_l1558_54aa10e485_25 = value_25
            value_27 = local_t2p_l1558_54aa10e485_25
            value_28 = local_t2p_l1556_7a531d00b9_16
            value_29 = local_t2p_l1557_d39b357e03_21
            value_30 = _Vector([], 0)
            local_t2p_l1559_4bd30f882e_30 = _Cell(value_30)
            value_32 = local_t2p_l1559_4bd30f882e_30
            value_33 = value_32
            value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_27, value_28, value_29, value_33, True)
            value_35 = value_34
            value_15 = value_35
        else:
            value_36 = local_t2p_l1555_c640b6518d_3
            value_15 = value_36
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_83f45d87f3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_83f45d87f3(state, local_t2p_l1691_5103abea50_0, local_t2p_l1692_eda90cdc6e_1, local_t2p_l1693_155f42afa1_2, local_t2p_l1694_652d4f0a7a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_83f45d87f3"
    if not _by_value:
        local_t2p_l1691_5103abea50_0 = local_t2p_l1691_5103abea50_0._value if not local_t2p_l1691_5103abea50_0._state else local_t2p_l1691_5103abea50_0.get()
        local_t2p_l1692_eda90cdc6e_1 = local_t2p_l1692_eda90cdc6e_1._value if not local_t2p_l1692_eda90cdc6e_1._state else local_t2p_l1692_eda90cdc6e_1.get()
        local_t2p_l1694_652d4f0a7a_3 = local_t2p_l1694_652d4f0a7a_3._value if not local_t2p_l1694_652d4f0a7a_3._state else local_t2p_l1694_652d4f0a7a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_83f45d87f3, unit_51fda80c043a, unit_c155941f91e8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_83f45d87f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_8 as unit_c155941f91e8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_83f45d87f3 = True
    try:
        value_5 = local_t2p_l1692_eda90cdc6e_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1694_652d4f0a7a_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1691_5103abea50_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1694_652d4f0a7a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1694_652d4f0a7a_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_c155941f91e8.fn____npm_cache_packages_e149b34141797f1bdf_f5acfa1f21(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7606f76b79 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7606f76b79(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7606f76b79"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7606f76b79, unit_73e301235121, unit_997d38d68e54
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7606f76b79:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_c as unit_997d38d68e54
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7606f76b79 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_91151733af(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_91151733af, invoke, clone, state._function_code(unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_91151733af), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:11149", "_null", 2.0, "function _null(Class, params) {\n    return new Class({\n        type: \"null\",\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_69b23d7b47 = False
def fn____npm_cache_packages_e149b34141797f1bdf_69b23d7b47(state, local_t2p_l1851_a3abf82a2e_0, local_t2p_l1852_16a853ecf2_1, local_t2p_l1853_8f5ffdd6e7_2, local_t2p_l1854_9627dafb4c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_69b23d7b47"
    if not _by_value:
        local_t2p_l1851_a3abf82a2e_0 = local_t2p_l1851_a3abf82a2e_0._value if not local_t2p_l1851_a3abf82a2e_0._state else local_t2p_l1851_a3abf82a2e_0.get()
        local_t2p_l1852_16a853ecf2_1 = local_t2p_l1852_16a853ecf2_1._value if not local_t2p_l1852_16a853ecf2_1._state else local_t2p_l1852_16a853ecf2_1.get()
        local_t2p_l1854_9627dafb4c_3 = local_t2p_l1854_9627dafb4c_3._value if not local_t2p_l1854_9627dafb4c_3._state else local_t2p_l1854_9627dafb4c_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_69b23d7b47, unit_51fda80c043a, unit_c5833279ab71
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_69b23d7b47:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_2 as unit_c5833279ab71
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_69b23d7b47 = True
    try:
        value_5 = local_t2p_l1852_16a853ecf2_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1854_9627dafb4c_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1851_a3abf82a2e_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1854_9627dafb4c_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_c5833279ab71.fn____npm_cache_packages_e149b34141797f1bdf_0a531a7d0c(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_db59747b22 = False
def fn____npm_cache_packages_e149b34141797f1bdf_db59747b22(state, local_t2p_l1859_4515f94886_0, local_t2p_l1860_88df748d5e_1, local_t2p_l1861_7f3083a11d_2, local_t2p_l1862_6ea945241b_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_db59747b22"
    if not _by_value:
        local_t2p_l1859_4515f94886_0 = local_t2p_l1859_4515f94886_0._value if not local_t2p_l1859_4515f94886_0._state else local_t2p_l1859_4515f94886_0.get()
        local_t2p_l1860_88df748d5e_1 = local_t2p_l1860_88df748d5e_1._value if not local_t2p_l1860_88df748d5e_1._state else local_t2p_l1860_88df748d5e_1.get()
        local_t2p_l1862_6ea945241b_3 = local_t2p_l1862_6ea945241b_3._value if not local_t2p_l1862_6ea945241b_3._state else local_t2p_l1862_6ea945241b_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_db59747b22, unit_51fda80c043a, unit_c155941f91e8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_db59747b22:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_8 as unit_c155941f91e8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_db59747b22 = True
    try:
        value_5 = local_t2p_l1860_88df748d5e_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1862_6ea945241b_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1859_4515f94886_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1862_6ea945241b_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_c155941f91e8.fn____npm_cache_packages_e149b34141797f1bdf_521a0557d5(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6ab1e94687 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6ab1e94687(state, local_t2p_l1867_e9ac9d80de_0, local_t2p_l1868_f25c87dba6_1, local_t2p_l1869_cfd063d77a_2, local_t2p_l1870_dd6130e573_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6ab1e94687"
    if not _by_value:
        local_t2p_l1867_e9ac9d80de_0 = local_t2p_l1867_e9ac9d80de_0._value if not local_t2p_l1867_e9ac9d80de_0._state else local_t2p_l1867_e9ac9d80de_0.get()
        local_t2p_l1868_f25c87dba6_1 = local_t2p_l1868_f25c87dba6_1._value if not local_t2p_l1868_f25c87dba6_1._state else local_t2p_l1868_f25c87dba6_1.get()
        local_t2p_l1870_dd6130e573_3 = local_t2p_l1870_dd6130e573_3._value if not local_t2p_l1870_dd6130e573_3._state else local_t2p_l1870_dd6130e573_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6ab1e94687, unit_51fda80c043a, unit_c28a3c58d23a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6ab1e94687:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_a as unit_c28a3c58d23a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6ab1e94687 = True
    try:
        value_5 = local_t2p_l1868_f25c87dba6_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1870_dd6130e573_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1867_e9ac9d80de_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1870_dd6130e573_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1870_dd6130e573_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_c28a3c58d23a.fn____npm_cache_packages_e149b34141797f1bdf_115f858ea8(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d0a4abc78c = False
def fn____npm_cache_packages_e149b34141797f1bdf_d0a4abc78c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d0a4abc78c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d0a4abc78c, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d0a4abc78c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d0a4abc78c = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_6ab1e94687(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_6ab1e94687, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_6ab1e94687), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:14013", "_maxSize", 2.0, "function _maxSize(maximum, params) {\n    return new checks.$ZodCheckMaxSize({\n        check: \"max_size\",\n        ...util.normalizeParams(params),\n        maximum,\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f81d6dc011 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f81d6dc011(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f81d6dc011"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f81d6dc011, unit_73e301235121, unit_997d38d68e54
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f81d6dc011:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_c as unit_997d38d68e54
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f81d6dc011 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_a57c128785(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_a57c128785, invoke, clone, state._function_code(unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_a57c128785), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:14421", "_size", 2.0, "function _size(size, params) {\n    return new checks.$ZodCheckSizeEquals({\n        check: \"size_equals\",\n        ...util.normalizeParams(params),\n        size,\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4585c0e450 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4585c0e450(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4585c0e450"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4585c0e450, unit_0cabd0e8d364, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4585c0e450:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_0 as unit_0cabd0e8d364
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4585c0e450 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_58c764b6c4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_58c764b6c4, invoke, clone, state._function_code(unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_58c764b6c4), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:14851", "_minLength", 2.0, "function _minLength(minimum, params) {\n    return new checks.$ZodCheckMinLength({\n        check: \"min_length\",\n        ...util.normalizeParams(params),\n        minimum,\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4526ba6d0c = False
def fn____npm_cache_packages_e149b34141797f1bdf_4526ba6d0c(state, local_t2p_l1895_7046e2934f_0, local_t2p_l1896_d8e19aa529_1, local_t2p_l1897_b3d2fb176d_2, local_t2p_l1898_567562dcd4_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4526ba6d0c"
    if not _by_value:
        local_t2p_l1895_7046e2934f_0 = local_t2p_l1895_7046e2934f_0._value if not local_t2p_l1895_7046e2934f_0._state else local_t2p_l1895_7046e2934f_0.get()
        local_t2p_l1896_d8e19aa529_1 = local_t2p_l1896_d8e19aa529_1._value if not local_t2p_l1896_d8e19aa529_1._state else local_t2p_l1896_d8e19aa529_1.get()
        local_t2p_l1898_567562dcd4_3 = local_t2p_l1898_567562dcd4_3._value if not local_t2p_l1898_567562dcd4_3._state else local_t2p_l1898_567562dcd4_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4526ba6d0c, unit_51fda80c043a, unit_f45ac231a06c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4526ba6d0c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_d as unit_f45ac231a06c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4526ba6d0c = True
    try:
        value_5 = local_t2p_l1896_d8e19aa529_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1898_567562dcd4_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1895_7046e2934f_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1898_567562dcd4_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_f45ac231a06c.fn____npm_cache_packages_e149b34141797f1bdf_7f7d268a0b(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1a887c953d = False
def fn____npm_cache_packages_e149b34141797f1bdf_1a887c953d(state, local_t2p_l1919_245eb2d1b6_0, local_t2p_l1920_54b69cf605_1, local_t2p_l1921_250bb7ad7b_2, local_t2p_l1922_623a4edd21_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1a887c953d"
    if not _by_value:
        local_t2p_l1919_245eb2d1b6_0 = local_t2p_l1919_245eb2d1b6_0._value if not local_t2p_l1919_245eb2d1b6_0._state else local_t2p_l1919_245eb2d1b6_0.get()
        local_t2p_l1920_54b69cf605_1 = local_t2p_l1920_54b69cf605_1._value if not local_t2p_l1920_54b69cf605_1._state else local_t2p_l1920_54b69cf605_1.get()
        local_t2p_l1922_623a4edd21_3 = local_t2p_l1922_623a4edd21_3._value if not local_t2p_l1922_623a4edd21_3._state else local_t2p_l1922_623a4edd21_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a887c953d, unit_51fda80c043a, unit_d970826ea183
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a887c953d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_9 as unit_d970826ea183
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a887c953d = True
    try:
        value_5 = local_t2p_l1920_54b69cf605_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1922_623a4edd21_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1919_245eb2d1b6_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1922_623a4edd21_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1922_623a4edd21_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_6c599a8c13(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7cd712ac60 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7cd712ac60(state, local_t2p_l1931_a8be34675c_0, local_t2p_l1932_807f741944_1, local_t2p_l1933_0e7d03d5a6_2, local_t2p_l1934_a5aa7af499_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7cd712ac60"
    if not _by_value:
        local_t2p_l1931_a8be34675c_0 = local_t2p_l1931_a8be34675c_0._value if not local_t2p_l1931_a8be34675c_0._state else local_t2p_l1931_a8be34675c_0.get()
        local_t2p_l1932_807f741944_1 = local_t2p_l1932_807f741944_1._value if not local_t2p_l1932_807f741944_1._state else local_t2p_l1932_807f741944_1.get()
        local_t2p_l1934_a5aa7af499_3 = local_t2p_l1934_a5aa7af499_3._value if not local_t2p_l1934_a5aa7af499_3._state else local_t2p_l1934_a5aa7af499_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7cd712ac60, unit_c155941f91e8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7cd712ac60:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_8 as unit_c155941f91e8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7cd712ac60 = True
    try:
        value_5 = local_t2p_l1932_807f741944_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1934_a5aa7af499_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1931_a8be34675c_0
        value_10 = _Cell(value_9)
        value_11 = unit_c155941f91e8.fn____npm_cache_packages_e149b34141797f1bdf_383eab36a5(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ddb48b39f6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ddb48b39f6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ddb48b39f6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ddb48b39f6, unit_135e0e8c269b, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ddb48b39f6:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_b as unit_135e0e8c269b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ddb48b39f6 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_135e0e8c269b.fn____npm_cache_packages_e149b34141797f1bdf_e06f731230(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_135e0e8c269b.fn____npm_cache_packages_e149b34141797f1bdf_e06f731230, invoke, clone, state._function_code(unit_135e0e8c269b.fn____npm_cache_packages_e149b34141797f1bdf_e06f731230), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:20280", "_enum", 3.0, "function _enum(Class, values, params) {\n    const entries = Array.isArray(values) ? Object.fromEntries(values.map((v) => [v, v])) : values;\n    // if (Array.isArray(values)) {\n    //   for (const value of values) {\n    //     entries[value] = value;\n    //   }\n    // } else {\n    //   Object.assign(entries, values);\n    // }\n    // const entries: util.EnumLike = {};\n    // for (const val of values) {\n    //   entries[val] = val;\n    // }\n    return new Class({\n        type: \"enum\",\n        entries,\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a5c44ca02e = False
def fn____npm_cache_packages_e149b34141797f1bdf_a5c44ca02e(state, local_t2p_l2003_7af383778a_0, local_t2p_l2004_c38ca3cb0f_1, local_t2p_l2005_5e6587bdf0_2, local_t2p_l2006_4eeafad773_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a5c44ca02e"
    if not _by_value:
        local_t2p_l2003_7af383778a_0 = local_t2p_l2003_7af383778a_0._value if not local_t2p_l2003_7af383778a_0._state else local_t2p_l2003_7af383778a_0.get()
        local_t2p_l2004_c38ca3cb0f_1 = local_t2p_l2004_c38ca3cb0f_1._value if not local_t2p_l2004_c38ca3cb0f_1._state else local_t2p_l2004_c38ca3cb0f_1.get()
        local_t2p_l2006_4eeafad773_3 = local_t2p_l2006_4eeafad773_3._value if not local_t2p_l2006_4eeafad773_3._state else local_t2p_l2006_4eeafad773_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5c44ca02e, unit_51fda80c043a, unit_997d38d68e54
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5c44ca02e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_c as unit_997d38d68e54
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5c44ca02e = True
    try:
        value_5 = local_t2p_l2004_c38ca3cb0f_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2006_4eeafad773_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2003_7af383778a_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2006_4eeafad773_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2006_4eeafad773_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_7b70440eb1(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_21706970ac = False
def fn____npm_cache_packages_e149b34141797f1bdf_21706970ac(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_21706970ac"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_21706970ac, unit_73e301235121, unit_d970826ea183
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_21706970ac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_9 as unit_d970826ea183
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_21706970ac = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_7201a627be(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_7201a627be, invoke, clone, state._function_code(unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_7201a627be), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:22958", "_pipe", 3.0, "function _pipe(Class, in_, out) {\n    return new Class({\n        type: \"pipe\",\n        in: in_,\n        out,\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_79fd783bc5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_79fd783bc5(state, local_t2p_l2051_e7ca4a2013_0, local_t2p_l2052_3fc2f58468_1, local_t2p_l2053_417bc2a860_2, local_t2p_l2054_6957ba8b43_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_79fd783bc5"
    if not _by_value:
        local_t2p_l2051_e7ca4a2013_0 = local_t2p_l2051_e7ca4a2013_0._value if not local_t2p_l2051_e7ca4a2013_0._state else local_t2p_l2051_e7ca4a2013_0.get()
        local_t2p_l2052_3fc2f58468_1 = local_t2p_l2052_3fc2f58468_1._value if not local_t2p_l2052_3fc2f58468_1._state else local_t2p_l2052_3fc2f58468_1.get()
        local_t2p_l2054_6957ba8b43_3 = local_t2p_l2054_6957ba8b43_3._value if not local_t2p_l2054_6957ba8b43_3._state else local_t2p_l2054_6957ba8b43_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_79fd783bc5, unit_51fda80c043a, unit_c5833279ab71
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_79fd783bc5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_2 as unit_c5833279ab71
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_79fd783bc5 = True
    try:
        value_5 = local_t2p_l2052_3fc2f58468_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2054_6957ba8b43_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2051_e7ca4a2013_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2054_6957ba8b43_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2054_6957ba8b43_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2054_6957ba8b43_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_c5833279ab71.fn____npm_cache_packages_e149b34141797f1bdf_a873a436d7(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e93d5e3447 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e93d5e3447(state, local_t2p_l2067_d8eca857ac_0, local_t2p_l2068_5377bab668_1, local_t2p_l2069_8a3b829e20_2, local_t2p_l2070_dfad6d69bb_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e93d5e3447"
    if not _by_value:
        local_t2p_l2067_d8eca857ac_0 = local_t2p_l2067_d8eca857ac_0._value if not local_t2p_l2067_d8eca857ac_0._state else local_t2p_l2067_d8eca857ac_0.get()
        local_t2p_l2068_5377bab668_1 = local_t2p_l2068_5377bab668_1._value if not local_t2p_l2068_5377bab668_1._state else local_t2p_l2068_5377bab668_1.get()
        local_t2p_l2070_dfad6d69bb_3 = local_t2p_l2070_dfad6d69bb_3._value if not local_t2p_l2070_dfad6d69bb_3._state else local_t2p_l2070_dfad6d69bb_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e93d5e3447, unit_51fda80c043a, unit_d83b3a878cfc
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e93d5e3447:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_6 as unit_d83b3a878cfc
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e93d5e3447 = True
    try:
        value_5 = local_t2p_l2068_5377bab668_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2070_dfad6d69bb_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2067_d8eca857ac_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2070_dfad6d69bb_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2070_dfad6d69bb_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_d83b3a878cfc.fn____npm_cache_packages_e149b34141797f1bdf_a062f6f7e1(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ce0da22730 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ce0da22730(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ce0da22730"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ce0da22730, unit_d58cc8437eec
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ce0da22730:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_1 as unit_d58cc8437eec
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ce0da22730 = True
    try:
        value_1 = unit_d58cc8437eec.fn____npm_cache_packages_e149b34141797f1bdf_bdad88421d(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
