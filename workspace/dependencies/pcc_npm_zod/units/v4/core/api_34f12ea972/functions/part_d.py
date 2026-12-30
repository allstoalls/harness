# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_0d6d845e82 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0d6d845e82(state, local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1, local_t2p_l11_3de17e38ad_2, local_t2p_l12_ce5cecb714_3, local_t2p_l13_7c5e0b83ce_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0d6d845e82"
    if not _by_value:
        local_t2p_l12_ce5cecb714_3 = local_t2p_l12_ce5cecb714_3._value if not local_t2p_l12_ce5cecb714_3._state else local_t2p_l12_ce5cecb714_3.get()
        local_t2p_l13_7c5e0b83ce_4 = local_t2p_l13_7c5e0b83ce_4._value if not local_t2p_l13_7c5e0b83ce_4._state else local_t2p_l13_7c5e0b83ce_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d6d845e82, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5833279ab71, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d6d845e82:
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d6d845e82 = True
    try:
        value_6 = local_t2p_l12_ce5cecb714_3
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
        local_t2p_l14_1e0578a88a_11 = value_11
        value_13 = local_t2p_l14_1e0578a88a_11
        value_14 = "string"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "type", value_15, True)
        value_17 = local_t2p_l14_1e0578a88a_11
        value_18 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_18 = value_18._value if not value_18._state else value_18.get()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_18, True)
        local_t2p_l15_c11a0aeb31_19 = value_19
        value_21 = local_t2p_l15_c11a0aeb31_19
        value_22 = "normalizeParams"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_21, value_23, True)
        local_t2p_l16_0ee134e0ea_24 = value_24
        value_26 = local_t2p_l15_c11a0aeb31_19
        value_27 = local_t2p_l16_0ee134e0ea_24
        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_27, True)
        local_t2p_l17_abcbcd630c_28 = value_28
        value_30 = local_t2p_l17_abcbcd630c_28
        value_31 = local_t2p_l15_c11a0aeb31_19
        value_32 = local_t2p_l16_0ee134e0ea_24
        value_33 = local_t2p_l13_7c5e0b83ce_4
        value_34 = _Cell(value_33)
        value_35 = _Vector([value_34], 1)
        local_t2p_l18_8601e4b9fd_35 = _Cell(value_35)
        value_37 = local_t2p_l18_8601e4b9fd_35
        value_38 = value_37
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_30, value_31, value_32, value_38, True)
        value_40 = value_39
        value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_17, value_40, True)
        value_42 = local_t2p_l14_1e0578a88a_11
        value_43 = value_42
        value_44 = _Cell(value_43)
        value_45 = _Vector([value_44], 1)
        local_t2p_l19_4c1a73dcb3_45 = _Cell(value_45)
        value_47 = local_t2p_l19_4c1a73dcb3_45
        value_48 = value_47
        value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_48, "snapshotChecks", True, True)
        value_50 = _Cell(value_49)
        value_51 = _Vector([value_50], 1)
        local_t2p_l20_414de710bd_51 = _Cell(value_51)
        value_53 = local_t2p_l20_414de710bd_51
        value_54 = value_53
        value_55 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_54, True)
        return value_55
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_56
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dc91eec1ee = False
def fn____npm_cache_packages_e149b34141797f1bdf_dc91eec1ee(state, local_t2p_l297_2848b409cc_0, local_t2p_l298_485020c907_1, local_t2p_l299_75376850f1_2, local_t2p_l300_5837fcac6d_3, local_t2p_l301_ffbfeb1fe0_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dc91eec1ee"
    if not _by_value:
        local_t2p_l300_5837fcac6d_3 = local_t2p_l300_5837fcac6d_3._value if not local_t2p_l300_5837fcac6d_3._state else local_t2p_l300_5837fcac6d_3.get()
        local_t2p_l301_ffbfeb1fe0_4 = local_t2p_l301_ffbfeb1fe0_4._value if not local_t2p_l301_ffbfeb1fe0_4._state else local_t2p_l301_ffbfeb1fe0_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc91eec1ee, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc91eec1ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc91eec1ee = True
    try:
        value_6 = local_t2p_l300_5837fcac6d_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l302_10e8864d93_7 = value_7
        value_9 = local_t2p_l302_10e8864d93_7
        value_10 = "string"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l302_10e8864d93_7
        value_14 = "jwt"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "format", value_15, True)
        value_17 = local_t2p_l302_10e8864d93_7
        value_18 = "string_format"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "check", value_19, True)
        value_21 = local_t2p_l302_10e8864d93_7
        value_22 = False
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "abort", value_23, True)
        value_25 = local_t2p_l302_10e8864d93_7
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_26, True)
        local_t2p_l303_3e82642130_27 = value_27
        value_29 = local_t2p_l303_3e82642130_27
        value_30 = "normalizeParams"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l304_f7bf752b09_32 = value_32
        value_34 = local_t2p_l303_3e82642130_27
        value_35 = local_t2p_l304_f7bf752b09_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l305_b60955803d_36 = value_36
        value_38 = local_t2p_l305_b60955803d_36
        value_39 = local_t2p_l303_3e82642130_27
        value_40 = local_t2p_l304_f7bf752b09_32
        value_41 = local_t2p_l301_ffbfeb1fe0_4
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l306_e215249c92_43 = _Cell(value_43)
        value_45 = local_t2p_l306_e215249c92_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_46, True)
        value_48 = value_47
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_25, value_48, True)
        value_50 = local_t2p_l302_10e8864d93_7
        value_51 = value_50
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l307_165bfd6498_53 = _Cell(value_53)
        value_55 = local_t2p_l307_165bfd6498_53
        value_56 = value_55
        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_56, True)
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_daa150ee23 = False
def fn____npm_cache_packages_e149b34141797f1bdf_daa150ee23(state, local_t2p_l643_9b82357b6d_0, local_t2p_l644_1fb6468999_1, local_t2p_l645_e74e9d1d11_2, local_t2p_l646_9f9576e58c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_daa150ee23"
    if not _by_value:
        local_t2p_l646_9f9576e58c_3 = local_t2p_l646_9f9576e58c_3._value if not local_t2p_l646_9f9576e58c_3._state else local_t2p_l646_9f9576e58c_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_daa150ee23, unit_0cabd0e8d364, unit_73e301235121, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_daa150ee23:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_0 as unit_0cabd0e8d364
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_daa150ee23 = True
    try:
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_7ab8ac6c35(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_7ab8ac6c35, invoke, clone, state._function_code(unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_7ab8ac6c35), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:12871", "_gt", 2.0, "function _gt(value, params) {\n    return new checks.$ZodCheckGreaterThan({\n        check: \"greater_than\",\n        ...util.normalizeParams(params),\n        value,\n        inclusive: false,\n    });\n}", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = 0.0
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l646_9f9576e58c_3
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_11, value_13], 2)
        local_t2p_l647_f7fab69391_14 = _Cell(value_14)
        value_16 = local_t2p_l647_f7fab69391_14
        value_17 = value_16
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_17, "_gt", True, True)
        return value_18
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7f7d268a0b = False
def fn____npm_cache_packages_e149b34141797f1bdf_7f7d268a0b(state, local_t2p_l752_f592c34038_0, local_t2p_l753_373fe7cb50_1, local_t2p_l754_13cbea76dc_2, local_t2p_l755_ee96717f92_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7f7d268a0b"
    if not _by_value:
        local_t2p_l755_ee96717f92_3 = local_t2p_l755_ee96717f92_3._value if not local_t2p_l755_ee96717f92_3._state else local_t2p_l755_ee96717f92_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7f7d268a0b, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf0af30de88f, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7f7d268a0b:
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7f7d268a0b = True
    try:
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_8c89678a12
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_5, True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "$ZodCheckLowerCase", True)
        value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l756_af3588b420_8 = value_8
        value_10 = local_t2p_l756_af3588b420_8
        value_11 = "string_format"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_10, "check", value_12, True)
        value_14 = local_t2p_l756_af3588b420_8
        value_15 = "lowercase"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_14, "format", value_16, True)
        value_18 = local_t2p_l756_af3588b420_8
        value_19 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_19 = value_19._value if not value_19._state else value_19.get()
        value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_19, True)
        local_t2p_l757_7ae637eae5_20 = value_20
        value_22 = local_t2p_l757_7ae637eae5_20
        value_23 = "normalizeParams"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
        local_t2p_l758_dbb6fcd482_25 = value_25
        value_27 = local_t2p_l757_7ae637eae5_20
        value_28 = local_t2p_l758_dbb6fcd482_25
        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
        local_t2p_l759_cb36c8a1f3_29 = value_29
        value_31 = local_t2p_l759_cb36c8a1f3_29
        value_32 = local_t2p_l757_7ae637eae5_20
        value_33 = local_t2p_l758_dbb6fcd482_25
        value_34 = local_t2p_l755_ee96717f92_3
        value_35 = _Cell(value_34)
        value_36 = _Vector([value_35], 1)
        local_t2p_l760_affd952862_36 = _Cell(value_36)
        value_38 = local_t2p_l760_affd952862_36
        value_39 = value_38
        value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_39, True)
        value_41 = value_40
        value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_18, value_41, True)
        value_43 = local_t2p_l756_af3588b420_8
        value_44 = value_43
        value_45 = _Cell(value_44)
        value_46 = _Vector([value_45], 1)
        local_t2p_l761_f1fa3d661f_46 = _Cell(value_46)
        value_48 = local_t2p_l761_f1fa3d661f_46
        value_49 = value_48
        value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_7, value_49, True)
        return value_50
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_51
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4fc17c5544 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4fc17c5544(state, local_t2p_l828_23cbb029ff_0, local_t2p_l829_99e41982d7_1, local_t2p_l830_503ec3ddf1_2, local_t2p_l831_ccd751c3fb_3, local_t2p_l832_11000a4a39_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4fc17c5544"
    if not _by_value:
        local_t2p_l831_ccd751c3fb_3 = local_t2p_l831_ccd751c3fb_3._value if not local_t2p_l831_ccd751c3fb_3._state else local_t2p_l831_ccd751c3fb_3.get()
        local_t2p_l832_11000a4a39_4 = local_t2p_l832_11000a4a39_4._value if not local_t2p_l832_11000a4a39_4._state else local_t2p_l832_11000a4a39_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4fc17c5544, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf0af30de88f, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4fc17c5544:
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4fc17c5544 = True
    try:
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_8c89678a12
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6, True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "$ZodCheckMimeType", True)
        value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l833_1647a4a6e9_9 = value_9
        value_11 = local_t2p_l833_1647a4a6e9_9
        value_12 = "mime_type"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_11, "check", value_13, True)
        value_15 = local_t2p_l833_1647a4a6e9_9
        value_16 = local_t2p_l831_ccd751c3fb_3
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_15, "mime", value_16, True)
        value_18 = local_t2p_l833_1647a4a6e9_9
        value_19 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_19 = value_19._value if not value_19._state else value_19.get()
        value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_19, True)
        local_t2p_l834_20f6b72b5c_20 = value_20
        value_22 = local_t2p_l834_20f6b72b5c_20
        value_23 = "normalizeParams"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
        local_t2p_l835_11a38ffe53_25 = value_25
        value_27 = local_t2p_l834_20f6b72b5c_20
        value_28 = local_t2p_l835_11a38ffe53_25
        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
        local_t2p_l836_70b0063153_29 = value_29
        value_31 = local_t2p_l836_70b0063153_29
        value_32 = local_t2p_l834_20f6b72b5c_20
        value_33 = local_t2p_l835_11a38ffe53_25
        value_34 = local_t2p_l832_11000a4a39_4
        value_35 = _Cell(value_34)
        value_36 = _Vector([value_35], 1)
        local_t2p_l837_b176fe1916_36 = _Cell(value_36)
        value_38 = local_t2p_l837_b176fe1916_36
        value_39 = value_38
        value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_39, True)
        value_41 = value_40
        value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_18, value_41, True)
        value_43 = local_t2p_l833_1647a4a6e9_9
        value_44 = value_43
        value_45 = _Cell(value_44)
        value_46 = _Vector([value_45], 1)
        local_t2p_l838_d87e7a1018_46 = _Cell(value_46)
        value_48 = local_t2p_l838_d87e7a1018_46
        value_49 = value_48
        value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_8, value_49, True)
        return value_50
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_51
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_24e6780948 = False
def fn____npm_cache_packages_e149b34141797f1bdf_24e6780948(state, local_t2p_l1196_a0afc2fcaa_0, local_t2p_l1197_7d28133d04_1, local_t2p_l1198_5d4ea10ee2_2, local_t2p_l1199_490996e109_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_24e6780948"
    if not _by_value:
        local_t2p_l1199_490996e109_3 = local_t2p_l1199_490996e109_3._value if not local_t2p_l1199_490996e109_3._state else local_t2p_l1199_490996e109_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_24e6780948, unit_0cabd0e8d364, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c28a3c58d23a, unit_cf0af30de88f, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_24e6780948:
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
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_a as unit_c28a3c58d23a
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_24e6780948 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ch", False, True)
        local_t2p_l1200_450631a926_5 = value_5
        value_7 = local_t2p_l1200_450631a926_5
        value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_8c89678a12
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_8, True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "$ZodCheck", True)
        value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1201_bfcf2f5176_11 = value_11
        value_13 = local_t2p_l1201_bfcf2f5176_11
        value_14 = "describe"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "check", value_15, True)
        value_17 = local_t2p_l1201_bfcf2f5176_11
        value_18 = value_17
        value_19 = _Cell(value_18)
        value_20 = _Vector([value_19], 1)
        local_t2p_l1202_1dbed34ea7_20 = _Cell(value_20)
        value_22 = local_t2p_l1202_1dbed34ea7_20
        value_23 = value_22
        value_24 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_10, value_23, True)
        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_24, True)
        value_26 = local_t2p_l1200_450631a926_5
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26, True)
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "_zod", True)
        local_t2p_l1203_39f90e2dc3_28 = value_28
        value_30 = "onattach"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        local_t2p_l1204_5d71d4aaad_31 = value_31
        value_33 = local_t2p_l1199_490996e109_3
        value_34 = _Cell(value_33)
        def value_35(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_1ac1db9813(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_36 = capture0._value if not capture0._state else capture0.get()
                value_37 = _storage._copy_e18b50ad06c684(value_36, True)
                value_38 = _Cell(value_37)
                return value_35(value_38)
            return _Function(unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_1ac1db9813, invoke, clone, state._function_code(unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_1ac1db9813), (state, capture0,))
        value_39 = value_35(value_34)
        value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(inst) => {\n            const existing = registries.globalRegistry.get(inst) ?? {};\n            registries.globalRegistry.add(inst, { ...existing, description });\n        }", False, True, value_39, True)
        value_41 = _Cell(value_40)
        value_42 = _Vector([value_41], 1)
        local_t2p_l1205_51ff5ca962_42 = _Cell(value_42)
        value_44 = local_t2p_l1205_51ff5ca962_42
        value_45 = value_44
        value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_45, True)
        local_t2p_l1206_497353d60a_46 = value_46
        value_48 = local_t2p_l1203_39f90e2dc3_28
        value_49 = local_t2p_l1204_5d71d4aaad_31
        value_50 = local_t2p_l1206_497353d60a_46
        value_51 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_48, value_49, value_50, True, True)
        value_52 = local_t2p_l1206_497353d60a_46
        value_53 = value_52
        value_54 = value_53
        value_55 = local_t2p_l1200_450631a926_5
        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55, True)
        value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_56, "_zod", True)
        local_t2p_l1207_58134b0d4f_57 = value_57
        value_59 = "check"
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
        local_t2p_l1208_bb5100fe78_60 = value_60
        def value_62():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c28a3c58d23a.fn____npm_cache_packages_e149b34141797f1bdf_9a8b6897a8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_62()
            return _Function(unit_c28a3c58d23a.fn____npm_cache_packages_e149b34141797f1bdf_9a8b6897a8, invoke, clone, state._function_code(unit_c28a3c58d23a.fn____npm_cache_packages_e149b34141797f1bdf_9a8b6897a8), (state, ))
        value_63 = value_62()
        value_64 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "() => { }", False, True, value_63, True)
        local_t2p_l1209_2e2e786e38_64 = value_64
        value_66 = local_t2p_l1207_58134b0d4f_57
        value_67 = local_t2p_l1208_bb5100fe78_60
        value_68 = local_t2p_l1209_2e2e786e38_64
        value_69 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_66, value_67, value_68, True, True)
        value_70 = local_t2p_l1209_2e2e786e38_64
        value_71 = value_70
        value_72 = value_71
        value_73 = local_t2p_l1200_450631a926_5
        value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73, True)
        return value_74
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_75
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8061f6bfbe = False
def fn____npm_cache_packages_e149b34141797f1bdf_8061f6bfbe(state, local_t2p_l1415_7f79b0c548_0, local_t2p_l1416_b1b9360b0e_1, local_t2p_l1417_99a0287a9e_2, local_t2p_l1418_902e7ed3e9_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8061f6bfbe"
    if not _by_value:
        local_t2p_l1415_7f79b0c548_0 = local_t2p_l1415_7f79b0c548_0._value if not local_t2p_l1415_7f79b0c548_0._state else local_t2p_l1415_7f79b0c548_0.get()
        local_t2p_l1416_b1b9360b0e_1 = local_t2p_l1416_b1b9360b0e_1._value if not local_t2p_l1416_b1b9360b0e_1._state else local_t2p_l1416_b1b9360b0e_1.get()
        local_t2p_l1418_902e7ed3e9_3 = local_t2p_l1418_902e7ed3e9_3._value if not local_t2p_l1418_902e7ed3e9_3._state else local_t2p_l1418_902e7ed3e9_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8061f6bfbe, unit_51fda80c043a, unit_5f2b0be46afa
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8061f6bfbe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_7 as unit_5f2b0be46afa
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8061f6bfbe = True
    try:
        value_5 = local_t2p_l1416_b1b9360b0e_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1418_902e7ed3e9_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1415_7f79b0c548_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1418_902e7ed3e9_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1418_902e7ed3e9_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_3c3069fee3(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9a3cd11254 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9a3cd11254(state, local_t2p_l1528_573427bb05_0, local_t2p_l1529_2cdfe32e2a_1, local_t2p_l1530_bff00b1b89_2, local_t2p_l1531_b5bcb4915c_3, local_t2p_l1532_3de3f6f628_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9a3cd11254"
    if not _by_value:
        local_t2p_l1528_573427bb05_0 = local_t2p_l1528_573427bb05_0._value if not local_t2p_l1528_573427bb05_0._state else local_t2p_l1528_573427bb05_0.get()
        local_t2p_l1529_2cdfe32e2a_1 = local_t2p_l1529_2cdfe32e2a_1._value if not local_t2p_l1529_2cdfe32e2a_1._state else local_t2p_l1529_2cdfe32e2a_1.get()
        local_t2p_l1530_bff00b1b89_2 = local_t2p_l1530_bff00b1b89_2._value if not local_t2p_l1530_bff00b1b89_2._state else local_t2p_l1530_bff00b1b89_2.get()
        local_t2p_l1532_3de3f6f628_4 = local_t2p_l1532_3de3f6f628_4._value if not local_t2p_l1532_3de3f6f628_4._state else local_t2p_l1532_3de3f6f628_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9a3cd11254, unit_135e0e8c269b, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9a3cd11254:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_b as unit_135e0e8c269b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9a3cd11254 = True
    try:
        value_6 = local_t2p_l1528_573427bb05_0
        value_7 = local_t2p_l1532_3de3f6f628_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1529_2cdfe32e2a_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1530_bff00b1b89_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1532_3de3f6f628_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_135e0e8c269b.fn____npm_cache_packages_e149b34141797f1bdf_914133714f(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dadf63ffea = False
def fn____npm_cache_packages_e149b34141797f1bdf_dadf63ffea(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dadf63ffea"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dadf63ffea, unit_75a29e424bc1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dadf63ffea:
        from pcc_npm_zod.units.v4.core import api_34f12ea972 as unit_75a29e424bc1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dadf63ffea = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_7f2f5ed3bb
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1d48a5158b = False
def fn____npm_cache_packages_e149b34141797f1bdf_1d48a5158b(state, local_t2p_l1647_caa9f391ae_0, local_t2p_l1648_8c5590b543_1, local_t2p_l1649_35b3f8847f_2, local_t2p_l1650_2056037574_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1d48a5158b"
    if not _by_value:
        local_t2p_l1647_caa9f391ae_0 = local_t2p_l1647_caa9f391ae_0._value if not local_t2p_l1647_caa9f391ae_0._state else local_t2p_l1647_caa9f391ae_0.get()
        local_t2p_l1648_8c5590b543_1 = local_t2p_l1648_8c5590b543_1._value if not local_t2p_l1648_8c5590b543_1._state else local_t2p_l1648_8c5590b543_1.get()
        local_t2p_l1650_2056037574_3 = local_t2p_l1650_2056037574_3._value if not local_t2p_l1650_2056037574_3._state else local_t2p_l1650_2056037574_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d48a5158b, unit_51fda80c043a, unit_c155941f91e8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d48a5158b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_8 as unit_c155941f91e8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d48a5158b = True
    try:
        value_5 = local_t2p_l1648_8c5590b543_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1650_2056037574_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1647_caa9f391ae_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1650_2056037574_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1650_2056037574_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_c155941f91e8.fn____npm_cache_packages_e149b34141797f1bdf_f8bef4c2bd(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_030186a41e = False
def fn____npm_cache_packages_e149b34141797f1bdf_030186a41e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_030186a41e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_030186a41e, unit_73e301235121, unit_d83b3a878cfc
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_030186a41e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_6 as unit_d83b3a878cfc
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_030186a41e = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d83b3a878cfc.fn____npm_cache_packages_e149b34141797f1bdf_cf0031120e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_d83b3a878cfc.fn____npm_cache_packages_e149b34141797f1bdf_cf0031120e, invoke, clone, state._function_code(unit_d83b3a878cfc.fn____npm_cache_packages_e149b34141797f1bdf_cf0031120e), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:1629", "_uuidv6", 2.0, "function _uuidv6(Class, params) {\n    return new Class({\n        type: \"string\",\n        format: \"uuid\",\n        check: \"string_format\",\n        abort: false,\n        version: \"v6\",\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8ebb294d49 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8ebb294d49(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8ebb294d49"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ebb294d49, unit_73e301235121, unit_d58cc8437eec
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ebb294d49:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_1 as unit_d58cc8437eec
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ebb294d49 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d58cc8437eec.fn____npm_cache_packages_e149b34141797f1bdf_a62c3baf1d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_d58cc8437eec.fn____npm_cache_packages_e149b34141797f1bdf_a62c3baf1d, invoke, clone, state._function_code(unit_d58cc8437eec.fn____npm_cache_packages_e149b34141797f1bdf_a62c3baf1d), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:4272", "_ipv4", 2.0, "function _ipv4(Class, params) {\n    return new Class({\n        type: \"string\",\n        format: \"ipv4\",\n        check: \"string_format\",\n        abort: false,\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f6ce97b26f = False
def fn____npm_cache_packages_e149b34141797f1bdf_f6ce97b26f(state, local_t2p_l1715_87f095d5a5_0, local_t2p_l1716_01c8f5e0f8_1, local_t2p_l1717_aa343da678_2, local_t2p_l1718_b778939fb9_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f6ce97b26f"
    if not _by_value:
        local_t2p_l1715_87f095d5a5_0 = local_t2p_l1715_87f095d5a5_0._value if not local_t2p_l1715_87f095d5a5_0._state else local_t2p_l1715_87f095d5a5_0.get()
        local_t2p_l1716_01c8f5e0f8_1 = local_t2p_l1716_01c8f5e0f8_1._value if not local_t2p_l1716_01c8f5e0f8_1._state else local_t2p_l1716_01c8f5e0f8_1.get()
        local_t2p_l1718_b778939fb9_3 = local_t2p_l1718_b778939fb9_3._value if not local_t2p_l1718_b778939fb9_3._state else local_t2p_l1718_b778939fb9_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f6ce97b26f, unit_51fda80c043a, unit_c28a3c58d23a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f6ce97b26f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_a as unit_c28a3c58d23a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f6ce97b26f = True
    try:
        value_5 = local_t2p_l1716_01c8f5e0f8_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1718_b778939fb9_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1715_87f095d5a5_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1718_b778939fb9_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1718_b778939fb9_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_c28a3c58d23a.fn____npm_cache_packages_e149b34141797f1bdf_a36223140c(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d821bb0e55 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d821bb0e55(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d821bb0e55"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d821bb0e55, unit_73e301235121, unit_d83b3a878cfc
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d821bb0e55:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_6 as unit_d83b3a878cfc
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d821bb0e55 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d83b3a878cfc.fn____npm_cache_packages_e149b34141797f1bdf_a1fcc30320(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_d83b3a878cfc.fn____npm_cache_packages_e149b34141797f1bdf_a1fcc30320, invoke, clone, state._function_code(unit_d83b3a878cfc.fn____npm_cache_packages_e149b34141797f1bdf_a1fcc30320), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:7570", "_isoTime", 2.0, "function _isoTime(Class, params) {\n    return new Class({\n        type: \"string\",\n        format: \"time\",\n        check: \"string_format\",\n        precision: null,\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_82388d2581 = False
def fn____npm_cache_packages_e149b34141797f1bdf_82388d2581(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_82388d2581"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_82388d2581, unit_73e301235121, unit_7841458abb62
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_82388d2581:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_4 as unit_7841458abb62
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_82388d2581 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_7841458abb62.fn____npm_cache_packages_e149b34141797f1bdf_81bf733c36(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_7841458abb62.fn____npm_cache_packages_e149b34141797f1bdf_81bf733c36, invoke, clone, state._function_code(unit_7841458abb62.fn____npm_cache_packages_e149b34141797f1bdf_81bf733c36), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:8043", "_number", 2.0, "function _number(Class, params) {\n    return new Class(snapshotChecks({ type: \"number\", checks: [], ...util.normalizeParams(params) }));\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_527c2ca4e7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_527c2ca4e7(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_527c2ca4e7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_527c2ca4e7, unit_73e301235121, unit_c67d7eb9eeb9
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_527c2ca4e7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_f as unit_c67d7eb9eeb9
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_527c2ca4e7 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c67d7eb9eeb9.fn____npm_cache_packages_e149b34141797f1bdf_d8d3da5caf(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_c67d7eb9eeb9.fn____npm_cache_packages_e149b34141797f1bdf_d8d3da5caf, invoke, clone, state._function_code(unit_c67d7eb9eeb9.fn____npm_cache_packages_e149b34141797f1bdf_d8d3da5caf), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:10333", "_int64", 2.0, "function _int64(Class, params) {\n    return new Class({\n        type: \"bigint\",\n        check: \"bigint_format\",\n        abort: false,\n        format: \"int64\",\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_165fe054e7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_165fe054e7(state, local_t2p_l1803_f4c2f3757b_0, local_t2p_l1804_e97a3c71a2_1, local_t2p_l1805_e6b1443515_2, local_t2p_l1806_b3808705ac_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_165fe054e7"
    if not _by_value:
        local_t2p_l1803_f4c2f3757b_0 = local_t2p_l1803_f4c2f3757b_0._value if not local_t2p_l1803_f4c2f3757b_0._state else local_t2p_l1803_f4c2f3757b_0.get()
        local_t2p_l1804_e97a3c71a2_1 = local_t2p_l1804_e97a3c71a2_1._value if not local_t2p_l1804_e97a3c71a2_1._state else local_t2p_l1804_e97a3c71a2_1.get()
        local_t2p_l1806_b3808705ac_3 = local_t2p_l1806_b3808705ac_3._value if not local_t2p_l1806_b3808705ac_3._state else local_t2p_l1806_b3808705ac_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_165fe054e7, unit_51fda80c043a, unit_5f2b0be46afa
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_165fe054e7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_7 as unit_5f2b0be46afa
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_165fe054e7 = True
    try:
        value_5 = local_t2p_l1804_e97a3c71a2_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1806_b3808705ac_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1803_f4c2f3757b_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1806_b3808705ac_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1806_b3808705ac_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_14999ee2f9(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_13419ea94a = False
def fn____npm_cache_packages_e149b34141797f1bdf_13419ea94a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_13419ea94a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_13419ea94a, unit_73e301235121, unit_c67d7eb9eeb9
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_13419ea94a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_f as unit_c67d7eb9eeb9
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_13419ea94a = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c67d7eb9eeb9.fn____npm_cache_packages_e149b34141797f1bdf_4a7d38cfe5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_c67d7eb9eeb9.fn____npm_cache_packages_e149b34141797f1bdf_4a7d38cfe5, invoke, clone, state._function_code(unit_c67d7eb9eeb9.fn____npm_cache_packages_e149b34141797f1bdf_4a7d38cfe5), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:10817", "_symbol", 2.0, "function _symbol(Class, params) {\n    return new Class({\n        type: \"symbol\",\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_73f32e19cc = False
def fn____npm_cache_packages_e149b34141797f1bdf_73f32e19cc(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_73f32e19cc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_73f32e19cc, unit_73e301235121, unit_c5833279ab71
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_73f32e19cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_2 as unit_c5833279ab71
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_73f32e19cc = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c5833279ab71.fn____npm_cache_packages_e149b34141797f1bdf_864d09a02d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_c5833279ab71.fn____npm_cache_packages_e149b34141797f1bdf_864d09a02d, invoke, clone, state._function_code(unit_c5833279ab71.fn____npm_cache_packages_e149b34141797f1bdf_864d09a02d), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:12199", "_nan", 2.0, "function _nan(Class, params) {\n    return new Class({\n        type: \"nan\",\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_09fffec2f7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_09fffec2f7(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_09fffec2f7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_09fffec2f7, unit_73e301235121, unit_ee3ad2c3b464
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_09fffec2f7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_3 as unit_ee3ad2c3b464
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_09fffec2f7 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_ee3ad2c3b464.fn____npm_cache_packages_e149b34141797f1bdf_0376280c63(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_ee3ad2c3b464.fn____npm_cache_packages_e149b34141797f1bdf_0376280c63, invoke, clone, state._function_code(unit_ee3ad2c3b464.fn____npm_cache_packages_e149b34141797f1bdf_0376280c63), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:13398", "_positive", 1.0, "function _positive(params) {\n    return _gt(0, params);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a85a8dc3be = False
def fn____npm_cache_packages_e149b34141797f1bdf_a85a8dc3be(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a85a8dc3be"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a85a8dc3be, unit_73e301235121, unit_997d38d68e54
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a85a8dc3be:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_c as unit_997d38d68e54
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a85a8dc3be = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_79a786f41d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_79a786f41d, invoke, clone, state._function_code(unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_79a786f41d), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:15272", "_regex", 2.0, "function _regex(pattern, params) {\n    return new checks.$ZodCheckRegex({\n        check: \"string_format\",\n        format: \"regex\",\n        ...util.normalizeParams(params),\n        pattern,\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8749cc14c6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8749cc14c6(state, local_t2p_l1903_468bfb5cb5_0, local_t2p_l1904_b6d0284e8d_1, local_t2p_l1905_5545156cf8_2, local_t2p_l1906_a90da381cf_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8749cc14c6"
    if not _by_value:
        local_t2p_l1903_468bfb5cb5_0 = local_t2p_l1903_468bfb5cb5_0._value if not local_t2p_l1903_468bfb5cb5_0._state else local_t2p_l1903_468bfb5cb5_0.get()
        local_t2p_l1904_b6d0284e8d_1 = local_t2p_l1904_b6d0284e8d_1._value if not local_t2p_l1904_b6d0284e8d_1._state else local_t2p_l1904_b6d0284e8d_1.get()
        local_t2p_l1906_a90da381cf_3 = local_t2p_l1906_a90da381cf_3._value if not local_t2p_l1906_a90da381cf_3._state else local_t2p_l1906_a90da381cf_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8749cc14c6, unit_51fda80c043a, unit_a47092e9b420
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8749cc14c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_5 as unit_a47092e9b420
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8749cc14c6 = True
    try:
        value_5 = local_t2p_l1904_b6d0284e8d_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1906_a90da381cf_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1903_468bfb5cb5_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1906_a90da381cf_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1906_a90da381cf_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_a47092e9b420.fn____npm_cache_packages_e149b34141797f1bdf_ffec7b131f(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2cbf108c4e = False
def fn____npm_cache_packages_e149b34141797f1bdf_2cbf108c4e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2cbf108c4e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2cbf108c4e, unit_73e301235121, unit_a47092e9b420
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2cbf108c4e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_5 as unit_a47092e9b420
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2cbf108c4e = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a47092e9b420.fn____npm_cache_packages_e149b34141797f1bdf_bff234343a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_a47092e9b420.fn____npm_cache_packages_e149b34141797f1bdf_bff234343a, invoke, clone, state._function_code(unit_a47092e9b420.fn____npm_cache_packages_e149b34141797f1bdf_bff234343a), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:18701", "_discriminatedUnion", 4.0, "function _discriminatedUnion(Class, discriminator, options, params) {\n    return new Class({\n        type: \"union\",\n        options: options,\n        discriminator,\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6e6920c5b1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6e6920c5b1(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6e6920c5b1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e6920c5b1, unit_135e0e8c269b, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e6920c5b1:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_b as unit_135e0e8c269b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e6920c5b1 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_135e0e8c269b.fn____npm_cache_packages_e149b34141797f1bdf_e58a9456fc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_135e0e8c269b.fn____npm_cache_packages_e149b34141797f1bdf_e58a9456fc, invoke, clone, state._function_code(unit_135e0e8c269b.fn____npm_cache_packages_e149b34141797f1bdf_e58a9456fc), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:21026", "_nativeEnum", 3.0, "function _nativeEnum(Class, entries, params) {\n    return new Class({\n        type: \"enum\",\n        entries,\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8c364095f5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8c364095f5(state, local_t2p_l1999_8519d420e3_0, local_t2p_l2000_20f210833c_1, local_t2p_l2001_7ef093e21e_2, local_t2p_l2002_46b133a14b_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8c364095f5"
    if not _by_value:
        local_t2p_l1999_8519d420e3_0 = local_t2p_l1999_8519d420e3_0._value if not local_t2p_l1999_8519d420e3_0._state else local_t2p_l1999_8519d420e3_0.get()
        local_t2p_l2000_20f210833c_1 = local_t2p_l2000_20f210833c_1._value if not local_t2p_l2000_20f210833c_1._state else local_t2p_l2000_20f210833c_1.get()
        local_t2p_l2002_46b133a14b_3 = local_t2p_l2002_46b133a14b_3._value if not local_t2p_l2002_46b133a14b_3._state else local_t2p_l2002_46b133a14b_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c364095f5, unit_51fda80c043a, unit_c155941f91e8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c364095f5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_8 as unit_c155941f91e8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c364095f5 = True
    try:
        value_5 = local_t2p_l2000_20f210833c_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2002_46b133a14b_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1999_8519d420e3_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2002_46b133a14b_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2002_46b133a14b_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_c155941f91e8.fn____npm_cache_packages_e149b34141797f1bdf_4095c165cd(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0f59a7ee6f = False
def fn____npm_cache_packages_e149b34141797f1bdf_0f59a7ee6f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0f59a7ee6f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0f59a7ee6f, unit_73e301235121, unit_ee3ad2c3b464
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0f59a7ee6f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_3 as unit_ee3ad2c3b464
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0f59a7ee6f = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_ee3ad2c3b464.fn____npm_cache_packages_e149b34141797f1bdf_4f7ba82e9b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_ee3ad2c3b464.fn____npm_cache_packages_e149b34141797f1bdf_4f7ba82e9b, invoke, clone, state._function_code(unit_ee3ad2c3b464.fn____npm_cache_packages_e149b34141797f1bdf_4f7ba82e9b), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:22702", "_catch", 3.0, "function _catch(Class, innerType, catchValue) {\n    return new Class({\n        type: \"catch\",\n        innerType,\n        catchValue: (typeof catchValue === \"function\" ? catchValue : util.constantCatch(catchValue)),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f699db29c3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f699db29c3(state, local_t2p_l2043_6d6c4dfcc7_0, local_t2p_l2044_452e0118f2_1, local_t2p_l2045_ad1b40c91f_2, local_t2p_l2046_ee3d8f2565_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f699db29c3"
    if not _by_value:
        local_t2p_l2043_6d6c4dfcc7_0 = local_t2p_l2043_6d6c4dfcc7_0._value if not local_t2p_l2043_6d6c4dfcc7_0._state else local_t2p_l2043_6d6c4dfcc7_0.get()
        local_t2p_l2044_452e0118f2_1 = local_t2p_l2044_452e0118f2_1._value if not local_t2p_l2044_452e0118f2_1._state else local_t2p_l2044_452e0118f2_1.get()
        local_t2p_l2046_ee3d8f2565_3 = local_t2p_l2046_ee3d8f2565_3._value if not local_t2p_l2046_ee3d8f2565_3._state else local_t2p_l2046_ee3d8f2565_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f699db29c3, unit_51fda80c043a, unit_c28a3c58d23a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f699db29c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_a as unit_c28a3c58d23a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f699db29c3 = True
    try:
        value_5 = local_t2p_l2044_452e0118f2_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2046_ee3d8f2565_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2043_6d6c4dfcc7_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2046_ee3d8f2565_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2046_ee3d8f2565_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_c28a3c58d23a.fn____npm_cache_packages_e149b34141797f1bdf_3c9bc81399(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value
