# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_c81abe22b8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c81abe22b8(state, local_t2p_l148_6d4368a803_0, local_t2p_l149_a3697c3e83_1, local_t2p_l150_e87f8ce08f_2, local_t2p_l151_9fc4f6207a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c81abe22b8"
    if not _by_value:
        local_t2p_l151_9fc4f6207a_3 = local_t2p_l151_9fc4f6207a_3._value if not local_t2p_l151_9fc4f6207a_3._state else local_t2p_l151_9fc4f6207a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c81abe22b8, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_84a57eab5fce, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c81abe22b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_d as unit_84a57eab5fce
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c81abe22b8 = True
    try:
        value_5 = local_t2p_l151_9fc4f6207a_3
        value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_5, True)
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = "object"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = not (value_11)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        local_t2p_l152_3241db987f_14 = value_14
        value_16 = local_t2p_l152_3241db987f_14
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        if value_17:
            value_19 = local_t2p_l152_3241db987f_14
            value_18 = value_19
        else:
            value_20 = local_t2p_l151_9fc4f6207a_3
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_20, value_21, True)
            value_23 = value_22
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
            value_18 = value_24
        value_25 = value_18
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25, True)
        if value_26:
            value_27 = False
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_27,))
            return value_28
        else:
            pass
        value_29 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
        local_t2p_l153_32630c5be0_29 = value_29
        value_31 = local_t2p_l153_32630c5be0_29
        value_32 = "isArray"
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
        value_34 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_31, value_33, True)
        local_t2p_l154_d6377fcd0c_34 = value_34
        value_36 = local_t2p_l153_32630c5be0_29
        value_37 = local_t2p_l154_d6377fcd0c_34
        value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_36, value_37, True)
        local_t2p_l155_a896252f35_38 = value_38
        value_40 = local_t2p_l155_a896252f35_38
        value_41 = local_t2p_l153_32630c5be0_29
        value_42 = local_t2p_l154_d6377fcd0c_34
        value_43 = local_t2p_l151_9fc4f6207a_3
        value_44 = _Cell(value_43)
        value_45 = _Vector([value_44], 1)
        local_t2p_l156_cfe87aebb9_45 = _Cell(value_45)
        value_47 = local_t2p_l156_cfe87aebb9_45
        value_48 = value_47
        value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_40, value_41, value_42, value_48, True)
        value_50 = value_49
        value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_50, True)
        if value_51:
            value_52 = local_t2p_l151_9fc4f6207a_3
            local_t2p_l157_50fb04dc1b_52 = value_52
            value_54 = local_t2p_l157_50fb04dc1b_52
            value_55 = "some"
            value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
            value_57 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_54, value_56, True)
            local_t2p_l158_d72a5b5a82_57 = value_57
            value_59 = local_t2p_l157_50fb04dc1b_52
            value_60 = local_t2p_l158_d72a5b5a82_57
            value_61 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_59, value_60, True)
            local_t2p_l159_6525af1b89_61 = value_61
            value_63 = local_t2p_l159_6525af1b89_61
            value_64 = local_t2p_l157_50fb04dc1b_52
            value_65 = local_t2p_l158_d72a5b5a82_57
            def value_66():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_66()
                return _Function(unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4, invoke, clone, state._function_code(unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4), (state, ))
            value_67 = value_66()
            value_68 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:8247", "containsRef", 1.0, "function containsRef(value) {\n    if (typeof value !== \"object\" || value === null)\n        return false;\n    if (Array.isArray(value))\n        return value.some(containsRef);\n    if (typeof value.$ref === \"string\")\n        return true;\n    return Object.entries(value).some(([key, sub]) => {\n        if (SCHEMA_KEYWORDS.has(key))\n            return containsRef(sub);\n        if (!SCHEMA_MAP_KEYWORDS.has(key) || typeof sub !== \"object\" || sub === null)\n            return false;\n        return Object.values(sub).some(containsRef);\n    });\n}", True, True, value_67, True)
            value_69 = _Cell(value_68)
            value_70 = _Vector([value_69], 1)
            local_t2p_l160_dba3228c45_70 = _Cell(value_70)
            value_72 = local_t2p_l160_dba3228c45_70
            value_73 = value_72
            value_74 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_63, value_64, value_65, value_73, True)
            value_75 = value_74
            return value_75
        else:
            pass
        value_76 = local_t2p_l151_9fc4f6207a_3
        value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_76, "$ref", True)
        value_78 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_77, True)
        value_79 = value_78
        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
        value_81 = "string"
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
        value_83 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_80, value_82, True)
        value_84 = value_83
        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_84,))
        value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_85, True)
        if value_86:
            value_87 = True
            value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_87,))
            return value_88
        else:
            pass
        value_89 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l161_56399994a4_89 = value_89
        value_91 = local_t2p_l161_56399994a4_89
        value_92 = "entries"
        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
        value_94 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_91, value_93, True)
        local_t2p_l162_8080691cd2_94 = value_94
        value_96 = local_t2p_l161_56399994a4_89
        value_97 = local_t2p_l162_8080691cd2_94
        value_98 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_96, value_97, True)
        local_t2p_l163_2b47db7f96_98 = value_98
        value_100 = local_t2p_l163_2b47db7f96_98
        value_101 = local_t2p_l161_56399994a4_89
        value_102 = local_t2p_l162_8080691cd2_94
        value_103 = local_t2p_l151_9fc4f6207a_3
        value_104 = _Cell(value_103)
        value_105 = _Vector([value_104], 1)
        local_t2p_l164_eedf7b2887_105 = _Cell(value_105)
        value_107 = local_t2p_l164_eedf7b2887_105
        value_108 = value_107
        value_109 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_100, value_101, value_102, value_108, True)
        value_110 = value_109
        local_t2p_l165_e9f40e69ab_110 = value_110
        value_112 = local_t2p_l165_e9f40e69ab_110
        value_113 = "some"
        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_113,))
        value_115 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_112, value_114, True)
        local_t2p_l166_17780fbaaa_115 = value_115
        value_117 = local_t2p_l165_e9f40e69ab_110
        value_118 = local_t2p_l166_17780fbaaa_115
        value_119 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_117, value_118, True)
        local_t2p_l167_539316a31d_119 = value_119
        value_121 = local_t2p_l167_539316a31d_119
        value_122 = local_t2p_l165_e9f40e69ab_110
        value_123 = local_t2p_l166_17780fbaaa_115
        def value_124():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_f44f86b2af(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_124()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_f44f86b2af, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_f44f86b2af), (state, ))
        value_125 = value_124()
        value_126 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "([key, sub]) => {\n        if (SCHEMA_KEYWORDS.has(key))\n            return containsRef(sub);\n        if (!SCHEMA_MAP_KEYWORDS.has(key) || typeof sub !== \"object\" || sub === null)\n            return false;\n        return Object.values(sub).some(containsRef);\n    }", False, True, value_125, True)
        value_127 = _Cell(value_126)
        value_128 = _Vector([value_127], 1)
        local_t2p_l168_b0cb593167_128 = _Cell(value_128)
        value_130 = local_t2p_l168_b0cb593167_128
        value_131 = value_130
        value_132 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_121, value_122, value_123, value_131, True)
        value_133 = value_132
        return value_133
        value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_134
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_44b9bc012e = False
def fn____npm_cache_packages_e149b34141797f1bdf_44b9bc012e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_44b9bc012e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_44b9bc012e, unit_c6a971e3d376
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_44b9bc012e:
        from pcc_npm_zod.units.v4.core import registries_6ce8e88ea1 as unit_c6a971e3d376
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_44b9bc012e = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_43669fa668
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f44f86b2af = False
def fn____npm_cache_packages_e149b34141797f1bdf_f44f86b2af(state, local_t2p_l1284_8eb395771a_0, local_t2p_l1285_349f76df3f_1, local_t2p_l1286_6858a65314_2, local_t2p_l1287_6c91ae2312_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f44f86b2af"
    if not _by_value:
        local_t2p_l1284_8eb395771a_0 = local_t2p_l1284_8eb395771a_0._value if not local_t2p_l1284_8eb395771a_0._state else local_t2p_l1284_8eb395771a_0.get()
        local_t2p_l1285_349f76df3f_1 = local_t2p_l1285_349f76df3f_1._value if not local_t2p_l1285_349f76df3f_1._state else local_t2p_l1285_349f76df3f_1.get()
        local_t2p_l1287_6c91ae2312_3 = local_t2p_l1287_6c91ae2312_3._value if not local_t2p_l1287_6c91ae2312_3._state else local_t2p_l1287_6c91ae2312_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f44f86b2af, unit_4dccb6f79061, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f44f86b2af:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_8 as unit_4dccb6f79061
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f44f86b2af = True
    try:
        value_5 = local_t2p_l1287_6c91ae2312_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1284_8eb395771a_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1285_349f76df3f_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1287_6c91ae2312_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_4dccb6f79061.fn____npm_cache_packages_e149b34141797f1bdf_9724905595(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_3b0707b89e(state, local_t2p_l1288_bb17b16ab2_0, local_t2p_l1289_4acf7b4858_1, local_t2p_l1290_1f4f246d68_2, local_t2p_l1291_6c83bfb5c3_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3b0707b89e"
    if not _by_value:
        local_t2p_l1291_6c83bfb5c3_3 = local_t2p_l1291_6c83bfb5c3_3._value if not local_t2p_l1291_6c83bfb5c3_3._state else local_t2p_l1291_6c83bfb5c3_3.get()
    _leaf_result = None
    value_5 = local_t2p_l1291_6c83bfb5c3_3
    _leaf_result = value_5
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_198d139fa5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_198d139fa5(state, local_t2p_l1527_b5c3df7bb0_0, local_t2p_l1528_573427bb05_1, local_t2p_l1529_2cdfe32e2a_2, local_t2p_l1530_bff00b1b89_3, local_t2p_l1531_b5bcb4915c_4, local_t2p_l1532_3de3f6f628_5, local_t2p_l1533_4e7cc570f9_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_198d139fa5"
    if not _by_value:
        local_t2p_l1527_b5c3df7bb0_0 = local_t2p_l1527_b5c3df7bb0_0._value if not local_t2p_l1527_b5c3df7bb0_0._state else local_t2p_l1527_b5c3df7bb0_0.get()
        local_t2p_l1528_573427bb05_1 = local_t2p_l1528_573427bb05_1._value if not local_t2p_l1528_573427bb05_1._state else local_t2p_l1528_573427bb05_1.get()
        local_t2p_l1529_2cdfe32e2a_2 = local_t2p_l1529_2cdfe32e2a_2._value if not local_t2p_l1529_2cdfe32e2a_2._state else local_t2p_l1529_2cdfe32e2a_2.get()
        local_t2p_l1530_bff00b1b89_3 = local_t2p_l1530_bff00b1b89_3._value if not local_t2p_l1530_bff00b1b89_3._state else local_t2p_l1530_bff00b1b89_3.get()
        local_t2p_l1531_b5bcb4915c_4 = local_t2p_l1531_b5bcb4915c_4._value if not local_t2p_l1531_b5bcb4915c_4._state else local_t2p_l1531_b5bcb4915c_4.get()
        local_t2p_l1533_4e7cc570f9_6 = local_t2p_l1533_4e7cc570f9_6._value if not local_t2p_l1533_4e7cc570f9_6._state else local_t2p_l1533_4e7cc570f9_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_198d139fa5, unit_51fda80c043a, unit_e59b7b5ab8ee
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_198d139fa5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_7 as unit_e59b7b5ab8ee
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_198d139fa5 = True
    try:
        value_8 = local_t2p_l1527_b5c3df7bb0_0
        value_9 = local_t2p_l1528_573427bb05_1
        value_10 = local_t2p_l1529_2cdfe32e2a_2
        value_11 = local_t2p_l1533_4e7cc570f9_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1530_bff00b1b89_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1531_b5bcb4915c_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l1533_4e7cc570f9_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = unit_e59b7b5ab8ee.fn____npm_cache_packages_e149b34141797f1bdf_90cdadaa15(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value
