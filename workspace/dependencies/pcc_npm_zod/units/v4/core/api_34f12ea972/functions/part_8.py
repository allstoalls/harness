# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_5151389e27 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5151389e27(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, local_t2p_l23_70c7383ef8_2, local_t2p_l24_80c640f929_3, local_t2p_l25_e68f9c066f_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5151389e27"
    if not _by_value:
        local_t2p_l24_80c640f929_3 = local_t2p_l24_80c640f929_3._value if not local_t2p_l24_80c640f929_3._state else local_t2p_l24_80c640f929_3.get()
        local_t2p_l25_e68f9c066f_4 = local_t2p_l25_e68f9c066f_4._value if not local_t2p_l25_e68f9c066f_4._state else local_t2p_l25_e68f9c066f_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5151389e27, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5833279ab71, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5151389e27:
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5151389e27 = True
    try:
        value_6 = local_t2p_l24_80c640f929_3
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
        local_t2p_l26_3953cfda15_11 = value_11
        value_13 = local_t2p_l26_3953cfda15_11
        value_14 = "string"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "type", value_15, True)
        value_17 = local_t2p_l26_3953cfda15_11
        value_18 = True
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "coerce", value_19, True)
        value_21 = local_t2p_l26_3953cfda15_11
        value_22 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_22 = value_22._value if not value_22._state else value_22.get()
        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_22, True)
        local_t2p_l27_bbe1d21ecf_23 = value_23
        value_25 = local_t2p_l27_bbe1d21ecf_23
        value_26 = "normalizeParams"
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_25, value_27, True)
        local_t2p_l28_fa5f01525c_28 = value_28
        value_30 = local_t2p_l27_bbe1d21ecf_23
        value_31 = local_t2p_l28_fa5f01525c_28
        value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_30, value_31, True)
        local_t2p_l29_4c5d1997b2_32 = value_32
        value_34 = local_t2p_l29_4c5d1997b2_32
        value_35 = local_t2p_l27_bbe1d21ecf_23
        value_36 = local_t2p_l28_fa5f01525c_28
        value_37 = local_t2p_l25_e68f9c066f_4
        value_38 = _Cell(value_37)
        value_39 = _Vector([value_38], 1)
        local_t2p_l30_f4b3324412_39 = _Cell(value_39)
        value_41 = local_t2p_l30_f4b3324412_39
        value_42 = value_41
        value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_34, value_35, value_36, value_42, True)
        value_44 = value_43
        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_21, value_44, True)
        value_46 = local_t2p_l26_3953cfda15_11
        value_47 = value_46
        value_48 = _Cell(value_47)
        value_49 = _Vector([value_48], 1)
        local_t2p_l31_c45a39a612_49 = _Cell(value_49)
        value_51 = local_t2p_l31_c45a39a612_49
        value_52 = value_51
        value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_52, "snapshotChecks", True, True)
        value_54 = _Cell(value_53)
        value_55 = _Vector([value_54], 1)
        local_t2p_l32_adacdc6612_55 = _Cell(value_55)
        value_57 = local_t2p_l32_adacdc6612_55
        value_58 = value_57
        value_59 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_58, True)
        return value_59
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_60
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f8bef4c2bd = False
def fn____npm_cache_packages_e149b34141797f1bdf_f8bef4c2bd(state, local_t2p_l55_88de113ff7_0, local_t2p_l56_3eec12e389_1, local_t2p_l57_b6d032597d_2, local_t2p_l58_6c79e4146d_3, local_t2p_l59_1390630493_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f8bef4c2bd"
    if not _by_value:
        local_t2p_l58_6c79e4146d_3 = local_t2p_l58_6c79e4146d_3._value if not local_t2p_l58_6c79e4146d_3._state else local_t2p_l58_6c79e4146d_3.get()
        local_t2p_l59_1390630493_4 = local_t2p_l59_1390630493_4._value if not local_t2p_l59_1390630493_4._state else local_t2p_l59_1390630493_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f8bef4c2bd, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f8bef4c2bd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f8bef4c2bd = True
    try:
        value_6 = local_t2p_l58_6c79e4146d_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l60_9f8a8b22eb_7 = value_7
        value_9 = local_t2p_l60_9f8a8b22eb_7
        value_10 = "string"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l60_9f8a8b22eb_7
        value_14 = "uuid"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "format", value_15, True)
        value_17 = local_t2p_l60_9f8a8b22eb_7
        value_18 = "string_format"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "check", value_19, True)
        value_21 = local_t2p_l60_9f8a8b22eb_7
        value_22 = False
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "abort", value_23, True)
        value_25 = local_t2p_l60_9f8a8b22eb_7
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_26, True)
        local_t2p_l61_2f58a2b6a6_27 = value_27
        value_29 = local_t2p_l61_2f58a2b6a6_27
        value_30 = "normalizeParams"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l62_b3013a9588_32 = value_32
        value_34 = local_t2p_l61_2f58a2b6a6_27
        value_35 = local_t2p_l62_b3013a9588_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l63_db453540ac_36 = value_36
        value_38 = local_t2p_l63_db453540ac_36
        value_39 = local_t2p_l61_2f58a2b6a6_27
        value_40 = local_t2p_l62_b3013a9588_32
        value_41 = local_t2p_l59_1390630493_4
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l64_adcd6ff785_43 = _Cell(value_43)
        value_45 = local_t2p_l64_adcd6ff785_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_46, True)
        value_48 = value_47
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_25, value_48, True)
        value_50 = local_t2p_l60_9f8a8b22eb_7
        value_51 = value_50
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l65_f9c133897b_53 = _Cell(value_53)
        value_55 = local_t2p_l65_f9c133897b_53
        value_56 = value_55
        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_56, True)
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d2ee06dbfd = False
def fn____npm_cache_packages_e149b34141797f1bdf_d2ee06dbfd(state, local_t2p_l154_d6377fcd0c_0, local_t2p_l155_a896252f35_1, local_t2p_l156_cfe87aebb9_2, local_t2p_l157_50fb04dc1b_3, local_t2p_l158_d72a5b5a82_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d2ee06dbfd"
    if not _by_value:
        local_t2p_l157_50fb04dc1b_3 = local_t2p_l157_50fb04dc1b_3._value if not local_t2p_l157_50fb04dc1b_3._state else local_t2p_l157_50fb04dc1b_3.get()
        local_t2p_l158_d72a5b5a82_4 = local_t2p_l158_d72a5b5a82_4._value if not local_t2p_l158_d72a5b5a82_4._state else local_t2p_l158_d72a5b5a82_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2ee06dbfd, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2ee06dbfd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2ee06dbfd = True
    try:
        value_6 = local_t2p_l157_50fb04dc1b_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l159_6525af1b89_7 = value_7
        value_9 = local_t2p_l159_6525af1b89_7
        value_10 = "string"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l159_6525af1b89_7
        value_14 = "ulid"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "format", value_15, True)
        value_17 = local_t2p_l159_6525af1b89_7
        value_18 = "string_format"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "check", value_19, True)
        value_21 = local_t2p_l159_6525af1b89_7
        value_22 = False
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "abort", value_23, True)
        value_25 = local_t2p_l159_6525af1b89_7
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_26, True)
        local_t2p_l160_dba3228c45_27 = value_27
        value_29 = local_t2p_l160_dba3228c45_27
        value_30 = "normalizeParams"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l161_56399994a4_32 = value_32
        value_34 = local_t2p_l160_dba3228c45_27
        value_35 = local_t2p_l161_56399994a4_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l162_8080691cd2_36 = value_36
        value_38 = local_t2p_l162_8080691cd2_36
        value_39 = local_t2p_l160_dba3228c45_27
        value_40 = local_t2p_l161_56399994a4_32
        value_41 = local_t2p_l158_d72a5b5a82_4
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l163_2b47db7f96_43 = _Cell(value_43)
        value_45 = local_t2p_l163_2b47db7f96_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_46, True)
        value_48 = value_47
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_25, value_48, True)
        value_50 = local_t2p_l159_6525af1b89_7
        value_51 = value_50
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l164_eedf7b2887_53 = _Cell(value_53)
        value_55 = local_t2p_l164_eedf7b2887_53
        value_56 = value_55
        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_56, True)
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f5acfa1f21 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f5acfa1f21(state, local_t2p_l176_e12fe5541c_0, local_t2p_l177_6943ff4e80_1, local_t2p_l178_3fae759af4_2, local_t2p_l179_3f91bb9e57_3, local_t2p_l180_1b5db7117d_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f5acfa1f21"
    if not _by_value:
        local_t2p_l179_3f91bb9e57_3 = local_t2p_l179_3f91bb9e57_3._value if not local_t2p_l179_3f91bb9e57_3._state else local_t2p_l179_3f91bb9e57_3.get()
        local_t2p_l180_1b5db7117d_4 = local_t2p_l180_1b5db7117d_4._value if not local_t2p_l180_1b5db7117d_4._state else local_t2p_l180_1b5db7117d_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f5acfa1f21, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f5acfa1f21:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f5acfa1f21 = True
    try:
        value_6 = local_t2p_l179_3f91bb9e57_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l181_d33c509333_7 = value_7
        value_9 = local_t2p_l181_d33c509333_7
        value_10 = "string"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l181_d33c509333_7
        value_14 = "ksuid"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "format", value_15, True)
        value_17 = local_t2p_l181_d33c509333_7
        value_18 = "string_format"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "check", value_19, True)
        value_21 = local_t2p_l181_d33c509333_7
        value_22 = False
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "abort", value_23, True)
        value_25 = local_t2p_l181_d33c509333_7
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_26, True)
        local_t2p_l182_cadb927072_27 = value_27
        value_29 = local_t2p_l182_cadb927072_27
        value_30 = "normalizeParams"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l183_c8ce4b4dfb_32 = value_32
        value_34 = local_t2p_l182_cadb927072_27
        value_35 = local_t2p_l183_c8ce4b4dfb_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l184_b59a86a168_36 = value_36
        value_38 = local_t2p_l184_b59a86a168_36
        value_39 = local_t2p_l182_cadb927072_27
        value_40 = local_t2p_l183_c8ce4b4dfb_32
        value_41 = local_t2p_l180_1b5db7117d_4
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l185_cf50a3ed13_43 = _Cell(value_43)
        value_45 = local_t2p_l185_cf50a3ed13_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_46, True)
        value_48 = value_47
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_25, value_48, True)
        value_50 = local_t2p_l181_d33c509333_7
        value_51 = value_50
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l186_9ff616a9ae_53 = _Cell(value_53)
        value_55 = local_t2p_l186_9ff616a9ae_53
        value_56 = value_55
        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_56, True)
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_56caf37776 = False
def fn____npm_cache_packages_e149b34141797f1bdf_56caf37776(state, local_t2p_l187_a8ac76b31e_0, local_t2p_l188_42f5e9db0d_1, local_t2p_l189_8a5c294126_2, local_t2p_l190_f685e4f0ec_3, local_t2p_l191_cb775d94fb_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_56caf37776"
    if not _by_value:
        local_t2p_l190_f685e4f0ec_3 = local_t2p_l190_f685e4f0ec_3._value if not local_t2p_l190_f685e4f0ec_3._state else local_t2p_l190_f685e4f0ec_3.get()
        local_t2p_l191_cb775d94fb_4 = local_t2p_l191_cb775d94fb_4._value if not local_t2p_l191_cb775d94fb_4._state else local_t2p_l191_cb775d94fb_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_56caf37776, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_56caf37776:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_56caf37776 = True
    try:
        value_6 = local_t2p_l190_f685e4f0ec_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l192_b4c235048b_7 = value_7
        value_9 = local_t2p_l192_b4c235048b_7
        value_10 = "string"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l192_b4c235048b_7
        value_14 = "ipv4"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "format", value_15, True)
        value_17 = local_t2p_l192_b4c235048b_7
        value_18 = "string_format"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "check", value_19, True)
        value_21 = local_t2p_l192_b4c235048b_7
        value_22 = False
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "abort", value_23, True)
        value_25 = local_t2p_l192_b4c235048b_7
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_26, True)
        local_t2p_l193_447a231ebb_27 = value_27
        value_29 = local_t2p_l193_447a231ebb_27
        value_30 = "normalizeParams"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l194_cfeac37c04_32 = value_32
        value_34 = local_t2p_l193_447a231ebb_27
        value_35 = local_t2p_l194_cfeac37c04_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l195_c327a541d6_36 = value_36
        value_38 = local_t2p_l195_c327a541d6_36
        value_39 = local_t2p_l193_447a231ebb_27
        value_40 = local_t2p_l194_cfeac37c04_32
        value_41 = local_t2p_l191_cb775d94fb_4
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l196_c7afb23433_43 = _Cell(value_43)
        value_45 = local_t2p_l196_c7afb23433_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_46, True)
        value_48 = value_47
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_25, value_48, True)
        value_50 = local_t2p_l192_b4c235048b_7
        value_51 = value_50
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l197_205f8a75d2_53 = _Cell(value_53)
        value_55 = local_t2p_l197_205f8a75d2_53
        value_56 = value_55
        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_56, True)
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_93b8f9d739 = False
def fn____npm_cache_packages_e149b34141797f1bdf_93b8f9d739(state, local_t2p_l253_976a7ba71d_0, local_t2p_l254_9eb1c5a67d_1, local_t2p_l255_f3b5395029_2, local_t2p_l256_f6bd75e590_3, local_t2p_l257_5f50f1db47_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_93b8f9d739"
    if not _by_value:
        local_t2p_l256_f6bd75e590_3 = local_t2p_l256_f6bd75e590_3._value if not local_t2p_l256_f6bd75e590_3._state else local_t2p_l256_f6bd75e590_3.get()
        local_t2p_l257_5f50f1db47_4 = local_t2p_l257_5f50f1db47_4._value if not local_t2p_l257_5f50f1db47_4._state else local_t2p_l257_5f50f1db47_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_93b8f9d739, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_93b8f9d739:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_93b8f9d739 = True
    try:
        value_6 = local_t2p_l256_f6bd75e590_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l258_e93f55970c_7 = value_7
        value_9 = local_t2p_l258_e93f55970c_7
        value_10 = "string"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l258_e93f55970c_7
        value_14 = "base64url"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "format", value_15, True)
        value_17 = local_t2p_l258_e93f55970c_7
        value_18 = "string_format"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "check", value_19, True)
        value_21 = local_t2p_l258_e93f55970c_7
        value_22 = False
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "abort", value_23, True)
        value_25 = local_t2p_l258_e93f55970c_7
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_26, True)
        local_t2p_l259_a965fa378c_27 = value_27
        value_29 = local_t2p_l259_a965fa378c_27
        value_30 = "normalizeParams"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l260_14554628c3_32 = value_32
        value_34 = local_t2p_l259_a965fa378c_27
        value_35 = local_t2p_l260_14554628c3_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l261_2cf8e99793_36 = value_36
        value_38 = local_t2p_l261_2cf8e99793_36
        value_39 = local_t2p_l259_a965fa378c_27
        value_40 = local_t2p_l260_14554628c3_32
        value_41 = local_t2p_l257_5f50f1db47_4
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l262_1a84a42345_43 = _Cell(value_43)
        value_45 = local_t2p_l262_1a84a42345_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_46, True)
        value_48 = value_47
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_25, value_48, True)
        value_50 = local_t2p_l258_e93f55970c_7
        value_51 = value_50
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l263_8a9df07565_53 = _Cell(value_53)
        value_55 = local_t2p_l263_8a9df07565_53
        value_56 = value_55
        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_56, True)
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_521a0557d5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_521a0557d5(state, local_t2p_l658_63d3135f75_0, local_t2p_l659_baca5b472a_1, local_t2p_l660_4f8a1c8e3f_2, local_t2p_l661_e945fede9b_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_521a0557d5"
    if not _by_value:
        local_t2p_l661_e945fede9b_3 = local_t2p_l661_e945fede9b_3._value if not local_t2p_l661_e945fede9b_3._state else local_t2p_l661_e945fede9b_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_521a0557d5, unit_73e301235121, unit_978244ecfe9e, unit_997d38d68e54, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_521a0557d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_c as unit_997d38d68e54
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_521a0557d5 = True
    try:
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_0331c1a351(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_0331c1a351, invoke, clone, state._function_code(unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_0331c1a351), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:13100", "_gte", 2.0, "function _gte(value, params) {\n    return new checks.$ZodCheckGreaterThan({\n        check: \"greater_than\",\n        ...util.normalizeParams(params),\n        value,\n        inclusive: true,\n    });\n}", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = 0.0
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l661_e945fede9b_3
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_11, value_13], 2)
        local_t2p_l662_a458eb8ed8_14 = _Cell(value_14)
        value_16 = local_t2p_l662_a458eb8ed8_14
        value_17 = value_16
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_17, "_gte", True, True)
        return value_18
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_514050ec13 = False
def fn____npm_cache_packages_e149b34141797f1bdf_514050ec13(state, local_t2p_l741_e8080ec6eb_0, local_t2p_l742_10aee942ea_1, local_t2p_l743_aba8945b7f_2, local_t2p_l744_2ee26dfba0_3, local_t2p_l745_f8b0d923a9_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_514050ec13"
    if not _by_value:
        local_t2p_l744_2ee26dfba0_3 = local_t2p_l744_2ee26dfba0_3._value if not local_t2p_l744_2ee26dfba0_3._state else local_t2p_l744_2ee26dfba0_3.get()
        local_t2p_l745_f8b0d923a9_4 = local_t2p_l745_f8b0d923a9_4._value if not local_t2p_l745_f8b0d923a9_4._state else local_t2p_l745_f8b0d923a9_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_514050ec13, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf0af30de88f, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_514050ec13:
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_514050ec13 = True
    try:
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_8c89678a12
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6, True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "$ZodCheckRegex", True)
        value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l746_59fb67cb5d_9 = value_9
        value_11 = local_t2p_l746_59fb67cb5d_9
        value_12 = "string_format"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_11, "check", value_13, True)
        value_15 = local_t2p_l746_59fb67cb5d_9
        value_16 = "regex"
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_15, "format", value_17, True)
        value_19 = local_t2p_l746_59fb67cb5d_9
        value_20 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_20, True)
        local_t2p_l747_6887dac200_21 = value_21
        value_23 = local_t2p_l747_6887dac200_21
        value_24 = "normalizeParams"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_23, value_25, True)
        local_t2p_l748_c69dc87999_26 = value_26
        value_28 = local_t2p_l747_6887dac200_21
        value_29 = local_t2p_l748_c69dc87999_26
        value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_28, value_29, True)
        local_t2p_l749_43b5bcfde9_30 = value_30
        value_32 = local_t2p_l749_43b5bcfde9_30
        value_33 = local_t2p_l747_6887dac200_21
        value_34 = local_t2p_l748_c69dc87999_26
        value_35 = local_t2p_l745_f8b0d923a9_4
        value_36 = _Cell(value_35)
        value_37 = _Vector([value_36], 1)
        local_t2p_l750_a99328a5cb_37 = _Cell(value_37)
        value_39 = local_t2p_l750_a99328a5cb_37
        value_40 = value_39
        value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_32, value_33, value_34, value_40, True)
        value_42 = value_41
        value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_19, value_42, True)
        value_44 = local_t2p_l746_59fb67cb5d_9
        value_45 = local_t2p_l744_2ee26dfba0_3
        value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_44, "pattern", value_45, True)
        value_47 = local_t2p_l746_59fb67cb5d_9
        value_48 = value_47
        value_49 = _Cell(value_48)
        value_50 = _Vector([value_49], 1)
        local_t2p_l751_0ff01b33b6_50 = _Cell(value_50)
        value_52 = local_t2p_l751_0ff01b33b6_50
        value_53 = value_52
        value_54 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_8, value_53, True)
        return value_54
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_55
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_383eab36a5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_383eab36a5(state, local_t2p_l850_0b696ecda2_0, local_t2p_l851_e0ba5d4a20_1, local_t2p_l852_424eb2d74c_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_383eab36a5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_383eab36a5, unit_73e301235121, unit_978244ecfe9e, unit_a47092e9b420, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_d970826ea183
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_383eab36a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_5 as unit_a47092e9b420
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_9 as unit_d970826ea183
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_383eab36a5 = True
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
                return unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_403ea3d8a5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_8()
            return _Function(unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_403ea3d8a5, invoke, clone, state._function_code(unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_403ea3d8a5), (state, ))
        value_9 = value_8()
        value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(input) => input.trim()", False, True, value_9, True)
        value_11 = _Cell(value_10)
        value_12 = _Vector([value_11], 1)
        local_t2p_l853_a16b08583d_12 = _Cell(value_12)
        value_14 = local_t2p_l853_a16b08583d_12
        value_15 = value_14
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_6, value_7, value_15, "_overwrite", True, True)
        return value_16
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c4fb4717bb = False
def fn____npm_cache_packages_e149b34141797f1bdf_c4fb4717bb(state, local_t2p_l965_1be1a4cd78_0, local_t2p_l966_8e3c83d514_1, local_t2p_l967_d5ebaad8cd_2, local_t2p_l968_65a52202e9_3, local_t2p_l969_1e297a988f_4, local_t2p_l970_28eefd140d_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c4fb4717bb"
    if not _by_value:
        local_t2p_l968_65a52202e9_3 = local_t2p_l968_65a52202e9_3._value if not local_t2p_l968_65a52202e9_3._state else local_t2p_l968_65a52202e9_3.get()
        local_t2p_l969_1e297a988f_4 = local_t2p_l969_1e297a988f_4._value if not local_t2p_l969_1e297a988f_4._state else local_t2p_l969_1e297a988f_4.get()
        local_t2p_l970_28eefd140d_5 = local_t2p_l970_28eefd140d_5._value if not local_t2p_l970_28eefd140d_5._state else local_t2p_l970_28eefd140d_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4fb4717bb, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4fb4717bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4fb4717bb = True
    try:
        value_7 = local_t2p_l968_65a52202e9_3
        value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l971_7d5ffef7e2_8 = value_8
        value_10 = local_t2p_l971_7d5ffef7e2_8
        value_11 = "set"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_10, "type", value_12, True)
        value_14 = local_t2p_l971_7d5ffef7e2_8
        value_15 = local_t2p_l969_1e297a988f_4
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_14, "valueType", value_15, True)
        value_17 = local_t2p_l971_7d5ffef7e2_8
        value_18 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_18 = value_18._value if not value_18._state else value_18.get()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_18, True)
        local_t2p_l972_aad8dd7193_19 = value_19
        value_21 = local_t2p_l972_aad8dd7193_19
        value_22 = "normalizeParams"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_21, value_23, True)
        local_t2p_l973_88efa1536a_24 = value_24
        value_26 = local_t2p_l972_aad8dd7193_19
        value_27 = local_t2p_l973_88efa1536a_24
        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_27, True)
        local_t2p_l974_6c445a6902_28 = value_28
        value_30 = local_t2p_l974_6c445a6902_28
        value_31 = local_t2p_l972_aad8dd7193_19
        value_32 = local_t2p_l973_88efa1536a_24
        value_33 = local_t2p_l970_28eefd140d_5
        value_34 = _Cell(value_33)
        value_35 = _Vector([value_34], 1)
        local_t2p_l975_343ca477a0_35 = _Cell(value_35)
        value_37 = local_t2p_l975_343ca477a0_35
        value_38 = value_37
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_30, value_31, value_32, value_38, True)
        value_40 = value_39
        value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_17, value_40, True)
        value_42 = local_t2p_l971_7d5ffef7e2_8
        value_43 = value_42
        value_44 = _Cell(value_43)
        value_45 = _Vector([value_44], 1)
        local_t2p_l976_f1addb610b_45 = _Cell(value_45)
        value_47 = local_t2p_l976_f1addb610b_45
        value_48 = value_47
        value_49 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_7, value_48, True)
        return value_49
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_50
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4095c165cd = False
def fn____npm_cache_packages_e149b34141797f1bdf_4095c165cd(state, local_t2p_l1042_a61ab5391d_0, local_t2p_l1043_5ebca06a31_1, local_t2p_l1044_8a09be45bd_2, local_t2p_l1045_ab2d5a769b_3, local_t2p_l1046_8a5979f102_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4095c165cd"
    if not _by_value:
        local_t2p_l1045_ab2d5a769b_3 = local_t2p_l1045_ab2d5a769b_3._value if not local_t2p_l1045_ab2d5a769b_3._state else local_t2p_l1045_ab2d5a769b_3.get()
        local_t2p_l1046_8a5979f102_4 = local_t2p_l1046_8a5979f102_4._value if not local_t2p_l1046_8a5979f102_4._state else local_t2p_l1046_8a5979f102_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4095c165cd, unit_232313f05355, unit_73e301235121, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4095c165cd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4095c165cd = True
    try:
        value_6 = local_t2p_l1045_ab2d5a769b_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1047_ebda1aa032_7 = value_7
        value_9 = local_t2p_l1047_ebda1aa032_7
        value_10 = "transform"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l1047_ebda1aa032_7
        value_14 = local_t2p_l1046_8a5979f102_4
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "transform", value_14, True)
        value_16 = local_t2p_l1047_ebda1aa032_7
        value_17 = value_16
        value_18 = _Cell(value_17)
        value_19 = _Vector([value_18], 1)
        local_t2p_l1048_766e164b27_19 = _Cell(value_19)
        value_21 = local_t2p_l1048_766e164b27_19
        value_22 = value_21
        value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_22, True)
        return value_23
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_24
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4204117174 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4204117174(state, local_t2p_l1063_0832bcb60b_0, local_t2p_l1064_86bb99a3f7_1, local_t2p_l1065_b6437e2bdf_2, local_t2p_l1066_a9cef2f0ee_3, local_t2p_l1067_c3e4b71e2a_4, local_t2p_l1068_9c6f4a6a20_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4204117174"
    if not _by_value:
        local_t2p_l1066_a9cef2f0ee_3 = local_t2p_l1066_a9cef2f0ee_3._value if not local_t2p_l1066_a9cef2f0ee_3._state else local_t2p_l1066_a9cef2f0ee_3.get()
        local_t2p_l1067_c3e4b71e2a_4 = local_t2p_l1067_c3e4b71e2a_4._value if not local_t2p_l1067_c3e4b71e2a_4._state else local_t2p_l1067_c3e4b71e2a_4.get()
        local_t2p_l1068_9c6f4a6a20_5 = local_t2p_l1068_9c6f4a6a20_5._value if not local_t2p_l1068_9c6f4a6a20_5._state else local_t2p_l1068_9c6f4a6a20_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4204117174, unit_135e0e8c269b, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4204117174:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_b as unit_135e0e8c269b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4204117174 = True
    try:
        value_7 = local_t2p_l1066_a9cef2f0ee_3
        value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1069_35e641afb9_8 = value_8
        value_10 = local_t2p_l1069_35e641afb9_8
        value_11 = "default"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_10, "type", value_12, True)
        value_14 = local_t2p_l1069_35e641afb9_8
        value_15 = local_t2p_l1067_c3e4b71e2a_4
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_14, "innerType", value_15, True)
        value_17 = local_t2p_l1069_35e641afb9_8
        value_18 = local_t2p_l1068_9c6f4a6a20_5
        value_19 = _Cell(value_18)
        def value_20(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_135e0e8c269b.fn____npm_cache_packages_e149b34141797f1bdf_930eea0b6b(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_21 = capture0._value if not capture0._state else capture0.get()
                value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                value_23 = _Cell(value_22)
                return value_20(value_23)
            return _Function(unit_135e0e8c269b.fn____npm_cache_packages_e149b34141797f1bdf_930eea0b6b, invoke, clone, state._function_code(unit_135e0e8c269b.fn____npm_cache_packages_e149b34141797f1bdf_930eea0b6b), (state, capture0,))
        value_24 = value_20(value_19)
        value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "defaultValue", 0.0, "get defaultValue() {\n            return typeof defaultValue === \"function\" ? defaultValue() : util.shallowClone(defaultValue);\n        }", False, True, value_24, True)
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_17, "defaultValue", value_25, value_26, True, True)
        value_28 = local_t2p_l1069_35e641afb9_8
        value_29 = value_28
        value_30 = _Cell(value_29)
        value_31 = _Vector([value_30], 1)
        local_t2p_l1070_222e61ecf2_31 = _Cell(value_31)
        value_33 = local_t2p_l1070_222e61ecf2_31
        value_34 = value_33
        value_35 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_7, value_34, True)
        return value_35
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_36
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_55654d594a = False
def fn____npm_cache_packages_e149b34141797f1bdf_55654d594a(state, local_t2p_l1355_cc238665f7_0, local_t2p_l1356_f950d85c5f_1, local_t2p_l1357_64ca0be185_2, local_t2p_l1358_38189c236d_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_55654d594a"
    if not _by_value:
        local_t2p_l1358_38189c236d_3 = local_t2p_l1358_38189c236d_3._value if not local_t2p_l1358_38189c236d_3._state else local_t2p_l1358_38189c236d_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_55654d594a, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_55654d594a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_55654d594a = True
    try:
        value_5 = local_t2p_l1358_38189c236d_3
        local_t2p_l1359_dba9e304f4_5 = value_5
        value_7 = local_t2p_l1359_dba9e304f4_5
        value_8 = "toLowerCase"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l1360_d60e91241d_10 = value_10
        value_12 = local_t2p_l1359_dba9e304f4_5
        value_13 = local_t2p_l1360_d60e91241d_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l1361_81e2d0bbaa_14 = value_14
        value_16 = local_t2p_l1361_81e2d0bbaa_14
        value_17 = local_t2p_l1359_dba9e304f4_5
        value_18 = local_t2p_l1360_d60e91241d_10
        value_19 = _Vector([], 0)
        local_t2p_l1362_19ec6714a5_19 = _Cell(value_19)
        value_21 = local_t2p_l1362_19ec6714a5_19
        value_22 = value_21
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_22, True)
        value_24 = value_23
        return value_24
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9971d2260b = False
def fn____npm_cache_packages_e149b34141797f1bdf_9971d2260b(state, local_t2p_l1460_7bb92ece33_0, local_t2p_l1461_aebc4dd60f_1, local_t2p_l1462_2b7c72c32e_2, local_t2p_l1463_1d138152f1_3, local_t2p_l1464_3128207296_4, local_t2p_l1465_f4a0fcda21_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9971d2260b"
    if not _by_value:
        local_t2p_l1460_7bb92ece33_0 = local_t2p_l1460_7bb92ece33_0._value if not local_t2p_l1460_7bb92ece33_0._state else local_t2p_l1460_7bb92ece33_0.get()
        local_t2p_l1461_aebc4dd60f_1 = local_t2p_l1461_aebc4dd60f_1._value if not local_t2p_l1461_aebc4dd60f_1._state else local_t2p_l1461_aebc4dd60f_1.get()
        local_t2p_l1462_2b7c72c32e_2 = local_t2p_l1462_2b7c72c32e_2._value if not local_t2p_l1462_2b7c72c32e_2._state else local_t2p_l1462_2b7c72c32e_2.get()
        local_t2p_l1463_1d138152f1_3 = local_t2p_l1463_1d138152f1_3._value if not local_t2p_l1463_1d138152f1_3._state else local_t2p_l1463_1d138152f1_3.get()
        local_t2p_l1465_f4a0fcda21_5 = local_t2p_l1465_f4a0fcda21_5._value if not local_t2p_l1465_f4a0fcda21_5._state else local_t2p_l1465_f4a0fcda21_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9971d2260b, unit_51fda80c043a, unit_d83b3a878cfc
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9971d2260b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_6 as unit_d83b3a878cfc
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9971d2260b = True
    try:
        value_7 = local_t2p_l1460_7bb92ece33_0
        value_8 = local_t2p_l1461_aebc4dd60f_1
        value_9 = local_t2p_l1465_f4a0fcda21_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1462_2b7c72c32e_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1463_1d138152f1_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1465_f4a0fcda21_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_d83b3a878cfc.fn____npm_cache_packages_e149b34141797f1bdf_75526f9cdd(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_41179f285f = False
def fn____npm_cache_packages_e149b34141797f1bdf_41179f285f(state, local_t2p_l1594_3dcc330c67_0, local_t2p_l1595_1da9b876fe_1, local_t2p_l1596_c4e2ed7e59_2, local_t2p_l1597_81ec187a82_3, local_t2p_l1598_3960fbc2a8_4, local_t2p_l1599_184872641d_5, local_t2p_l1600_5e2900c696_6, local_t2p_l1601_90253dd017_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_41179f285f"
    if not _by_value:
        local_t2p_l1594_3dcc330c67_0 = local_t2p_l1594_3dcc330c67_0._value if not local_t2p_l1594_3dcc330c67_0._state else local_t2p_l1594_3dcc330c67_0.get()
        local_t2p_l1595_1da9b876fe_1 = local_t2p_l1595_1da9b876fe_1._value if not local_t2p_l1595_1da9b876fe_1._state else local_t2p_l1595_1da9b876fe_1.get()
        local_t2p_l1596_c4e2ed7e59_2 = local_t2p_l1596_c4e2ed7e59_2._value if not local_t2p_l1596_c4e2ed7e59_2._state else local_t2p_l1596_c4e2ed7e59_2.get()
        local_t2p_l1597_81ec187a82_3 = local_t2p_l1597_81ec187a82_3._value if not local_t2p_l1597_81ec187a82_3._state else local_t2p_l1597_81ec187a82_3.get()
        local_t2p_l1598_3960fbc2a8_4 = local_t2p_l1598_3960fbc2a8_4._value if not local_t2p_l1598_3960fbc2a8_4._state else local_t2p_l1598_3960fbc2a8_4.get()
        local_t2p_l1599_184872641d_5 = local_t2p_l1599_184872641d_5._value if not local_t2p_l1599_184872641d_5._state else local_t2p_l1599_184872641d_5.get()
        local_t2p_l1601_90253dd017_7 = local_t2p_l1601_90253dd017_7._value if not local_t2p_l1601_90253dd017_7._state else local_t2p_l1601_90253dd017_7.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_41179f285f, unit_135e0e8c269b, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_41179f285f:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_b as unit_135e0e8c269b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_41179f285f = True
    try:
        value_9 = local_t2p_l1594_3dcc330c67_0
        value_10 = local_t2p_l1595_1da9b876fe_1
        value_11 = local_t2p_l1596_c4e2ed7e59_2
        value_12 = local_t2p_l1597_81ec187a82_3
        value_13 = local_t2p_l1601_90253dd017_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1598_3960fbc2a8_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l1599_184872641d_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l1601_90253dd017_7
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = local_t2p_l1601_90253dd017_7
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 1.0, True)
        value_23 = unit_135e0e8c269b.fn____npm_cache_packages_e149b34141797f1bdf_4800e8aa27(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, value_20, value_22, True)
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3af570a9a3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3af570a9a3(state, local_t2p_l1631_2c12d76c13_0, local_t2p_l1632_02766829db_1, local_t2p_l1633_6d1d37446e_2, local_t2p_l1634_7cf79ce4ca_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3af570a9a3"
    if not _by_value:
        local_t2p_l1631_2c12d76c13_0 = local_t2p_l1631_2c12d76c13_0._value if not local_t2p_l1631_2c12d76c13_0._state else local_t2p_l1631_2c12d76c13_0.get()
        local_t2p_l1632_02766829db_1 = local_t2p_l1632_02766829db_1._value if not local_t2p_l1632_02766829db_1._state else local_t2p_l1632_02766829db_1.get()
        local_t2p_l1634_7cf79ce4ca_3 = local_t2p_l1634_7cf79ce4ca_3._value if not local_t2p_l1634_7cf79ce4ca_3._state else local_t2p_l1634_7cf79ce4ca_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3af570a9a3, unit_51fda80c043a, unit_f45ac231a06c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3af570a9a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_d as unit_f45ac231a06c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3af570a9a3 = True
    try:
        value_5 = local_t2p_l1632_02766829db_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1634_7cf79ce4ca_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1631_2c12d76c13_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1634_7cf79ce4ca_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1634_7cf79ce4ca_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_f45ac231a06c.fn____npm_cache_packages_e149b34141797f1bdf_0d6d845e82(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8caa43c9c2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8caa43c9c2(state, local_t2p_l1635_2082b84d04_0, local_t2p_l1636_4c9d6a5726_1, local_t2p_l1637_e0c92e45a2_2, local_t2p_l1638_d4f7f28a68_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8caa43c9c2"
    if not _by_value:
        local_t2p_l1635_2082b84d04_0 = local_t2p_l1635_2082b84d04_0._value if not local_t2p_l1635_2082b84d04_0._state else local_t2p_l1635_2082b84d04_0.get()
        local_t2p_l1636_4c9d6a5726_1 = local_t2p_l1636_4c9d6a5726_1._value if not local_t2p_l1636_4c9d6a5726_1._state else local_t2p_l1636_4c9d6a5726_1.get()
        local_t2p_l1638_d4f7f28a68_3 = local_t2p_l1638_d4f7f28a68_3._value if not local_t2p_l1638_d4f7f28a68_3._state else local_t2p_l1638_d4f7f28a68_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8caa43c9c2, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8caa43c9c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8caa43c9c2 = True
    try:
        value_5 = local_t2p_l1636_4c9d6a5726_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1638_d4f7f28a68_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1635_2082b84d04_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1638_d4f7f28a68_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1638_d4f7f28a68_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn____npm_cache_packages_e149b34141797f1bdf_5151389e27(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_10cf9b7843 = False
def fn____npm_cache_packages_e149b34141797f1bdf_10cf9b7843(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_10cf9b7843"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_10cf9b7843, unit_135e0e8c269b, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_10cf9b7843:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_b as unit_135e0e8c269b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_10cf9b7843 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_135e0e8c269b.fn____npm_cache_packages_e149b34141797f1bdf_3ac618bd6d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_135e0e8c269b.fn____npm_cache_packages_e149b34141797f1bdf_3ac618bd6d, invoke, clone, state._function_code(unit_135e0e8c269b.fn____npm_cache_packages_e149b34141797f1bdf_3ac618bd6d), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:3075", "_cuid", 2.0, "function _cuid(Class, params) {\n    return new Class({\n        type: \"string\",\n        format: \"cuid\",\n        check: \"string_format\",\n        abort: false,\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e6a20ab105 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e6a20ab105(state, local_t2p_l1719_f3dbdfe22f_0, local_t2p_l1720_a205effc23_1, local_t2p_l1721_2091e83c55_2, local_t2p_l1722_6f7e1af8a8_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e6a20ab105"
    if not _by_value:
        local_t2p_l1719_f3dbdfe22f_0 = local_t2p_l1719_f3dbdfe22f_0._value if not local_t2p_l1719_f3dbdfe22f_0._state else local_t2p_l1719_f3dbdfe22f_0.get()
        local_t2p_l1720_a205effc23_1 = local_t2p_l1720_a205effc23_1._value if not local_t2p_l1720_a205effc23_1._state else local_t2p_l1720_a205effc23_1.get()
        local_t2p_l1722_6f7e1af8a8_3 = local_t2p_l1722_6f7e1af8a8_3._value if not local_t2p_l1722_6f7e1af8a8_3._state else local_t2p_l1722_6f7e1af8a8_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e6a20ab105, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e6a20ab105:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e6a20ab105 = True
    try:
        value_5 = local_t2p_l1720_a205effc23_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1722_6f7e1af8a8_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1719_f3dbdfe22f_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1722_6f7e1af8a8_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1722_6f7e1af8a8_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn____npm_cache_packages_e149b34141797f1bdf_93b8f9d739(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_569b5715cb = False
def fn____npm_cache_packages_e149b34141797f1bdf_569b5715cb(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_569b5715cb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_569b5715cb, unit_0cabd0e8d364, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_569b5715cb:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_0 as unit_0cabd0e8d364
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_569b5715cb = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_ed7c36716e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_ed7c36716e, invoke, clone, state._function_code(unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_ed7c36716e), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:10980", "_undefined", 2.0, "function _undefined(Class, params) {\n    return new Class({\n        type: \"undefined\",\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d4401bb995 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d4401bb995(state, local_t2p_l1911_b649cd1f4c_0, local_t2p_l1912_3acad03da0_1, local_t2p_l1913_c6d270a1f2_2, local_t2p_l1914_35bf4bfbae_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d4401bb995"
    if not _by_value:
        local_t2p_l1911_b649cd1f4c_0 = local_t2p_l1911_b649cd1f4c_0._value if not local_t2p_l1911_b649cd1f4c_0._state else local_t2p_l1911_b649cd1f4c_0.get()
        local_t2p_l1912_3acad03da0_1 = local_t2p_l1912_3acad03da0_1._value if not local_t2p_l1912_3acad03da0_1._state else local_t2p_l1912_3acad03da0_1.get()
        local_t2p_l1914_35bf4bfbae_3 = local_t2p_l1914_35bf4bfbae_3._value if not local_t2p_l1914_35bf4bfbae_3._state else local_t2p_l1914_35bf4bfbae_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d4401bb995, unit_51fda80c043a, unit_cbf8e0083660
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d4401bb995:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_e as unit_cbf8e0083660
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d4401bb995 = True
    try:
        value_5 = local_t2p_l1912_3acad03da0_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1914_35bf4bfbae_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1911_b649cd1f4c_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1914_35bf4bfbae_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1914_35bf4bfbae_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_cbf8e0083660.fn____npm_cache_packages_e149b34141797f1bdf_40f12e9b95(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_aa599e32cc = False
def fn____npm_cache_packages_e149b34141797f1bdf_aa599e32cc(state, local_t2p_l1923_213ce400fc_0, local_t2p_l1924_9bae484bcf_1, local_t2p_l1925_6dd74d721f_2, local_t2p_l1926_14e96e0839_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aa599e32cc"
    if not _by_value:
        local_t2p_l1923_213ce400fc_0 = local_t2p_l1923_213ce400fc_0._value if not local_t2p_l1923_213ce400fc_0._state else local_t2p_l1923_213ce400fc_0.get()
        local_t2p_l1924_9bae484bcf_1 = local_t2p_l1924_9bae484bcf_1._value if not local_t2p_l1924_9bae484bcf_1._state else local_t2p_l1924_9bae484bcf_1.get()
        local_t2p_l1926_14e96e0839_3 = local_t2p_l1926_14e96e0839_3._value if not local_t2p_l1926_14e96e0839_3._state else local_t2p_l1926_14e96e0839_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa599e32cc, unit_51fda80c043a, unit_f45ac231a06c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa599e32cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_d as unit_f45ac231a06c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa599e32cc = True
    try:
        value_5 = local_t2p_l1924_9bae484bcf_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1926_14e96e0839_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1923_213ce400fc_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1926_14e96e0839_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1926_14e96e0839_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_f45ac231a06c.fn____npm_cache_packages_e149b34141797f1bdf_4fc17c5544(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f77ce9fecb = False
def fn____npm_cache_packages_e149b34141797f1bdf_f77ce9fecb(state, local_t2p_l1963_76f0b6ca26_0, local_t2p_l1964_7d83f17a53_1, local_t2p_l1965_cec1d26e1f_2, local_t2p_l1966_03eb18d02c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f77ce9fecb"
    if not _by_value:
        local_t2p_l1963_76f0b6ca26_0 = local_t2p_l1963_76f0b6ca26_0._value if not local_t2p_l1963_76f0b6ca26_0._state else local_t2p_l1963_76f0b6ca26_0.get()
        local_t2p_l1964_7d83f17a53_1 = local_t2p_l1964_7d83f17a53_1._value if not local_t2p_l1964_7d83f17a53_1._state else local_t2p_l1964_7d83f17a53_1.get()
        local_t2p_l1966_03eb18d02c_3 = local_t2p_l1966_03eb18d02c_3._value if not local_t2p_l1966_03eb18d02c_3._state else local_t2p_l1966_03eb18d02c_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f77ce9fecb, unit_51fda80c043a, unit_d83b3a878cfc
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f77ce9fecb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_6 as unit_d83b3a878cfc
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f77ce9fecb = True
    try:
        value_5 = local_t2p_l1964_7d83f17a53_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1966_03eb18d02c_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1963_76f0b6ca26_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1966_03eb18d02c_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1966_03eb18d02c_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1966_03eb18d02c_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_d83b3a878cfc.fn____npm_cache_packages_e149b34141797f1bdf_9ce83a9628(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cb2df92414 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cb2df92414(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cb2df92414"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cb2df92414, unit_73e301235121, unit_f45ac231a06c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cb2df92414:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_d as unit_f45ac231a06c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cb2df92414 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_f45ac231a06c.fn____npm_cache_packages_e149b34141797f1bdf_8c364095f5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_f45ac231a06c.fn____npm_cache_packages_e149b34141797f1bdf_8c364095f5, invoke, clone, state._function_code(unit_f45ac231a06c.fn____npm_cache_packages_e149b34141797f1bdf_8c364095f5), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:21604", "_transform", 2.0, "function _transform(Class, fn) {\n    return new Class({\n        type: \"transform\",\n        transform: fn,\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6341fe27f3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6341fe27f3(state, local_t2p_l2035_adac0e9c46_0, local_t2p_l2036_27cc9f395a_1, local_t2p_l2037_9cbfb3c1ef_2, local_t2p_l2038_28969877e9_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6341fe27f3"
    if not _by_value:
        local_t2p_l2035_adac0e9c46_0 = local_t2p_l2035_adac0e9c46_0._value if not local_t2p_l2035_adac0e9c46_0._state else local_t2p_l2035_adac0e9c46_0.get()
        local_t2p_l2036_27cc9f395a_1 = local_t2p_l2036_27cc9f395a_1._value if not local_t2p_l2036_27cc9f395a_1._state else local_t2p_l2036_27cc9f395a_1.get()
        local_t2p_l2038_28969877e9_3 = local_t2p_l2038_28969877e9_3._value if not local_t2p_l2038_28969877e9_3._state else local_t2p_l2038_28969877e9_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6341fe27f3, unit_51fda80c043a, unit_d58cc8437eec
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6341fe27f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_1 as unit_d58cc8437eec
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6341fe27f3 = True
    try:
        value_5 = local_t2p_l2036_27cc9f395a_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2038_28969877e9_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2035_adac0e9c46_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2038_28969877e9_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2038_28969877e9_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2038_28969877e9_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_d58cc8437eec.fn____npm_cache_packages_e149b34141797f1bdf_7ca91c3ef7(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2df1a946f3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2df1a946f3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2df1a946f3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2df1a946f3, unit_73e301235121, unit_c28a3c58d23a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2df1a946f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_a as unit_c28a3c58d23a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2df1a946f3 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c28a3c58d23a.fn____npm_cache_packages_e149b34141797f1bdf_7e955ac635(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_c28a3c58d23a.fn____npm_cache_packages_e149b34141797f1bdf_7e955ac635, invoke, clone, state._function_code(unit_c28a3c58d23a.fn____npm_cache_packages_e149b34141797f1bdf_7e955ac635), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:23460", "_lazy", 2.0, "function _lazy(Class, getter) {\n    return new Class({\n        type: \"lazy\",\n        getter,\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
