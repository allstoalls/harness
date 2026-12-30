# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_a7b27c44a1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a7b27c44a1(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a7b27c44a1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a7b27c44a1, unit_00eb3e0eb282
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a7b27c44a1:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a7b27c44a1 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e2436104be
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9724905595 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9724905595(state, local_t2p_l1251_5e5d7c8318_0, local_t2p_l1252_ccf57baf2e_1, local_t2p_l1253_e44fae6421_2, local_t2p_l1254_322aa9bc6c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9724905595"
    if not _by_value:
        local_t2p_l1254_322aa9bc6c_3 = local_t2p_l1254_322aa9bc6c_3._value if not local_t2p_l1254_322aa9bc6c_3._state else local_t2p_l1254_322aa9bc6c_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9724905595, unit_2b3d16df7014, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_84a57eab5fce, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9724905595:
        from pcc_npm_zod.units.v4.classic import from_json_schema_3cc29ff9e8 as unit_2b3d16df7014
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_d as unit_84a57eab5fce
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9724905595 = True
    try:
        value_5 = local_t2p_l1254_322aa9bc6c_3
        value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_5, True)
        local_t2p_l1255_7c2e749da2_6 = value_6
        local_t2p_l1256_db7b8302ba_7 = _Cell(None, False)
        value_9 = None
        try:
            try:
                value_11 = local_t2p_l1255_7c2e749da2_6
                value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_11, 0.0, True)
                local_t2p_l1256_db7b8302ba_7._value = value_12
                local_t2p_l1256_db7b8302ba_7._state = 0
            except _Thrown as value_10:
                if value_10.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1257_e4bec27cc2_12 = _Cell(value_10.value)
                    value_14 = None
                    try:
                        try:
                            def value_16():
                                nonlocal local_t2p_l1254_322aa9bc6c_3
                                value_17 = None
                                try:
                                    try:
                                        value_19 = local_t2p_l1255_7c2e749da2_6
                                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_19, True)
                                    except _Thrown as value_18:
                                        if value_18.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l1258_ee2b8dadb8_20 = _Cell(value_18.value)
                                        else:
                                            raise
                                except BaseException as value_18:
                                    value_17 = value_18
                                if not isinstance(value_17, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_17):
                                            pass
                                    except BaseException as value_18:
                                        value_17 = value_18
                                if value_17 is not None:
                                    raise value_17
                            value_16()
                        except _Thrown as value_15:
                            if value_15.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l1259_a8d27df13c_21 = _Cell(value_15.value)
                            else:
                                raise
                    except BaseException as value_15:
                        value_14 = value_15
                    if not isinstance(value_14, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_14):
                                pass
                        except BaseException as value_15:
                            value_14 = value_15
                    if value_14 is not None:
                        raise value_14
                    value_23 = local_t2p_l1257_e4bec27cc2_12._value if not local_t2p_l1257_e4bec27cc2_12._state else local_t2p_l1257_e4bec27cc2_12.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_23, True)
                else:
                    raise
        except BaseException as value_10:
            value_9 = value_10
        if not isinstance(value_9, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_9):
                    pass
            except BaseException as value_10:
                value_9 = value_10
        if value_9 is not None:
            raise value_9
        value_24 = local_t2p_l1256_db7b8302ba_7._value if not local_t2p_l1256_db7b8302ba_7._state else local_t2p_l1256_db7b8302ba_7.get()
        value_25 = value_24
        local_t2p_l1260_54ede439a7_25 = value_25
        local_t2p_l1261_b8de300dd3_26 = _Cell(None, False)
        value_28 = None
        try:
            try:
                value_30 = local_t2p_l1255_7c2e749da2_6
                value_31 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_30, 1.0, True)
                local_t2p_l1261_b8de300dd3_26._value = value_31
                local_t2p_l1261_b8de300dd3_26._state = 0
            except _Thrown as value_29:
                if value_29.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1262_54f2257155_31 = _Cell(value_29.value)
                    value_33 = None
                    try:
                        try:
                            def value_35():
                                nonlocal local_t2p_l1254_322aa9bc6c_3
                                value_36 = None
                                try:
                                    try:
                                        value_38 = local_t2p_l1255_7c2e749da2_6
                                        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_38, True)
                                    except _Thrown as value_37:
                                        if value_37.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l1263_ded13b6c2a_39 = _Cell(value_37.value)
                                        else:
                                            raise
                                except BaseException as value_37:
                                    value_36 = value_37
                                if not isinstance(value_36, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_36):
                                            pass
                                    except BaseException as value_37:
                                        value_36 = value_37
                                if value_36 is not None:
                                    raise value_36
                            value_35()
                        except _Thrown as value_34:
                            if value_34.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l1264_205ab2dc4c_40 = _Cell(value_34.value)
                            else:
                                raise
                    except BaseException as value_34:
                        value_33 = value_34
                    if not isinstance(value_33, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_33):
                                pass
                        except BaseException as value_34:
                            value_33 = value_34
                    if value_33 is not None:
                        raise value_33
                    value_42 = local_t2p_l1262_54f2257155_31._value if not local_t2p_l1262_54f2257155_31._state else local_t2p_l1262_54f2257155_31.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_42, True)
                else:
                    raise
        except BaseException as value_29:
            value_28 = value_29
        if not isinstance(value_28, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_28):
                    pass
            except BaseException as value_29:
                value_28 = value_29
        if value_28 is not None:
            raise value_28
        value_43 = local_t2p_l1261_b8de300dd3_26._value if not local_t2p_l1261_b8de300dd3_26._state else local_t2p_l1261_b8de300dd3_26.get()
        value_44 = value_43
        local_t2p_l1265_ed8f8ec145_44 = value_44
        value_46 = local_t2p_l1255_7c2e749da2_6
        value_47 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_46, 2.0, True)
        value_48 = state.global____npm_cache_packages_e149b34141797f1bdf_b4ee6cc531
        value_48 = value_48._value if not value_48._state else value_48.get()
        value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_48, "SCHEMA_KEYWORDS", True)
        local_t2p_l1266_4b898b4f34_49 = value_49
        value_51 = local_t2p_l1266_4b898b4f34_49
        value_52 = "has"
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
        value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_51, value_53, True)
        local_t2p_l1267_d33e6ac9cb_54 = value_54
        value_56 = local_t2p_l1266_4b898b4f34_49
        value_57 = local_t2p_l1267_d33e6ac9cb_54
        value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_56, value_57, True)
        local_t2p_l1268_099379b84d_58 = value_58
        value_60 = local_t2p_l1268_099379b84d_58
        value_61 = local_t2p_l1266_4b898b4f34_49
        value_62 = local_t2p_l1267_d33e6ac9cb_54
        value_63 = local_t2p_l1260_54ede439a7_25
        value_64 = _Cell(value_63)
        value_65 = _Vector([value_64], 1)
        local_t2p_l1269_3d3f5a42c0_65 = _Cell(value_65)
        value_67 = local_t2p_l1269_3d3f5a42c0_65
        value_68 = value_67
        value_69 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_60, value_61, value_62, value_68, True)
        value_70 = value_69
        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_70, True)
        if value_71:
            def value_72():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_72()
                return _Function(unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4, invoke, clone, state._function_code(unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4), (state, ))
            value_73 = value_72()
            value_74 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:8247", "containsRef", 1.0, "function containsRef(value) {\n    if (typeof value !== \"object\" || value === null)\n        return false;\n    if (Array.isArray(value))\n        return value.some(containsRef);\n    if (typeof value.$ref === \"string\")\n        return true;\n    return Object.entries(value).some(([key, sub]) => {\n        if (SCHEMA_KEYWORDS.has(key))\n            return containsRef(sub);\n        if (!SCHEMA_MAP_KEYWORDS.has(key) || typeof sub !== \"object\" || sub === null)\n            return false;\n        return Object.values(sub).some(containsRef);\n    });\n}", True, True, value_73, True)
            value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_76 = local_t2p_l1265_ed8f8ec145_44
            value_77 = _Cell(value_76)
            value_78 = _Vector([value_77], 1)
            local_t2p_l1270_8ea8a6f395_78 = _Cell(value_78)
            value_80 = local_t2p_l1270_8ea8a6f395_78
            value_81 = value_80
            value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_74, value_75, value_81, "containsRef", True, True)
            raise _Return(value_82)
        else:
            pass
        value_83 = state.global____npm_cache_packages_e149b34141797f1bdf_00bcc7a5ea
        value_83 = value_83._value if not value_83._state else value_83.get()
        value_84 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_83, "SCHEMA_MAP_KEYWORDS", True)
        local_t2p_l1271_b9456dd8da_84 = value_84
        value_86 = local_t2p_l1271_b9456dd8da_84
        value_87 = "has"
        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
        value_89 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_86, value_88, True)
        local_t2p_l1272_9f2f24446b_89 = value_89
        value_91 = local_t2p_l1271_b9456dd8da_84
        value_92 = local_t2p_l1272_9f2f24446b_89
        value_93 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_91, value_92, True)
        local_t2p_l1273_f9a4ae6046_93 = value_93
        value_95 = local_t2p_l1273_f9a4ae6046_93
        value_96 = local_t2p_l1271_b9456dd8da_84
        value_97 = local_t2p_l1272_9f2f24446b_89
        value_98 = local_t2p_l1260_54ede439a7_25
        value_99 = _Cell(value_98)
        value_100 = _Vector([value_99], 1)
        local_t2p_l1274_8901729a71_100 = _Cell(value_100)
        value_102 = local_t2p_l1274_8901729a71_100
        value_103 = value_102
        value_104 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_95, value_96, value_97, value_103, True)
        value_105 = value_104
        value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_105, True)
        value_107 = not (value_106)
        value_108 = value_107
        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_108,))
        local_t2p_l1275_9115866005_109 = _Cell(value_109)
        while True:
            value_111 = True
            if not value_111:
                break
            try:
                value_112 = local_t2p_l1275_9115866005_109._value if not local_t2p_l1275_9115866005_109._state else local_t2p_l1275_9115866005_109.get()
                value_113 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_112, True)
                value_114 = not (value_113)
                if value_114:
                    def value_115():
                        nonlocal local_t2p_l1254_322aa9bc6c_3
                        value_116 = local_t2p_l1265_ed8f8ec145_44
                        value_117 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_116, True)
                        value_118 = value_117
                        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
                        value_120 = "object"
                        value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
                        value_122 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_119, value_121, True)
                        value_123 = not (value_122)
                        value_124 = value_123
                        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_124,))
                        local_t2p_l1275_9115866005_109._value = value_125
                        local_t2p_l1275_9115866005_109._state = 0
                    value_115()
                else:
                    def value_126():
                        nonlocal local_t2p_l1254_322aa9bc6c_3
                        raise _Break()
                    value_126()
                value_127 = local_t2p_l1275_9115866005_109._value if not local_t2p_l1275_9115866005_109._state else local_t2p_l1275_9115866005_109.get()
                value_128 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_127, True)
                value_129 = not (value_128)
                if value_129:
                    def value_130():
                        nonlocal local_t2p_l1254_322aa9bc6c_3
                        value_131 = local_t2p_l1265_ed8f8ec145_44
                        value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        value_133 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_131, value_132, True)
                        value_134 = value_133
                        value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_134,))
                        local_t2p_l1275_9115866005_109._value = value_135
                        local_t2p_l1275_9115866005_109._state = 0
                    value_130()
                else:
                    def value_136():
                        nonlocal local_t2p_l1254_322aa9bc6c_3
                        raise _Break()
                    value_136()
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
        value_137 = local_t2p_l1275_9115866005_109._value if not local_t2p_l1275_9115866005_109._state else local_t2p_l1275_9115866005_109.get()
        value_138 = value_137
        value_139 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_138, True)
        if value_139:
            value_140 = False
            value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_140,))
            raise _Return(value_141)
        else:
            pass
        value_142 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l1276_43936b19d9_142 = value_142
        value_144 = local_t2p_l1276_43936b19d9_142
        value_145 = "values"
        value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_145,))
        value_147 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_144, value_146, True)
        local_t2p_l1277_94638e1996_147 = value_147
        value_149 = local_t2p_l1276_43936b19d9_142
        value_150 = local_t2p_l1277_94638e1996_147
        value_151 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_149, value_150, True)
        local_t2p_l1278_68996767a6_151 = value_151
        value_153 = local_t2p_l1278_68996767a6_151
        value_154 = local_t2p_l1276_43936b19d9_142
        value_155 = local_t2p_l1277_94638e1996_147
        value_156 = local_t2p_l1265_ed8f8ec145_44
        value_157 = _Cell(value_156)
        value_158 = _Vector([value_157], 1)
        local_t2p_l1279_3218deda96_158 = _Cell(value_158)
        value_160 = local_t2p_l1279_3218deda96_158
        value_161 = value_160
        value_162 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_153, value_154, value_155, value_161, True)
        value_163 = value_162
        local_t2p_l1280_d765974cf1_163 = value_163
        value_165 = local_t2p_l1280_d765974cf1_163
        value_166 = "some"
        value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_166,))
        value_168 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_165, value_167, True)
        local_t2p_l1281_1d37910f04_168 = value_168
        value_170 = local_t2p_l1280_d765974cf1_163
        value_171 = local_t2p_l1281_1d37910f04_168
        value_172 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_170, value_171, True)
        local_t2p_l1282_a3c76ab328_172 = value_172
        value_174 = local_t2p_l1282_a3c76ab328_172
        value_175 = local_t2p_l1280_d765974cf1_163
        value_176 = local_t2p_l1281_1d37910f04_168
        def value_177():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_177()
            return _Function(unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4, invoke, clone, state._function_code(unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4), (state, ))
        value_178 = value_177()
        value_179 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:8247", "containsRef", 1.0, "function containsRef(value) {\n    if (typeof value !== \"object\" || value === null)\n        return false;\n    if (Array.isArray(value))\n        return value.some(containsRef);\n    if (typeof value.$ref === \"string\")\n        return true;\n    return Object.entries(value).some(([key, sub]) => {\n        if (SCHEMA_KEYWORDS.has(key))\n            return containsRef(sub);\n        if (!SCHEMA_MAP_KEYWORDS.has(key) || typeof sub !== \"object\" || sub === null)\n            return false;\n        return Object.values(sub).some(containsRef);\n    });\n}", True, True, value_178, True)
        value_180 = _Cell(value_179)
        value_181 = _Vector([value_180], 1)
        local_t2p_l1283_c52587626a_181 = _Cell(value_181)
        value_183 = local_t2p_l1283_c52587626a_181
        value_184 = value_183
        value_185 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_174, value_175, value_176, value_184, True)
        value_186 = value_185
        raise _Return(value_186)
        value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_187)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6d043bb0b9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6d043bb0b9(state, local_t2p_l1292_b7f473c893_0, local_t2p_l1293_d1227a5353_1, local_t2p_l1294_54ab7f0ac5_2, local_t2p_l1295_bfe53dcffb_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6d043bb0b9"
    if not _by_value:
        local_t2p_l1292_b7f473c893_0 = local_t2p_l1292_b7f473c893_0._value if not local_t2p_l1292_b7f473c893_0._state else local_t2p_l1292_b7f473c893_0.get()
        local_t2p_l1293_d1227a5353_1 = local_t2p_l1293_d1227a5353_1._value if not local_t2p_l1293_d1227a5353_1._state else local_t2p_l1293_d1227a5353_1.get()
        local_t2p_l1295_bfe53dcffb_3 = local_t2p_l1295_bfe53dcffb_3._value if not local_t2p_l1295_bfe53dcffb_3._state else local_t2p_l1295_bfe53dcffb_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d043bb0b9, unit_51fda80c043a, unit_521a1f47167b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d043bb0b9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_b as unit_521a1f47167b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d043bb0b9 = True
    try:
        value_5 = local_t2p_l1295_bfe53dcffb_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1292_b7f473c893_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1293_d1227a5353_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1295_bfe53dcffb_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_521a1f47167b.fn____npm_cache_packages_e149b34141797f1bdf_3b0707b89e(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_42c8b1be5f = False
def fn____npm_cache_packages_e149b34141797f1bdf_42c8b1be5f(state, local_t2p_l1428_22cf8ad1d7_0, local_t2p_l1429_2adeb15a29_1, local_t2p_l1430_1111e09a5c_2, local_t2p_l1431_9c67c33386_3, local_t2p_l1432_f66f0d12da_4, local_t2p_l1433_0edc1c16a8_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_42c8b1be5f"
    if not _by_value:
        local_t2p_l1428_22cf8ad1d7_0 = local_t2p_l1428_22cf8ad1d7_0._value if not local_t2p_l1428_22cf8ad1d7_0._state else local_t2p_l1428_22cf8ad1d7_0.get()
        local_t2p_l1429_2adeb15a29_1 = local_t2p_l1429_2adeb15a29_1._value if not local_t2p_l1429_2adeb15a29_1._state else local_t2p_l1429_2adeb15a29_1.get()
        local_t2p_l1430_1111e09a5c_2 = local_t2p_l1430_1111e09a5c_2._value if not local_t2p_l1430_1111e09a5c_2._state else local_t2p_l1430_1111e09a5c_2.get()
        local_t2p_l1431_9c67c33386_3 = local_t2p_l1431_9c67c33386_3._value if not local_t2p_l1431_9c67c33386_3._state else local_t2p_l1431_9c67c33386_3.get()
        local_t2p_l1433_0edc1c16a8_5 = local_t2p_l1433_0edc1c16a8_5._value if not local_t2p_l1433_0edc1c16a8_5._state else local_t2p_l1433_0edc1c16a8_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_42c8b1be5f, unit_51fda80c043a, unit_a0145784101d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_42c8b1be5f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_3 as unit_a0145784101d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_42c8b1be5f = True
    try:
        value_7 = local_t2p_l1428_22cf8ad1d7_0
        value_8 = local_t2p_l1429_2adeb15a29_1
        value_9 = local_t2p_l1433_0edc1c16a8_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1430_1111e09a5c_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1431_9c67c33386_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1433_0edc1c16a8_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_a0145784101d.fn____npm_cache_packages_e149b34141797f1bdf_3de5025178(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0cd28e596f = False
def fn____npm_cache_packages_e149b34141797f1bdf_0cd28e596f(state, local_t2p_l1477_e6f7eae089_0, local_t2p_l1478_9de4f182bf_1, local_t2p_l1479_a540d97b25_2, local_t2p_l1480_981f205935_3, local_t2p_l1481_4fb054f1df_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0cd28e596f"
    if not _by_value:
        local_t2p_l1477_e6f7eae089_0 = local_t2p_l1477_e6f7eae089_0._value if not local_t2p_l1477_e6f7eae089_0._state else local_t2p_l1477_e6f7eae089_0.get()
        local_t2p_l1481_4fb054f1df_4 = local_t2p_l1481_4fb054f1df_4._value if not local_t2p_l1481_4fb054f1df_4._state else local_t2p_l1481_4fb054f1df_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0cd28e596f, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0cd28e596f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0cd28e596f = True
    try:
        value_6 = local_t2p_l1481_4fb054f1df_4
        local_t2p_l1482_aa6db7a8dd_6 = value_6
        value_8 = local_t2p_l1482_aa6db7a8dd_6
        value_9 = "test"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l1483_6c868bb847_11 = value_11
        value_13 = local_t2p_l1482_aa6db7a8dd_6
        value_14 = local_t2p_l1483_6c868bb847_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l1484_3f2dd37de8_15 = value_15
        value_17 = local_t2p_l1484_3f2dd37de8_15
        value_18 = local_t2p_l1482_aa6db7a8dd_6
        value_19 = local_t2p_l1483_6c868bb847_11
        value_20 = local_t2p_l1477_e6f7eae089_0
        value_21 = value_20
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_23], 1)
        local_t2p_l1485_573a8904c7_24 = _Cell(value_24)
        value_26 = local_t2p_l1485_573a8904c7_24
        value_27 = value_26
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_27, True)
        value_29 = value_28
        return value_29
        return None
    except _Return as returned:
        return returned.value
