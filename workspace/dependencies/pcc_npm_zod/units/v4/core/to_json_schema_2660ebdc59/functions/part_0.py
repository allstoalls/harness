# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_901572c94d = False
def fn____npm_cache_packages_e149b34141797f1bdf_901572c94d(state, local_t2p_l673_c96414d41c_0, local_t2p_l674_d1ce2788bf_1, local_t2p_l675_4094721b58_2, local_t2p_l676_0cbaeab165_3, local_t2p_l677_94601467aa_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_901572c94d"
    if not _by_value:
        local_t2p_l676_0cbaeab165_3 = local_t2p_l676_0cbaeab165_3._value if not local_t2p_l676_0cbaeab165_3._state else local_t2p_l676_0cbaeab165_3.get()
        local_t2p_l677_94601467aa_4 = local_t2p_l677_94601467aa_4._value if not local_t2p_l677_94601467aa_4._state else local_t2p_l677_94601467aa_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_901572c94d, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b4498f1e517c, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_901572c94d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_7 as unit_b4498f1e517c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_901572c94d = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ctx", False, True)
        local_t2p_l678_6c87c6a3ff_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l679_59386d15de_8 = value_8
        value_10 = local_t2p_l678_6c87c6a3ff_6
        value_11 = local_t2p_l677_94601467aa_4
        local_t2p_l680_60d4bff0cf_11 = value_11
        value_13 = local_t2p_l680_60d4bff0cf_11
        value_14 = value_13.tag
        value_15 = value_14 == 0
        value_16 = value_15
        if not value_15:
            value_17 = local_t2p_l680_60d4bff0cf_11
            value_18 = value_17.tag
            value_19 = value_18 == 1
            value_16 = value_19
        if value_16:
            value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l681_68a5fc9c41_21 = value_21
            value_23 = local_t2p_l681_68a5fc9c41_21
            value_24 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
            value_25 = _Vector([], 0)
            local_t2p_l682_ba80ab6d2f_25 = _Cell(value_25)
            value_27 = local_t2p_l682_ba80ab6d2f_25
            value_28 = value_27
            value_29 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_24, value_28, True)
            value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_23, "seen", value_29, True)
            value_31 = local_t2p_l681_68a5fc9c41_21
            value_32 = value_31
            value_20 = value_32
        else:
            value_33 = local_t2p_l680_60d4bff0cf_11
            value_20 = value_33
        value_34 = value_20
        value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_34, True)
        value_36 = local_t2p_l678_6c87c6a3ff_6
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36, True)
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "seen", True)
        local_t2p_l683_80b808841d_38 = value_38
        value_40 = local_t2p_l683_80b808841d_38
        value_41 = "has"
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
        value_43 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_40, value_42, True)
        local_t2p_l684_6b13b4dad6_43 = value_43
        value_45 = local_t2p_l683_80b808841d_38
        value_46 = local_t2p_l684_6b13b4dad6_43
        value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_45, value_46, True)
        local_t2p_l685_bed57af6b0_47 = value_47
        value_49 = local_t2p_l685_bed57af6b0_47
        value_50 = local_t2p_l683_80b808841d_38
        value_51 = local_t2p_l684_6b13b4dad6_43
        value_52 = local_t2p_l676_0cbaeab165_3
        value_53 = _Cell(value_52)
        value_54 = _Vector([value_53], 1)
        local_t2p_l686_92366ffb5a_54 = _Cell(value_54)
        value_56 = local_t2p_l686_92366ffb5a_54
        value_57 = value_56
        value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_49, value_50, value_51, value_57, True)
        value_59 = value_58
        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_59, True)
        if value_60:
            value_61 = False
            value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_61,))
            raise _Return(value_62)
        else:
            pass
        value_63 = local_t2p_l678_6c87c6a3ff_6
        value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63, True)
        value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_64, "seen", True)
        local_t2p_l687_bc56bf406b_65 = value_65
        value_67 = local_t2p_l687_bc56bf406b_65
        value_68 = "add"
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
        value_70 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_67, value_69, True)
        local_t2p_l688_493fa9e565_70 = value_70
        value_72 = local_t2p_l687_bc56bf406b_65
        value_73 = local_t2p_l688_493fa9e565_70
        value_74 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_72, value_73, True)
        local_t2p_l689_b1b645e8d3_74 = value_74
        value_76 = local_t2p_l689_b1b645e8d3_74
        value_77 = local_t2p_l687_bc56bf406b_65
        value_78 = local_t2p_l688_493fa9e565_70
        value_79 = local_t2p_l676_0cbaeab165_3
        value_80 = _Cell(value_79)
        value_81 = _Vector([value_80], 1)
        local_t2p_l690_e5fb00f723_81 = _Cell(value_81)
        value_83 = local_t2p_l690_e5fb00f723_81
        value_84 = value_83
        value_85 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_76, value_77, value_78, value_84, True)
        value_86 = value_85
        value_87 = local_t2p_l679_59386d15de_8
        value_88 = local_t2p_l676_0cbaeab165_3
        value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_88, "_zod", True)
        value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_89, "def", True)
        value_91 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_87, value_90, True)
        value_92 = local_t2p_l679_59386d15de_8
        value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_92, True)
        value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_93, "type", True)
        value_95 = "transform"
        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
        value_97 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_94, value_96, True)
        value_98 = value_97
        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_98,))
        value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_99, True)
        if value_100:
            value_101 = True
            value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_101,))
            raise _Return(value_102)
        else:
            pass
        value_103 = local_t2p_l679_59386d15de_8
        value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103, True)
        value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_104, "type", True)
        value_106 = "array"
        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
        value_108 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_105, value_107, True)
        value_109 = value_108
        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_109,))
        value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_110, True)
        if value_111:
            def value_112():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_112()
                return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
            value_113 = value_112()
            value_114 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344", "isTransforming", 2.0, "function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}", True, True, value_113, True)
            value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_116 = local_t2p_l679_59386d15de_8
            value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_116, True)
            value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_117, "element", True)
            value_119 = _Cell(value_118)
            value_120 = local_t2p_l678_6c87c6a3ff_6
            value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_120, True)
            value_122 = _Cell(value_121)
            value_123 = _Vector([value_119, value_122], 2)
            local_t2p_l691_23161ab220_123 = _Cell(value_123)
            value_125 = local_t2p_l691_23161ab220_123
            value_126 = value_125
            value_127 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_114, value_115, value_126, "isTransforming", True, True)
            raise _Return(value_127)
        else:
            pass
        value_128 = local_t2p_l679_59386d15de_8
        value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_128, True)
        value_130 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_129, "type", True)
        value_131 = "set"
        value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_131,))
        value_133 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_130, value_132, True)
        value_134 = value_133
        value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_134,))
        value_136 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_135, True)
        if value_136:
            def value_137():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_137()
                return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
            value_138 = value_137()
            value_139 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344", "isTransforming", 2.0, "function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}", True, True, value_138, True)
            value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_141 = local_t2p_l679_59386d15de_8
            value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_141, True)
            value_143 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_142, "valueType", True)
            value_144 = _Cell(value_143)
            value_145 = local_t2p_l678_6c87c6a3ff_6
            value_146 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_145, True)
            value_147 = _Cell(value_146)
            value_148 = _Vector([value_144, value_147], 2)
            local_t2p_l692_134db50d7d_148 = _Cell(value_148)
            value_150 = local_t2p_l692_134db50d7d_148
            value_151 = value_150
            value_152 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_139, value_140, value_151, "isTransforming", True, True)
            raise _Return(value_152)
        else:
            pass
        value_153 = local_t2p_l679_59386d15de_8
        value_154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_153, True)
        value_155 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_154, "type", True)
        value_156 = "lazy"
        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_156,))
        value_158 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_155, value_157, True)
        value_159 = value_158
        value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_159,))
        value_161 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_160, True)
        if value_161:
            def value_162():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_162()
                return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
            value_163 = value_162()
            value_164 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344", "isTransforming", 2.0, "function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}", True, True, value_163, True)
            value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_166 = local_t2p_l679_59386d15de_8
            value_167 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_166, True)
            local_t2p_l693_291882e2f9_167 = value_167
            value_169 = local_t2p_l693_291882e2f9_167
            value_170 = "getter"
            value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_170,))
            value_172 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_169, value_171, True)
            local_t2p_l694_4663863b8a_172 = value_172
            value_174 = local_t2p_l693_291882e2f9_167
            value_175 = local_t2p_l694_4663863b8a_172
            value_176 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_174, value_175, True)
            local_t2p_l695_c036deef79_176 = value_176
            value_178 = local_t2p_l695_c036deef79_176
            value_179 = local_t2p_l693_291882e2f9_167
            value_180 = local_t2p_l694_4663863b8a_172
            value_181 = _Vector([], 0)
            local_t2p_l696_cdc11a75b6_181 = _Cell(value_181)
            value_183 = local_t2p_l696_cdc11a75b6_181
            value_184 = value_183
            value_185 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_178, value_179, value_180, value_184, True)
            value_186 = value_185
            value_187 = _Cell(value_186)
            value_188 = local_t2p_l678_6c87c6a3ff_6
            value_189 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_188, True)
            value_190 = _Cell(value_189)
            value_191 = _Vector([value_187, value_190], 2)
            local_t2p_l697_7c5a81d2ed_191 = _Cell(value_191)
            value_193 = local_t2p_l697_7c5a81d2ed_191
            value_194 = value_193
            value_195 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_164, value_165, value_194, "isTransforming", True, True)
            raise _Return(value_195)
        else:
            pass
        value_196 = local_t2p_l679_59386d15de_8
        value_197 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_196, True)
        value_198 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_197, "type", True)
        value_199 = "promise"
        value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_199,))
        value_201 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_198, value_200, True)
        value_202 = value_201
        value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_202,))
        local_t2p_l698_842daee19c_203 = _Cell(value_203)
        while True:
            value_205 = True
            if not value_205:
                break
            try:
                value_206 = local_t2p_l698_842daee19c_203._value if not local_t2p_l698_842daee19c_203._state else local_t2p_l698_842daee19c_203.get()
                value_207 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_206, True)
                value_208 = not (value_207)
                if value_208:
                    def value_209():
                        nonlocal local_t2p_l676_0cbaeab165_3, local_t2p_l677_94601467aa_4
                        value_210 = local_t2p_l679_59386d15de_8
                        value_211 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_210, True)
                        value_212 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_211, "type", True)
                        value_213 = "optional"
                        value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_213,))
                        value_215 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_212, value_214, True)
                        value_216 = value_215
                        value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_216,))
                        local_t2p_l698_842daee19c_203._value = value_217
                        local_t2p_l698_842daee19c_203._state = 0
                    value_209()
                else:
                    def value_218():
                        nonlocal local_t2p_l676_0cbaeab165_3, local_t2p_l677_94601467aa_4
                        raise _Break()
                    value_218()
                value_219 = local_t2p_l698_842daee19c_203._value if not local_t2p_l698_842daee19c_203._state else local_t2p_l698_842daee19c_203.get()
                value_220 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_219, True)
                value_221 = not (value_220)
                if value_221:
                    def value_222():
                        nonlocal local_t2p_l676_0cbaeab165_3, local_t2p_l677_94601467aa_4
                        value_223 = local_t2p_l679_59386d15de_8
                        value_224 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_223, True)
                        value_225 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_224, "type", True)
                        value_226 = "nonoptional"
                        value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_226,))
                        value_228 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_225, value_227, True)
                        value_229 = value_228
                        value_230 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_229,))
                        local_t2p_l698_842daee19c_203._value = value_230
                        local_t2p_l698_842daee19c_203._state = 0
                    value_222()
                else:
                    def value_231():
                        nonlocal local_t2p_l676_0cbaeab165_3, local_t2p_l677_94601467aa_4
                        raise _Break()
                    value_231()
                value_232 = local_t2p_l698_842daee19c_203._value if not local_t2p_l698_842daee19c_203._state else local_t2p_l698_842daee19c_203.get()
                value_233 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_232, True)
                value_234 = not (value_233)
                if value_234:
                    def value_235():
                        nonlocal local_t2p_l676_0cbaeab165_3, local_t2p_l677_94601467aa_4
                        value_236 = local_t2p_l679_59386d15de_8
                        value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_236, True)
                        value_238 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_237, "type", True)
                        value_239 = "nullable"
                        value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_239,))
                        value_241 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_238, value_240, True)
                        value_242 = value_241
                        value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_242,))
                        local_t2p_l698_842daee19c_203._value = value_243
                        local_t2p_l698_842daee19c_203._state = 0
                    value_235()
                else:
                    def value_244():
                        nonlocal local_t2p_l676_0cbaeab165_3, local_t2p_l677_94601467aa_4
                        raise _Break()
                    value_244()
                value_245 = local_t2p_l698_842daee19c_203._value if not local_t2p_l698_842daee19c_203._state else local_t2p_l698_842daee19c_203.get()
                value_246 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_245, True)
                value_247 = not (value_246)
                if value_247:
                    def value_248():
                        nonlocal local_t2p_l676_0cbaeab165_3, local_t2p_l677_94601467aa_4
                        value_249 = local_t2p_l679_59386d15de_8
                        value_250 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_249, True)
                        value_251 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_250, "type", True)
                        value_252 = "readonly"
                        value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_252,))
                        value_254 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_251, value_253, True)
                        value_255 = value_254
                        value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_255,))
                        local_t2p_l698_842daee19c_203._value = value_256
                        local_t2p_l698_842daee19c_203._state = 0
                    value_248()
                else:
                    def value_257():
                        nonlocal local_t2p_l676_0cbaeab165_3, local_t2p_l677_94601467aa_4
                        raise _Break()
                    value_257()
                value_258 = local_t2p_l698_842daee19c_203._value if not local_t2p_l698_842daee19c_203._state else local_t2p_l698_842daee19c_203.get()
                value_259 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_258, True)
                value_260 = not (value_259)
                if value_260:
                    def value_261():
                        nonlocal local_t2p_l676_0cbaeab165_3, local_t2p_l677_94601467aa_4
                        value_262 = local_t2p_l679_59386d15de_8
                        value_263 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_262, True)
                        value_264 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_263, "type", True)
                        value_265 = "default"
                        value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_265,))
                        value_267 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_264, value_266, True)
                        value_268 = value_267
                        value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_268,))
                        local_t2p_l698_842daee19c_203._value = value_269
                        local_t2p_l698_842daee19c_203._state = 0
                    value_261()
                else:
                    def value_270():
                        nonlocal local_t2p_l676_0cbaeab165_3, local_t2p_l677_94601467aa_4
                        raise _Break()
                    value_270()
                value_271 = local_t2p_l698_842daee19c_203._value if not local_t2p_l698_842daee19c_203._state else local_t2p_l698_842daee19c_203.get()
                value_272 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_271, True)
                value_273 = not (value_272)
                if value_273:
                    def value_274():
                        nonlocal local_t2p_l676_0cbaeab165_3, local_t2p_l677_94601467aa_4
                        value_275 = local_t2p_l679_59386d15de_8
                        value_276 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_275, True)
                        value_277 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_276, "type", True)
                        value_278 = "prefault"
                        value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_278,))
                        value_280 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_277, value_279, True)
                        value_281 = value_280
                        value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_281,))
                        local_t2p_l698_842daee19c_203._value = value_282
                        local_t2p_l698_842daee19c_203._state = 0
                    value_274()
                else:
                    def value_283():
                        nonlocal local_t2p_l676_0cbaeab165_3, local_t2p_l677_94601467aa_4
                        raise _Break()
                    value_283()
                value_284 = local_t2p_l698_842daee19c_203._value if not local_t2p_l698_842daee19c_203._state else local_t2p_l698_842daee19c_203.get()
                value_285 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_284, True)
                value_286 = not (value_285)
                if value_286:
                    def value_287():
                        nonlocal local_t2p_l676_0cbaeab165_3, local_t2p_l677_94601467aa_4
                        value_288 = local_t2p_l679_59386d15de_8
                        value_289 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_288, True)
                        value_290 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_289, "type", True)
                        value_291 = "catch"
                        value_292 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_291,))
                        value_293 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_290, value_292, True)
                        value_294 = value_293
                        value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_294,))
                        local_t2p_l698_842daee19c_203._value = value_295
                        local_t2p_l698_842daee19c_203._state = 0
                    value_287()
                else:
                    def value_296():
                        nonlocal local_t2p_l676_0cbaeab165_3, local_t2p_l677_94601467aa_4
                        raise _Break()
                    value_296()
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
        value_297 = local_t2p_l698_842daee19c_203._value if not local_t2p_l698_842daee19c_203._state else local_t2p_l698_842daee19c_203.get()
        value_298 = value_297
        value_299 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_298, True)
        if value_299:
            def value_300():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_300()
                return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
            value_301 = value_300()
            value_302 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344", "isTransforming", 2.0, "function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}", True, True, value_301, True)
            value_303 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_304 = local_t2p_l679_59386d15de_8
            value_305 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_304, True)
            value_306 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_305, "innerType", True)
            value_307 = _Cell(value_306)
            value_308 = local_t2p_l678_6c87c6a3ff_6
            value_309 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_308, True)
            value_310 = _Cell(value_309)
            value_311 = _Vector([value_307, value_310], 2)
            local_t2p_l699_7be156771c_311 = _Cell(value_311)
            value_313 = local_t2p_l699_7be156771c_311
            value_314 = value_313
            value_315 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_302, value_303, value_314, "isTransforming", True, True)
            raise _Return(value_315)
        else:
            pass
        value_316 = local_t2p_l679_59386d15de_8
        value_317 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_316, True)
        value_318 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_317, "type", True)
        value_319 = "intersection"
        value_320 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_319,))
        value_321 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_318, value_320, True)
        value_322 = value_321
        value_323 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_322,))
        value_324 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_323, True)
        if value_324:
            def value_325():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_325()
                return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
            value_326 = value_325()
            value_327 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344", "isTransforming", 2.0, "function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}", True, True, value_326, True)
            value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_329 = local_t2p_l679_59386d15de_8
            value_330 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_329, True)
            value_331 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_330, "left", True)
            value_332 = _Cell(value_331)
            value_333 = local_t2p_l678_6c87c6a3ff_6
            value_334 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_333, True)
            value_335 = _Cell(value_334)
            value_336 = _Vector([value_332, value_335], 2)
            local_t2p_l700_7aaa304b72_336 = _Cell(value_336)
            value_338 = local_t2p_l700_7aaa304b72_336
            value_339 = value_338
            value_340 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_327, value_328, value_339, "isTransforming", True, True)
            local_t2p_l701_5f794eb7c4_340 = value_340
            value_342 = local_t2p_l701_5f794eb7c4_340
            value_343 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_342, True)
            if value_343:
                value_345 = local_t2p_l701_5f794eb7c4_340
                value_344 = value_345
            else:
                def value_346():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_346()
                    return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
                value_347 = value_346()
                value_348 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344", "isTransforming", 2.0, "function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}", True, True, value_347, True)
                value_349 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_350 = local_t2p_l679_59386d15de_8
                value_351 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_350, True)
                value_352 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_351, "right", True)
                value_353 = _Cell(value_352)
                value_354 = local_t2p_l678_6c87c6a3ff_6
                value_355 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_354, True)
                value_356 = _Cell(value_355)
                value_357 = _Vector([value_353, value_356], 2)
                local_t2p_l702_aeca9e656a_357 = _Cell(value_357)
                value_359 = local_t2p_l702_aeca9e656a_357
                value_360 = value_359
                value_361 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_348, value_349, value_360, "isTransforming", True, True)
                value_344 = value_361
            value_362 = value_344
            raise _Return(value_362)
        else:
            pass
        value_363 = local_t2p_l679_59386d15de_8
        value_364 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_363, True)
        value_365 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_364, "type", True)
        value_366 = "record"
        value_367 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_366,))
        value_368 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_365, value_367, True)
        value_369 = value_368
        value_370 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_369,))
        local_t2p_l703_80f3c30de0_370 = value_370
        value_372 = local_t2p_l703_80f3c30de0_370
        value_373 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_372, True)
        if value_373:
            value_375 = local_t2p_l703_80f3c30de0_370
            value_374 = value_375
        else:
            value_376 = local_t2p_l679_59386d15de_8
            value_377 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_376, True)
            value_378 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_377, "type", True)
            value_379 = "map"
            value_380 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_379,))
            value_381 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_378, value_380, True)
            value_382 = value_381
            value_383 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_382,))
            value_374 = value_383
        value_384 = value_374
        value_385 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_384, True)
        if value_385:
            def value_386():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_386()
                return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
            value_387 = value_386()
            value_388 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344", "isTransforming", 2.0, "function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}", True, True, value_387, True)
            value_389 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_390 = local_t2p_l679_59386d15de_8
            value_391 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_390, True)
            value_392 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_391, "keyType", True)
            value_393 = _Cell(value_392)
            value_394 = local_t2p_l678_6c87c6a3ff_6
            value_395 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_394, True)
            value_396 = _Cell(value_395)
            value_397 = _Vector([value_393, value_396], 2)
            local_t2p_l704_98633b8250_397 = _Cell(value_397)
            value_399 = local_t2p_l704_98633b8250_397
            value_400 = value_399
            value_401 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_388, value_389, value_400, "isTransforming", True, True)
            local_t2p_l705_e7f5534963_401 = value_401
            value_403 = local_t2p_l705_e7f5534963_401
            value_404 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_403, True)
            if value_404:
                value_406 = local_t2p_l705_e7f5534963_401
                value_405 = value_406
            else:
                def value_407():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_407()
                    return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
                value_408 = value_407()
                value_409 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344", "isTransforming", 2.0, "function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}", True, True, value_408, True)
                value_410 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_411 = local_t2p_l679_59386d15de_8
                value_412 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_411, True)
                value_413 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_412, "valueType", True)
                value_414 = _Cell(value_413)
                value_415 = local_t2p_l678_6c87c6a3ff_6
                value_416 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_415, True)
                value_417 = _Cell(value_416)
                value_418 = _Vector([value_414, value_417], 2)
                local_t2p_l706_09657225a7_418 = _Cell(value_418)
                value_420 = local_t2p_l706_09657225a7_418
                value_421 = value_420
                value_422 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_409, value_410, value_421, "isTransforming", True, True)
                value_405 = value_422
            value_423 = value_405
            raise _Return(value_423)
        else:
            pass
        value_424 = local_t2p_l679_59386d15de_8
        value_425 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_424, True)
        value_426 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_425, "type", True)
        value_427 = "pipe"
        value_428 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_427,))
        value_429 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_426, value_428, True)
        value_430 = value_429
        value_431 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_430,))
        value_432 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_431, True)
        if value_432:
            value_433 = local_t2p_l676_0cbaeab165_3
            value_434 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_433, "_zod", True)
            value_435 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_434, "traits", True)
            local_t2p_l707_808941561b_435 = value_435
            value_437 = local_t2p_l707_808941561b_435
            value_438 = "has"
            value_439 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_438,))
            value_440 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_437, value_439, True)
            local_t2p_l708_5e30f2c0b4_440 = value_440
            value_442 = local_t2p_l707_808941561b_435
            value_443 = local_t2p_l708_5e30f2c0b4_440
            value_444 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_442, value_443, True)
            local_t2p_l709_b1faa52625_444 = value_444
            value_446 = local_t2p_l709_b1faa52625_444
            value_447 = local_t2p_l707_808941561b_435
            value_448 = local_t2p_l708_5e30f2c0b4_440
            value_449 = "$ZodCodec"
            value_450 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_449,))
            value_451 = _Cell(value_450)
            value_452 = _Vector([value_451], 1)
            local_t2p_l710_4392852b6a_452 = _Cell(value_452)
            value_454 = local_t2p_l710_4392852b6a_452
            value_455 = value_454
            value_456 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_446, value_447, value_448, value_455, True)
            value_457 = value_456
            value_458 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_457, True)
            if value_458:
                value_459 = True
                value_460 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_459,))
                raise _Return(value_460)
            else:
                pass
            def value_461():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_461()
                return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
            value_462 = value_461()
            value_463 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344", "isTransforming", 2.0, "function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}", True, True, value_462, True)
            value_464 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_465 = local_t2p_l679_59386d15de_8
            value_466 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_465, True)
            value_467 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_466, "in", True)
            value_468 = _Cell(value_467)
            value_469 = local_t2p_l678_6c87c6a3ff_6
            value_470 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_469, True)
            value_471 = _Cell(value_470)
            value_472 = _Vector([value_468, value_471], 2)
            local_t2p_l711_e6ca9a797e_472 = _Cell(value_472)
            value_474 = local_t2p_l711_e6ca9a797e_472
            value_475 = value_474
            value_476 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_463, value_464, value_475, "isTransforming", True, True)
            local_t2p_l712_bf83713cf2_476 = value_476
            value_478 = local_t2p_l712_bf83713cf2_476
            value_479 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_478, True)
            if value_479:
                value_481 = local_t2p_l712_bf83713cf2_476
                value_480 = value_481
            else:
                def value_482():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_482()
                    return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
                value_483 = value_482()
                value_484 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344", "isTransforming", 2.0, "function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}", True, True, value_483, True)
                value_485 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_486 = local_t2p_l679_59386d15de_8
                value_487 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_486, True)
                value_488 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_487, "out", True)
                value_489 = _Cell(value_488)
                value_490 = local_t2p_l678_6c87c6a3ff_6
                value_491 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_490, True)
                value_492 = _Cell(value_491)
                value_493 = _Vector([value_489, value_492], 2)
                local_t2p_l713_5ca124dbfe_493 = _Cell(value_493)
                value_495 = local_t2p_l713_5ca124dbfe_493
                value_496 = value_495
                value_497 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_484, value_485, value_496, "isTransforming", True, True)
                value_480 = value_497
            value_498 = value_480
            raise _Return(value_498)
        else:
            pass
        value_499 = local_t2p_l679_59386d15de_8
        value_500 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_499, True)
        value_501 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_500, "type", True)
        value_502 = "object"
        value_503 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_502,))
        value_504 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_501, value_503, True)
        value_505 = value_504
        value_506 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_505,))
        value_507 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_506, True)
        if value_507:
            value_508 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
            local_t2p_l714_8cfc59fefb_508 = value_508
            value_510 = local_t2p_l679_59386d15de_8
            value_511 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_510, True)
            value_512 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_511, "shape", True)
            value_513 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d(state, value_512, True)
            local_t2p_l715_cfe8407563_513 = value_513
            while True:
                value_515 = local_t2p_l715_cfe8407563_513
                value_516 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac(state, value_515, True)
                value_517 = value_516
                if not value_517:
                    break
                try:
                    def value_518():
                        nonlocal local_t2p_l676_0cbaeab165_3, local_t2p_l677_94601467aa_4
                        value_519 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
                        local_t2p_l716_627dc18c6e_519 = value_519
                        value_521 = local_t2p_l716_627dc18c6e_519
                        value_522 = local_t2p_l715_cfe8407563_513
                        value_523 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2(state, value_522, True)
                        value_524 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_521, value_523, True)
                        def value_525():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_525()
                            return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
                        value_526 = value_525()
                        value_527 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344", "isTransforming", 2.0, "function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}", True, True, value_526, True)
                        value_528 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_529 = local_t2p_l679_59386d15de_8
                        value_530 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_529, True)
                        value_531 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_530, "shape", True)
                        value_532 = local_t2p_l716_627dc18c6e_519
                        value_533 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_532, True)
                        value_534 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_531, value_533, True)
                        value_535 = _Cell(value_534)
                        value_536 = local_t2p_l678_6c87c6a3ff_6
                        value_537 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_536, True)
                        value_538 = _Cell(value_537)
                        value_539 = _Vector([value_535, value_538], 2)
                        local_t2p_l717_52e2ccf3b4_539 = _Cell(value_539)
                        value_541 = local_t2p_l717_52e2ccf3b4_539
                        value_542 = value_541
                        value_543 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_527, value_528, value_542, "isTransforming", True, True)
                        value_544 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_543, True)
                        if value_544:
                            value_545 = True
                            value_546 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_545,))
                            raise _Return(value_546)
                        else:
                            pass
                    value_518()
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
            value_547 = False
            value_548 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_547,))
            raise _Return(value_548)
        else:
            pass
        value_549 = local_t2p_l679_59386d15de_8
        value_550 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_549, True)
        value_551 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_550, "type", True)
        value_552 = "union"
        value_553 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_552,))
        value_554 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_551, value_553, True)
        value_555 = value_554
        value_556 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_555,))
        value_557 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_556, True)
        if value_557:
            value_558 = local_t2p_l679_59386d15de_8
            value_559 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_558, True)
            value_560 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_559, "options", True)
            value_561 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_560, True)
            local_t2p_l718_7619bdef54_561 = value_561
            value_563 = local_t2p_l718_7619bdef54_561
            value_564 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_563, 0.0, True)
            local_t2p_l719_923b901014_564 = value_564
            value_566 = None
            try:
                try:
                    def value_568():
                        nonlocal local_t2p_l676_0cbaeab165_3, local_t2p_l677_94601467aa_4, local_t2p_l719_923b901014_564
                        while True:
                            value_569 = local_t2p_l719_923b901014_564
                            value_570 = value_569 >= 0.0
                            value_571 = value_570
                            if not value_571:
                                break
                            try:
                                value_572 = local_t2p_l718_7619bdef54_561
                                value_573 = local_t2p_l719_923b901014_564
                                value_574 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_572, value_573, True)
                                local_t2p_l720_5eb1284116_574 = value_574
                                def value_576():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_576()
                                    return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
                                value_577 = value_576()
                                value_578 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344", "isTransforming", 2.0, "function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}", True, True, value_577, True)
                                value_579 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_580 = local_t2p_l720_5eb1284116_574
                                value_581 = _Cell(value_580)
                                value_582 = local_t2p_l678_6c87c6a3ff_6
                                value_583 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_582, True)
                                value_584 = _Cell(value_583)
                                value_585 = _Vector([value_581, value_584], 2)
                                local_t2p_l721_7cc20d5e03_585 = _Cell(value_585)
                                value_587 = local_t2p_l721_7cc20d5e03_585
                                value_588 = value_587
                                value_589 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_578, value_579, value_588, "isTransforming", True, True)
                                value_590 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_589, True)
                                if value_590:
                                    value_591 = True
                                    value_592 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_591,))
                                    raise _Return(value_592)
                                else:
                                    pass
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_593 = local_t2p_l718_7619bdef54_561
                                value_594 = local_t2p_l719_923b901014_564
                                value_595 = value_594 + 1.0
                                value_596 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_593, value_595, True)
                                local_t2p_l719_923b901014_564 = value_596
                            except _Continue:
                                continue
                            except _Break:
                                break
                    value_568()
                except _Thrown as value_567:
                    if value_567.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l722_eadf510c11_596 = _Cell(value_567.value)
                        value_598 = None
                        try:
                            try:
                                def value_600():
                                    nonlocal local_t2p_l676_0cbaeab165_3, local_t2p_l677_94601467aa_4, local_t2p_l719_923b901014_564
                                    value_601 = local_t2p_l718_7619bdef54_561
                                    value_602 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_601, True)
                                value_600()
                            except _Thrown as value_599:
                                if value_599.type_key == "_exception_e18b50ad06c684":
                                    local_t2p_l723_b1605f31d7_602 = _Cell(value_599.value)
                                else:
                                    raise
                        except BaseException as value_599:
                            value_598 = value_599
                        if not isinstance(value_598, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_598):
                                    pass
                            except BaseException as value_599:
                                value_598 = value_599
                        if value_598 is not None:
                            raise value_598
                        value_604 = local_t2p_l722_eadf510c11_596._value if not local_t2p_l722_eadf510c11_596._state else local_t2p_l722_eadf510c11_596.get()
                        raise _Thrown("_exception_e18b50ad06c684", value_604, True)
                    else:
                        raise
            except BaseException as value_567:
                value_566 = value_567
            if not isinstance(value_566, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_566):
                        def value_605():
                            nonlocal local_t2p_l676_0cbaeab165_3, local_t2p_l677_94601467aa_4, local_t2p_l719_923b901014_564
                            value_606 = local_t2p_l718_7619bdef54_561
                            value_607 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_606, True)
                        value_605()
                except BaseException as value_567:
                    value_566 = value_567
            if value_566 is not None:
                raise value_566
            value_608 = False
            value_609 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_608,))
            raise _Return(value_609)
        else:
            pass
        value_610 = local_t2p_l679_59386d15de_8
        value_611 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_610, True)
        value_612 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_611, "type", True)
        value_613 = "tuple"
        value_614 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_613,))
        value_615 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_612, value_614, True)
        value_616 = value_615
        value_617 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_616,))
        value_618 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_617, True)
        if value_618:
            value_619 = local_t2p_l679_59386d15de_8
            value_620 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_619, True)
            value_621 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_620, "items", True)
            value_622 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_621, True)
            local_t2p_l724_f6c3da6884_622 = value_622
            value_624 = local_t2p_l724_f6c3da6884_622
            value_625 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_624, 0.0, True)
            local_t2p_l725_4c74794d5e_625 = value_625
            value_627 = None
            try:
                try:
                    def value_629():
                        nonlocal local_t2p_l676_0cbaeab165_3, local_t2p_l677_94601467aa_4, local_t2p_l725_4c74794d5e_625
                        while True:
                            value_630 = local_t2p_l725_4c74794d5e_625
                            value_631 = value_630 >= 0.0
                            value_632 = value_631
                            if not value_632:
                                break
                            try:
                                value_633 = local_t2p_l724_f6c3da6884_622
                                value_634 = local_t2p_l725_4c74794d5e_625
                                value_635 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_633, value_634, True)
                                local_t2p_l726_e7c44aaf9c_635 = value_635
                                def value_637():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_637()
                                    return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
                                value_638 = value_637()
                                value_639 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344", "isTransforming", 2.0, "function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}", True, True, value_638, True)
                                value_640 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_641 = local_t2p_l726_e7c44aaf9c_635
                                value_642 = _Cell(value_641)
                                value_643 = local_t2p_l678_6c87c6a3ff_6
                                value_644 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_643, True)
                                value_645 = _Cell(value_644)
                                value_646 = _Vector([value_642, value_645], 2)
                                local_t2p_l727_e2574c6b2b_646 = _Cell(value_646)
                                value_648 = local_t2p_l727_e2574c6b2b_646
                                value_649 = value_648
                                value_650 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_639, value_640, value_649, "isTransforming", True, True)
                                value_651 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_650, True)
                                if value_651:
                                    value_652 = True
                                    value_653 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_652,))
                                    raise _Return(value_653)
                                else:
                                    pass
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_654 = local_t2p_l724_f6c3da6884_622
                                value_655 = local_t2p_l725_4c74794d5e_625
                                value_656 = value_655 + 1.0
                                value_657 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_654, value_656, True)
                                local_t2p_l725_4c74794d5e_625 = value_657
                            except _Continue:
                                continue
                            except _Break:
                                break
                    value_629()
                except _Thrown as value_628:
                    if value_628.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l728_caa1846780_657 = _Cell(value_628.value)
                        value_659 = None
                        try:
                            try:
                                def value_661():
                                    nonlocal local_t2p_l676_0cbaeab165_3, local_t2p_l677_94601467aa_4, local_t2p_l725_4c74794d5e_625
                                    value_662 = local_t2p_l724_f6c3da6884_622
                                    value_663 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_662, True)
                                value_661()
                            except _Thrown as value_660:
                                if value_660.type_key == "_exception_e18b50ad06c684":
                                    local_t2p_l729_b24802e782_663 = _Cell(value_660.value)
                                else:
                                    raise
                        except BaseException as value_660:
                            value_659 = value_660
                        if not isinstance(value_659, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_659):
                                    pass
                            except BaseException as value_660:
                                value_659 = value_660
                        if value_659 is not None:
                            raise value_659
                        value_665 = local_t2p_l728_caa1846780_657._value if not local_t2p_l728_caa1846780_657._state else local_t2p_l728_caa1846780_657.get()
                        raise _Thrown("_exception_e18b50ad06c684", value_665, True)
                    else:
                        raise
            except BaseException as value_628:
                value_627 = value_628
            if not isinstance(value_627, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_627):
                        def value_666():
                            nonlocal local_t2p_l676_0cbaeab165_3, local_t2p_l677_94601467aa_4, local_t2p_l725_4c74794d5e_625
                            value_667 = local_t2p_l724_f6c3da6884_622
                            value_668 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_667, True)
                        value_666()
                except BaseException as value_628:
                    value_627 = value_628
            if value_627 is not None:
                raise value_627
            value_669 = local_t2p_l679_59386d15de_8
            value_670 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_669, True)
            value_671 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_670, "rest", True)
            local_t2p_l730_a369769739_671 = value_671
            value_673 = local_t2p_l730_a369769739_671
            value_674 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_673, True)
            if value_674:
                def value_676():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_676()
                    return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
                value_677 = value_676()
                value_678 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344", "isTransforming", 2.0, "function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}", True, True, value_677, True)
                value_679 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_680 = local_t2p_l679_59386d15de_8
                value_681 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_680, True)
                value_682 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_681, "rest", True)
                value_683 = _Cell(value_682)
                value_684 = local_t2p_l678_6c87c6a3ff_6
                value_685 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_684, True)
                value_686 = _Cell(value_685)
                value_687 = _Vector([value_683, value_686], 2)
                local_t2p_l731_e461b371ea_687 = _Cell(value_687)
                value_689 = local_t2p_l731_e461b371ea_687
                value_690 = value_689
                value_691 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_678, value_679, value_690, "isTransforming", True, True)
                value_675 = value_691
            else:
                value_692 = local_t2p_l730_a369769739_671
                value_675 = value_692
            value_693 = value_675
            value_694 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_693, True)
            if value_694:
                value_695 = True
                value_696 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_695,))
                raise _Return(value_696)
            else:
                pass
            value_697 = False
            value_698 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_697,))
            raise _Return(value_698)
        else:
            pass
        value_699 = False
        value_700 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_699,))
        raise _Return(value_700)
        value_701 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_701)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8e1ccc0d52 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8e1ccc0d52(state, local_t2p_l738_fd51c84d26_0, local_t2p_l739_4aee615c49_1, local_t2p_l740_230f100a43_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8e1ccc0d52"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e1ccc0d52, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e1ccc0d52:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e1ccc0d52 = True
    _leaf_result = None
    value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_4
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f = False
def fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f(state, local_t2p_l745_f8b0d923a9_0, local_t2p_l746_59fb67cb5d_1, local_t2p_l747_6887dac200_2, local_t2p_l748_c69dc87999_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f"
    if not _by_value:
        local_t2p_l745_f8b0d923a9_0 = local_t2p_l745_f8b0d923a9_0._value if not local_t2p_l745_f8b0d923a9_0._state else local_t2p_l745_f8b0d923a9_0.get()
        local_t2p_l746_59fb67cb5d_1 = local_t2p_l746_59fb67cb5d_1._value if not local_t2p_l746_59fb67cb5d_1._state else local_t2p_l746_59fb67cb5d_1.get()
        local_t2p_l748_c69dc87999_3 = local_t2p_l748_c69dc87999_3._value if not local_t2p_l748_c69dc87999_3._state else local_t2p_l748_c69dc87999_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f, unit_51fda80c043a, unit_d9bcd139abe3
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_c as unit_d9bcd139abe3
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f = True
    try:
        value_5 = local_t2p_l746_59fb67cb5d_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l748_c69dc87999_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l745_f8b0d923a9_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l748_c69dc87999_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l748_c69dc87999_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l748_c69dc87999_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_d9bcd139abe3.fn____npm_cache_packages_e149b34141797f1bdf_34346c82f8(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4b1ec0abe6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4b1ec0abe6(state, local_t2p_l769_9461ad846f_0, local_t2p_l770_844ab64cac_1, local_t2p_l771_ef86241590_2, local_t2p_l772_01e028b4d2_3, local_t2p_l773_25a2d54c13_4, local_t2p_l774_f1bfee5ad1_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4b1ec0abe6"
    if not _by_value:
        local_t2p_l769_9461ad846f_0 = local_t2p_l769_9461ad846f_0._value if not local_t2p_l769_9461ad846f_0._state else local_t2p_l769_9461ad846f_0.get()
        local_t2p_l770_844ab64cac_1 = local_t2p_l770_844ab64cac_1._value if not local_t2p_l770_844ab64cac_1._state else local_t2p_l770_844ab64cac_1.get()
        local_t2p_l774_f1bfee5ad1_5 = local_t2p_l774_f1bfee5ad1_5._value if not local_t2p_l774_f1bfee5ad1_5._state else local_t2p_l774_f1bfee5ad1_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4b1ec0abe6, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7a70858af028, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_d9bfb981a530, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4b1ec0abe6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_a as unit_7a70858af028
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_f as unit_d9bfb981a530
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4b1ec0abe6 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "defsSegment", False, True)
        local_t2p_l775_706758f197_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "uriPrefix", False, True)
        local_t2p_l776_8a3d472d54_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "defUriPrefix", False, True)
        local_t2p_l777_73013fae5a_11 = value_11
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "defId", False, True)
        local_t2p_l778_53aa33fb10_13 = value_13
        value_15 = local_t2p_l775_706758f197_7
        value_16 = local_t2p_l769_9461ad846f_0
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "target", True)
        value_18 = "draft-2020-12"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_17, value_19, True)
        value_21 = value_20
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_21,))
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_22, True)
        if value_23:
            value_25 = "$defs"
            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
            value_24 = value_26
        else:
            value_27 = "definitions"
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
            value_24 = value_28
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_24, True)
        value_30 = local_t2p_l769_9461ad846f_0
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, "external", True)
        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_31, True)
        if value_32:
            value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "externalId", False, True)
            local_t2p_l779_c8c1da2317_33 = value_33
            value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "uriGenerator", False, True)
            local_t2p_l780_fbfd6948bc_35 = value_35
            value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "id", False, True)
            local_t2p_l781_c47e86511d_37 = value_37
            value_39 = local_t2p_l779_c8c1da2317_33
            value_40 = local_t2p_l769_9461ad846f_0
            value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_40, "external", True)
            value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_41, "registry", True)
            local_t2p_l782_9fb05ece17_42 = value_42
            value_44 = local_t2p_l782_9fb05ece17_42
            value_45 = "get"
            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
            value_47 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_44, value_46, True)
            local_t2p_l783_2669cbf378_47 = value_47
            value_49 = local_t2p_l782_9fb05ece17_42
            value_50 = local_t2p_l783_2669cbf378_47
            value_51 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_49, value_50, True)
            local_t2p_l784_c1f4f6aa18_51 = value_51
            value_53 = local_t2p_l784_c1f4f6aa18_51
            value_54 = local_t2p_l782_9fb05ece17_42
            value_55 = local_t2p_l783_2669cbf378_47
            value_56 = local_t2p_l774_f1bfee5ad1_5
            value_57 = 0.0
            value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_57,))
            value_59 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_56, value_58, True)
            value_60 = _Cell(value_59)
            value_61 = _Vector([value_60], 1)
            local_t2p_l785_e1d90031cb_61 = _Cell(value_61)
            value_63 = local_t2p_l785_e1d90031cb_61
            value_64 = value_63
            value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_53, value_54, value_55, value_64, True)
            value_66 = value_65
            local_t2p_l786_6ad99cade3_66 = value_66
            value_68 = local_t2p_l786_6ad99cade3_66
            value_69 = value_68.tag
            value_70 = value_69 == 0
            value_71 = value_70
            if not value_70:
                value_72 = local_t2p_l786_6ad99cade3_66
                value_73 = value_72.tag
                value_74 = value_73 == 1
                value_71 = value_74
            if value_71:
                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_75 = value_76
            else:
                value_77 = local_t2p_l786_6ad99cade3_66
                value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_77, "id", True)
                value_75 = value_78
            value_79 = value_75
            value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_39, value_79, True)
            value_81 = local_t2p_l780_fbfd6948bc_35
            value_82 = local_t2p_l769_9461ad846f_0
            value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_82, "external", True)
            value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_83, "uri", True)
            local_t2p_l787_046bc2e8f1_84 = value_84
            value_86 = local_t2p_l787_046bc2e8f1_84
            value_87 = value_86.tag
            value_88 = value_87 == 0
            value_89 = value_88
            if not value_88:
                value_90 = local_t2p_l787_046bc2e8f1_84
                value_91 = value_90.tag
                value_92 = value_91 == 1
                value_89 = value_92
            if value_89:
                def value_94():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_7a70858af028.fn____npm_cache_packages_e149b34141797f1bdf_287c3dcf1a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_94()
                    return _Function(unit_7a70858af028.fn____npm_cache_packages_e149b34141797f1bdf_287c3dcf1a, invoke, clone, state._function_code(unit_7a70858af028.fn____npm_cache_packages_e149b34141797f1bdf_287c3dcf1a), (state, ))
                value_95 = value_94()
                value_96 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(id) => id", False, True, value_95, True)
                value_93 = value_96
            else:
                value_97 = local_t2p_l787_046bc2e8f1_84
                value_93 = value_97
            value_98 = value_93
            value_99 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_81, value_98, True)
            value_100 = local_t2p_l779_c8c1da2317_33
            value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_100, True)
            value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_101, True)
            if value_102:
                value_103 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                local_t2p_l788_cc7389185a_103 = value_103
                value_105 = local_t2p_l788_cc7389185a_103
                value_106 = local_t2p_l780_fbfd6948bc_35
                value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_106, True)
                value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_109 = local_t2p_l779_c8c1da2317_33
                value_110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_109, True)
                value_111 = _Cell(value_110)
                value_112 = _Vector([value_111], 1)
                local_t2p_l789_b9b5eeef75_112 = _Cell(value_112)
                value_114 = local_t2p_l789_b9b5eeef75_112
                value_115 = value_114
                value_116 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_107, value_108, value_115, "uriGenerator", True, True)
                value_117 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_105, "ref", value_116, True)
                value_118 = local_t2p_l788_cc7389185a_103
                value_119 = value_118
                return value_119
            else:
                pass
            value_120 = local_t2p_l781_c47e86511d_37
            value_121 = local_t2p_l774_f1bfee5ad1_5
            value_122 = 1.0
            value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_122,))
            value_124 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_121, value_123, True)
            value_125 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_124, "defId", True)
            local_t2p_l790_c854a6275b_125 = _Cell(value_125)
            while True:
                value_127 = True
                if not value_127:
                    break
                try:
                    value_128 = local_t2p_l790_c854a6275b_125._value if not local_t2p_l790_c854a6275b_125._state else local_t2p_l790_c854a6275b_125.get()
                    value_129 = value_128.tag
                    value_130 = value_129 == 0
                    value_131 = value_130
                    if not value_130:
                        value_132 = local_t2p_l790_c854a6275b_125._value if not local_t2p_l790_c854a6275b_125._state else local_t2p_l790_c854a6275b_125.get()
                        value_133 = value_132.tag
                        value_134 = value_133 == 1
                        value_131 = value_134
                    if value_131:
                        value_135 = local_t2p_l774_f1bfee5ad1_5
                        value_136 = 1.0
                        value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_136,))
                        value_138 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_135, value_137, True)
                        value_139 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_138, "schema", True)
                        value_140 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_139, "id", True)
                        local_t2p_l790_c854a6275b_125._value = value_140
                        local_t2p_l790_c854a6275b_125._state = 0
                    else:
                        raise _Break()
                    value_141 = local_t2p_l790_c854a6275b_125._value if not local_t2p_l790_c854a6275b_125._state else local_t2p_l790_c854a6275b_125.get()
                    value_142 = value_141.tag
                    value_143 = value_142 == 0
                    value_144 = value_143
                    if not value_143:
                        value_145 = local_t2p_l790_c854a6275b_125._value if not local_t2p_l790_c854a6275b_125._state else local_t2p_l790_c854a6275b_125.get()
                        value_146 = value_145.tag
                        value_147 = value_146 == 1
                        value_144 = value_147
                    if value_144:
                        value_148 = "schema"
                        value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_148,))
                        value_150 = local_t2p_l769_9461ad846f_0
                        local_t2p_l791_77a3dcc44d_150 = value_150
                        value_152 = "counter"
                        value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_152,))
                        local_t2p_l792_e80decd9ae_153 = value_153
                        value_155 = local_t2p_l791_77a3dcc44d_150
                        value_156 = local_t2p_l792_e80decd9ae_153
                        value_157 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_155, value_156, True)
                        value_158 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_157, True)
                        local_t2p_l793_344a959441_158 = value_158
                        value_160 = local_t2p_l793_344a959441_158
                        value_161 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_160, 1.0, True)
                        local_t2p_l794_27b0d47a26_161 = value_161
                        value_163 = local_t2p_l791_77a3dcc44d_150
                        value_164 = local_t2p_l792_e80decd9ae_153
                        value_165 = local_t2p_l794_27b0d47a26_161
                        value_166 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_163, value_164, value_165, True, True)
                        value_167 = local_t2p_l793_344a959441_158
                        value_168 = value_167
                        value_169 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_168, True)
                        value_170 = ""
                        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_170,))
                        value_172 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_169, value_171, True)
                        value_173 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_149, value_172, True)
                        local_t2p_l790_c854a6275b_125._value = value_173
                        local_t2p_l790_c854a6275b_125._state = 0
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
            value_174 = local_t2p_l790_c854a6275b_125._value if not local_t2p_l790_c854a6275b_125._state else local_t2p_l790_c854a6275b_125.get()
            value_175 = value_174
            value_176 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_120, value_175, True)
            value_177 = local_t2p_l774_f1bfee5ad1_5
            value_178 = 1.0
            value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_178,))
            value_180 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_177, value_179, True)
            local_t2p_l795_04ea3e215e_180 = value_180
            value_182 = "defId"
            value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_182,))
            local_t2p_l796_5bc983b448_183 = value_183
            value_185 = local_t2p_l781_c47e86511d_37
            value_186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_185, True)
            local_t2p_l797_4bfa0013d6_186 = value_186
            value_188 = local_t2p_l795_04ea3e215e_180
            value_189 = local_t2p_l796_5bc983b448_183
            value_190 = local_t2p_l797_4bfa0013d6_186
            value_191 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_188, value_189, value_190, True, True)
            value_192 = local_t2p_l797_4bfa0013d6_186
            value_193 = value_192
            value_194 = value_193
            value_195 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l798_4cfe301086_195 = value_195
            value_197 = local_t2p_l798_4cfe301086_195
            value_198 = local_t2p_l781_c47e86511d_37
            value_199 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_198, True)
            value_200 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_197, "defId", value_199, True)
            value_201 = local_t2p_l798_4cfe301086_195
            value_202 = ""
            value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_202,))
            value_204 = local_t2p_l780_fbfd6948bc_35
            value_205 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_204, True)
            value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_207 = "__shared"
            value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_207,))
            value_209 = _Cell(value_208)
            value_210 = _Vector([value_209], 1)
            local_t2p_l799_63244c57b8_210 = _Cell(value_210)
            value_212 = local_t2p_l799_63244c57b8_210
            value_213 = value_212
            value_214 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_205, value_206, value_213, "uriGenerator", True, True)
            value_215 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_214, True)
            value_216 = "#/"
            value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_216,))
            value_218 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_215, value_217, True)
            value_219 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_203, value_218, True)
            value_220 = local_t2p_l775_706758f197_7
            value_221 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_220, True)
            value_222 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_221, True)
            value_223 = "/"
            value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_223,))
            value_225 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_222, value_224, True)
            def value_226():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_e8c99d21a8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_226()
                return _Function(unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_e8c99d21a8, invoke, clone, state._function_code(unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_e8c99d21a8), (state, ))
            value_227 = value_226()
            value_228 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:5257", "encodeJSONPointerSegment", 1.0, "function encodeJSONPointerSegment(segment) {\n    return segment.replace(/~/g, \"~0\").replace(/\\//g, \"~1\");\n}", True, True, value_227, True)
            value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_230 = local_t2p_l781_c47e86511d_37
            value_231 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_230, True)
            value_232 = _Cell(value_231)
            value_233 = _Vector([value_232], 1)
            local_t2p_l800_01416cdfca_233 = _Cell(value_233)
            value_235 = local_t2p_l800_01416cdfca_233
            value_236 = value_235
            value_237 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_228, value_229, value_236, "encodeJSONPointerSegment", True, True)
            value_238 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_237, True)
            value_239 = ""
            value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_239,))
            value_241 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_238, value_240, True)
            value_242 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_225, value_241, True)
            value_243 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_219, value_242, True)
            value_244 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_201, "ref", value_243, True)
            value_245 = local_t2p_l798_4cfe301086_195
            value_246 = value_245
            return value_246
        else:
            pass
        value_247 = local_t2p_l776_8a3d472d54_9
        value_248 = "#"
        value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_248,))
        value_250 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_247, value_249, True)
        value_251 = local_t2p_l777_73013fae5a_11
        value_252 = ""
        value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_252,))
        value_254 = local_t2p_l776_8a3d472d54_9
        value_255 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_254, True)
        value_256 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_255, True)
        value_257 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_253, value_256, True)
        value_258 = "/"
        value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_258,))
        value_260 = local_t2p_l775_706758f197_7
        value_261 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_260, True)
        value_262 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_261, True)
        value_263 = "/"
        value_264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_263,))
        value_265 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_262, value_264, True)
        value_266 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_259, value_265, True)
        value_267 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_257, value_266, True)
        value_268 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_251, value_267, True)
        value_269 = local_t2p_l774_f1bfee5ad1_5
        value_270 = 1.0
        value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_270,))
        value_272 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_269, value_271, True)
        value_273 = local_t2p_l770_844ab64cac_1
        value_274 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_273, True)
        value_275 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_272, value_274, True)
        value_276 = value_275
        value_277 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_276,))
        local_t2p_l801_04995216b3_277 = value_277
        value_279 = local_t2p_l801_04995216b3_277
        value_280 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_279, True)
        if value_280:
            value_282 = local_t2p_l774_f1bfee5ad1_5
            value_283 = 1.0
            value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_283,))
            value_285 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_282, value_284, True)
            value_286 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_285, "schema", True)
            value_287 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_286, "id", True)
            value_288 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_287, True)
            value_289 = not (value_288)
            value_290 = value_289
            value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_290,))
            value_281 = value_291
        else:
            value_292 = local_t2p_l801_04995216b3_277
            value_281 = value_292
        value_293 = value_281
        value_294 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_293, True)
        if value_294:
            value_295 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l802_ff0ab0d4d6_295 = value_295
            value_297 = local_t2p_l802_ff0ab0d4d6_295
            value_298 = local_t2p_l776_8a3d472d54_9
            value_299 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_298, True)
            value_300 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_297, "ref", value_299, True)
            value_301 = local_t2p_l802_ff0ab0d4d6_295
            value_302 = value_301
            return value_302
        else:
            pass
        value_303 = local_t2p_l778_53aa33fb10_13
        value_304 = local_t2p_l774_f1bfee5ad1_5
        value_305 = 1.0
        value_306 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_305,))
        value_307 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_304, value_306, True)
        value_308 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_307, "schema", True)
        value_309 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_308, "id", True)
        local_t2p_l803_d977491218_309 = value_309
        value_311 = local_t2p_l803_d977491218_309
        value_312 = value_311.tag
        value_313 = value_312 == 0
        value_314 = value_313
        if not value_313:
            value_315 = local_t2p_l803_d977491218_309
            value_316 = value_315.tag
            value_317 = value_316 == 1
            value_314 = value_317
        if value_314:
            value_319 = "__schema"
            value_320 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_319,))
            value_321 = local_t2p_l769_9461ad846f_0
            local_t2p_l804_35ac0914a3_321 = value_321
            value_323 = "counter"
            value_324 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_323,))
            local_t2p_l805_7b21692dbc_324 = value_324
            value_326 = local_t2p_l804_35ac0914a3_321
            value_327 = local_t2p_l805_7b21692dbc_324
            value_328 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_326, value_327, True)
            value_329 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_328, True)
            local_t2p_l806_16615175a1_329 = value_329
            value_331 = local_t2p_l806_16615175a1_329
            value_332 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_331, 1.0, True)
            local_t2p_l807_11a7516021_332 = value_332
            value_334 = local_t2p_l804_35ac0914a3_321
            value_335 = local_t2p_l805_7b21692dbc_324
            value_336 = local_t2p_l807_11a7516021_332
            value_337 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_334, value_335, value_336, True, True)
            value_338 = local_t2p_l806_16615175a1_329
            value_339 = value_338
            value_340 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_339, True)
            value_341 = ""
            value_342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_341,))
            value_343 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_340, value_342, True)
            value_344 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_320, value_343, True)
            value_318 = value_344
        else:
            value_345 = local_t2p_l803_d977491218_309
            value_318 = value_345
        value_346 = value_318
        value_347 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_303, value_346, True)
        value_348 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l808_fcfd6368a8_348 = value_348
        value_350 = local_t2p_l808_fcfd6368a8_348
        value_351 = local_t2p_l778_53aa33fb10_13
        value_352 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_351, True)
        value_353 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_350, "defId", value_352, True)
        value_354 = local_t2p_l808_fcfd6368a8_348
        value_355 = local_t2p_l777_73013fae5a_11
        value_356 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_355, True)
        def value_357():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_e8c99d21a8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_357()
            return _Function(unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_e8c99d21a8, invoke, clone, state._function_code(unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_e8c99d21a8), (state, ))
        value_358 = value_357()
        value_359 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:5257", "encodeJSONPointerSegment", 1.0, "function encodeJSONPointerSegment(segment) {\n    return segment.replace(/~/g, \"~0\").replace(/\\//g, \"~1\");\n}", True, True, value_358, True)
        value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_361 = local_t2p_l778_53aa33fb10_13
        value_362 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_361, True)
        value_363 = _Cell(value_362)
        value_364 = _Vector([value_363], 1)
        local_t2p_l809_89e6ac0d34_364 = _Cell(value_364)
        value_366 = local_t2p_l809_89e6ac0d34_364
        value_367 = value_366
        value_368 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_359, value_360, value_367, "encodeJSONPointerSegment", True, True)
        value_369 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_356, value_368, True)
        value_370 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_354, "ref", value_369, True)
        value_371 = local_t2p_l808_fcfd6368a8_348
        value_372 = value_371
        return value_372
        value_373 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_373
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bf7776b522 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bf7776b522(state, local_t2p_l1083_5432959034_0, local_t2p_l1084_e30b5e190e_1, local_t2p_l1085_1218bcd9c5_2, local_t2p_l1086_57a3be4a1d_3, local_t2p_l1087_3316335c97_4, local_t2p_l1088_6ec90a5108_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bf7776b522"
    if not _by_value:
        local_t2p_l1083_5432959034_0 = local_t2p_l1083_5432959034_0._value if not local_t2p_l1083_5432959034_0._state else local_t2p_l1083_5432959034_0.get()
        local_t2p_l1084_e30b5e190e_1 = local_t2p_l1084_e30b5e190e_1._value if not local_t2p_l1084_e30b5e190e_1._state else local_t2p_l1084_e30b5e190e_1.get()
        local_t2p_l1088_6ec90a5108_5 = local_t2p_l1088_6ec90a5108_5._value if not local_t2p_l1088_6ec90a5108_5._state else local_t2p_l1088_6ec90a5108_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf7776b522, unit_232313f05355, unit_42743286b416, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_b4498f1e517c, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf7776b522:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_d as unit_42743286b416
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_7 as unit_b4498f1e517c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf7776b522 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ctx", False, True)
        local_t2p_l1089_a8052eb324_7 = value_7
        value_9 = local_t2p_l1089_a8052eb324_7
        def value_10():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_42743286b416.fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_10()
            return _Function(unit_42743286b416.fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980, invoke, clone, state._function_code(unit_42743286b416.fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980), (state, ))
        value_11 = value_10()
        value_12 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:771", "initializeContext", 1.0, "function initializeContext(params) {\n    // Normalize target: convert old non-hyphenated versions to hyphenated versions\n    let target = params?.target ?? \"draft-2020-12\";\n    if (target === \"draft-4\")\n        target = \"draft-04\";\n    if (target === \"draft-7\")\n        target = \"draft-07\";\n    return {\n        processors: params.processors ?? {},\n        metadataRegistry: params?.metadata ?? globalRegistry,\n        target,\n        unrepresentable: params?.unrepresentable ?? \"throw\",\n        override: params?.override ?? (() => { }),\n        io: params?.io ?? \"output\",\n        counter: 0,\n        seen: new Map(),\n        sharedDefsExtractedFor: undefined,\n        sharedEmitDoneFor: undefined,\n        cycles: params?.cycles ?? \"ref\",\n        reused: params?.reused ?? \"inline\",\n        intersections: [],\n        deferred: [],\n        external: params?.external ?? undefined,\n    };\n}", True, True, value_11, True)
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1090_04032e6ced_14 = value_14
        value_16 = local_t2p_l1090_04032e6ced_14
        value_17 = local_t2p_l1088_6ec90a5108_5
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_16, value_17, True)
        value_19 = local_t2p_l1090_04032e6ced_14
        value_20 = local_t2p_l1084_e30b5e190e_1
        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_19, "processors", value_20, True)
        value_22 = local_t2p_l1090_04032e6ced_14
        value_23 = value_22
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l1091_b2f5ec971b_25 = _Cell(value_25)
        value_27 = local_t2p_l1091_b2f5ec971b_25
        value_28 = value_27
        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_12, value_13, value_28, "initializeContext", True, True)
        value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_29, True)
        def value_31():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_31()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f), (state, ))
        value_32 = value_31()
        value_33 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:2563", "processSchema", 2.0, "function processSchema(schema, ctx, _params = { path: [], schemaPath: [] }) {\n    var _a;\n    const def = schema._zod.def;\n    // check for schema in seens\n    const seen = ctx.seen.get(schema);\n    if (seen) {\n        seen.count++;\n        // check if cycle\n        const isCycle = _params.schemaPath.includes(schema);\n        if (isCycle) {\n            seen.cycle = _params.path;\n        }\n        return seen.schema;\n    }\n    // initialize\n    const result = { schema: {}, count: 1, cycle: undefined, path: _params.path };\n    ctx.seen.set(schema, result);\n    ctx.sharedDefsExtractedFor = undefined;\n    ctx.sharedEmitDoneFor = undefined;\n    // custom method overrides default behavior\n    const overrideSchema = schema._zod.toJSONSchema?.();\n    if (overrideSchema) {\n        result.schema = overrideSchema;\n    }\n    else {\n        const params = {\n            ..._params,\n            schemaPath: [..._params.schemaPath, schema],\n            path: _params.path,\n        };\n        if (schema._zod.processJSONSchema) {\n            schema._zod.processJSONSchema(ctx, result.schema, params);\n        }\n        else {\n            const _json = result.schema;\n            const processor = ctx.processors[def.type];\n            if (!processor) {\n                throw new Error(`[toJSONSchema]: Non-representable type encountered: ${def.type}`);\n            }\n            processor(schema, ctx, _json, params);\n        }\n        const parent = schema._zod.parent;\n        if (parent) {\n            // Also set ref if processor didn't (for inheritance)\n            if (!result.ref)\n                result.ref = parent;\n            processSchema(parent, ctx, params);\n            ctx.seen.get(parent).isParent = true;\n        }\n    }\n    // metadata\n    const meta = ctx.metadataRegistry.get(schema);\n    if (meta)\n        assignProps(result.schema, meta);\n    if (ctx.io === \"input\" && isTransforming(schema)) {\n        // examples/defaults only apply to output type of pipe\n        delete result.schema.examples;\n        delete result.schema.default;\n    }\n    // set prefault as default\n    if (ctx.io === \"input\" && \"_prefault\" in result.schema)\n        (_a = result.schema).default ?? (_a.default = result.schema._prefault);\n    delete result.schema._prefault;\n    // pulling fresh from ctx.seen in case it was overwritten\n    const _result = ctx.seen.get(schema);\n    return _result.schema;\n}", True, True, value_32, True)
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_35 = local_t2p_l1083_5432959034_0
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l1089_a8052eb324_7
        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37, True)
        value_39 = _Cell(value_38)
        value_40 = _Vector([value_36, value_39], 2)
        local_t2p_l1092_b1d9b8ff39_40 = _Cell(value_40)
        value_42 = local_t2p_l1092_b1d9b8ff39_40
        value_43 = value_42
        value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_33, value_34, value_43, "processSchema", True, True)
        def value_45():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_cd2a48672c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_45()
            return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_cd2a48672c, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_cd2a48672c), (state, ))
        value_46 = value_45()
        value_47 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:5372", "extractDefs", 2.0, "function extractDefs(ctx, schema\n// params: EmitParams\n) {\n    // iterate over seen map;\n    const root = ctx.seen.get(schema);\n    if (!root)\n        throw new Error(\"Unprocessed schema. This is a bug in Zod.\");\n    // With `external` set, every registered schema resolves through the external branch of `makeURI`, so the root branch below produces the same ref the external branch would — this pass is identical whichever schema it is called with, and only needs to run once.\n    if (ctx.external && ctx.sharedDefsExtractedFor === ctx.external)\n        return;\n    // Track ids to detect duplicates across different schemas\n    const idToSchema = new Map();\n    for (const entry of ctx.seen.entries()) {\n        const id = ctx.metadataRegistry.get(entry[0])?.id;\n        if (id) {\n            const existing = idToSchema.get(id);\n            if (existing && existing !== entry[0]) {\n                throw new Error(`Duplicate schema id \"${id}\" detected during JSON Schema conversion. Two different schemas cannot share the same id when converted together.`);\n            }\n            idToSchema.set(id, entry[0]);\n        }\n    }\n    // returns a ref to the schema defId will be empty if the ref points to an external schema (or #)\n    const makeURI = (entry) => {\n        // comparing the seen objects because sometimes multiple schemas map to the same seen object. e.g. lazy\n        // external is configured\n        const defsSegment = ctx.target === \"draft-2020-12\" ? \"$defs\" : \"definitions\";\n        if (ctx.external) {\n            const externalId = ctx.external.registry.get(entry[0])?.id; // ?? \"__shared\";// `__schema${ctx.counter++}`;\n            // check if schema is in the external registry\n            const uriGenerator = ctx.external.uri ?? ((id) => id);\n            if (externalId) {\n                return { ref: uriGenerator(externalId) };\n            }\n            // otherwise, add to __shared\n            const id = entry[1].defId ?? entry[1].schema.id ?? `schema${ctx.counter++}`;\n            entry[1].defId = id; // set defId so it will be reused if needed\n            return { defId: id, ref: `${uriGenerator(\"__shared\")}#/${defsSegment}/${encodeJSONPointerSegment(id)}` };\n        }\n        const uriPrefix = `#`;\n        const defUriPrefix = `${uriPrefix}/${defsSegment}/`;\n        // an id-less root has nowhere to be extracted to, so it stays inline and self-references as `#`\n        if (entry[1] === root && !entry[1].schema.id) {\n            return { ref: uriPrefix };\n        }\n        // self-contained schema\n        const defId = entry[1].schema.id ?? `__schema${ctx.counter++}`;\n        return { defId, ref: defUriPrefix + encodeJSONPointerSegment(defId) };\n    };\n    // stored cached version in `def` property remove all properties, set $ref\n    const extractToDef = (entry) => {\n        // if the schema is already a reference, do not extract it\n        if (entry[1].schema.$ref) {\n            return;\n        }\n        const seen = entry[1];\n        const { ref, defId } = makeURI(entry);\n        seen.def = { ...seen.schema };\n        // defId won't be set if the schema is a reference to an external schema or if the schema is the root schema\n        if (defId)\n            seen.defId = defId;\n        // wipe away all properties except $ref\n        const schema = seen.schema;\n        for (const key in schema) {\n            delete schema[key];\n        }\n        schema.$ref = ref;\n    };\n    // throw on cycles\n    // break cycles\n    if (ctx.cycles === \"throw\") {\n        for (const entry of ctx.seen.entries()) {\n            const seen = entry[1];\n            if (seen.cycle) {\n                throw new Error(\"Cycle detected: \" +\n                    `#/${seen.cycle?.join(\"/\")}/<root>` +\n                    '\\n\\nSet the `cycles` parameter to `\"ref\"` to resolve cyclical schemas with defs.');\n            }\n        }\n    }\n    // extract schemas into $defs\n    for (const entry of ctx.seen.entries()) {\n        const seen = entry[1];\n        // convert root schema to # $ref\n        if (schema === entry[0]) {\n            extractToDef(entry); // this has special handling for the root schema\n            continue;\n        }\n        // extract schemas that are in the external registry\n        if (ctx.external) {\n            const ext = ctx.external.registry.get(entry[0])?.id;\n            if (schema !== entry[0] && ext) {\n                extractToDef(entry);\n                continue;\n            }\n        }\n        // extract schemas with `id` meta\n        const id = ctx.metadataRegistry.get(entry[0])?.id;\n        if (id) {\n            extractToDef(entry);\n            continue;\n        }\n        // break cycles\n        if (seen.cycle) {\n            // any\n            extractToDef(entry);\n            continue;\n        }\n        // extract reused schemas\n        if (seen.count > 1) {\n            if (ctx.reused === \"ref\") {\n                extractToDef(entry);\n            }\n        }\n    }\n    if (ctx.external)\n        ctx.sharedDefsExtractedFor = ctx.external;\n}", True, True, value_46, True)
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_49 = local_t2p_l1089_a8052eb324_7
        value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49, True)
        value_51 = _Cell(value_50)
        value_52 = local_t2p_l1083_5432959034_0
        value_53 = _Cell(value_52)
        value_54 = _Vector([value_51, value_53], 2)
        local_t2p_l1093_c475a4fb51_54 = _Cell(value_54)
        value_56 = local_t2p_l1093_c475a4fb51_54
        value_57 = value_56
        value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_47, value_48, value_57, "extractDefs", True, True)
        def value_59():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_ffcf3a26fc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_59()
            return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_ffcf3a26fc, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_ffcf3a26fc), (state, ))
        value_60 = value_59()
        value_61 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:18011", "finalize", 2.0, "function finalize(ctx, schema) {\n    const root = ctx.seen.get(schema);\n    if (!root)\n        throw new Error(\"Unprocessed schema. This is a bug in Zod.\");\n    // flatten refs - inherit properties from parent schemas\n    const flattenRef = (zodSchema) => {\n        const seen = ctx.seen.get(zodSchema);\n        // already processed\n        if (seen.ref === null)\n            return;\n        const schema = seen.def ?? seen.schema;\n        const _cached = { ...schema };\n        const ref = seen.ref;\n        seen.ref = null; // prevent infinite recursion\n        if (ref) {\n            flattenRef(ref);\n            const refSeen = ctx.seen.get(ref);\n            const refSchema = refSeen.schema;\n            // merge referenced schema into current\n            if (refSchema.$ref && (ctx.target === \"draft-07\" || ctx.target === \"draft-04\" || ctx.target === \"openapi-3.0\")) {\n                // older drafts can't combine $ref with other properties\n                schema.allOf = schema.allOf ?? [];\n                schema.allOf.push(refSchema);\n            }\n            else {\n                assignProps(schema, refSchema);\n            }\n            // restore child's own properties (child wins)\n            assignProps(schema, _cached);\n            const isParentRef = zodSchema._zod.parent === ref;\n            // For parent chain, child is a refinement - remove parent-only properties\n            if (isParentRef) {\n                for (const key in schema) {\n                    if (key === \"$ref\" || key === \"allOf\")\n                        continue;\n                    if (!(key in _cached)) {\n                        delete schema[key];\n                    }\n                }\n            }\n            // When ref was extracted to $defs, remove properties that match the definition\n            if (refSchema.$ref && refSeen.def) {\n                for (const key in schema) {\n                    if (key === \"$ref\" || key === \"allOf\")\n                        continue;\n                    if (key in refSeen.def && JSON.stringify(schema[key]) === JSON.stringify(refSeen.def[key])) {\n                        delete schema[key];\n                    }\n                }\n            }\n        }\n        // If parent was extracted (has $ref), propagate $ref to this schema. This handles cases like: readonly().meta({id}).describe() where processor sets ref to innerType but parent should be referenced\n        const parent = zodSchema._zod.parent;\n        if (parent && parent !== ref) {\n            // Ensure parent is processed first so its def has inherited properties\n            flattenRef(parent);\n            const parentSeen = ctx.seen.get(parent);\n            if (parentSeen?.schema.$ref) {\n                schema.$ref = parentSeen.schema.$ref;\n                // De-duplicate with parent's definition\n                if (parentSeen.def) {\n                    for (const key in schema) {\n                        if (key === \"$ref\" || key === \"allOf\")\n                            continue;\n                        if (key in parentSeen.def && JSON.stringify(schema[key]) === JSON.stringify(parentSeen.def[key])) {\n                            delete schema[key];\n                        }\n                    }\n                }\n            }\n        }\n        // execute overrides\n        ctx.override({\n            zodSchema: zodSchema,\n            jsonSchema: schema,\n            path: seen.path ?? [],\n        });\n    };\n    // Flattening walks the whole map and clears each `ref` as it goes, so a second call over the same map is a no-op scan. Skip it outright once it has run for a registry conversion.\n    if (!ctx.external || ctx.sharedEmitDoneFor !== ctx.external) {\n        for (const entry of [...ctx.seen.entries()].reverse()) {\n            flattenRef(entry[0]);\n        }\n        if (ctx.target !== \"openapi-3.0\") {\n            for (const entry of ctx.seen.entries()) {\n                compactTypeUnion(entry[1].def ?? entry[1].schema);\n            }\n        }\n        for (const rewrite of ctx.deferred)\n            rewrite();\n        // After flattening, every member that was extracted is a `$ref`, so the fold sees the final shape. A schema that inherits an intersection — through `z.lazy`, or any `ref` chain — holds the same `allOf` array, so fold by array identity to catch every copy.\n        if (ctx.intersections.length) {\n            const carriers = new Map();\n            for (const seen of ctx.seen.values()) {\n                for (const json of [seen.schema, seen.def]) {\n                    const allOf = json?.allOf;\n                    if (!Array.isArray(allOf))\n                        continue;\n                    const existing = carriers.get(allOf);\n                    if (existing)\n                        existing.push(json);\n                    else\n                        carriers.set(allOf, [json]);\n                }\n            }\n            for (const allOf of ctx.intersections) {\n                for (const json of carriers.get(allOf) ?? [])\n                    foldIntersection(json);\n            }\n        }\n    }\n    const result = {};\n    if (ctx.target === \"draft-2020-12\") {\n        result.$schema = \"https://json-schema.org/draft/2020-12/schema\";\n    }\n    else if (ctx.target === \"draft-07\") {\n        result.$schema = \"http://json-schema.org/draft-07/schema#\";\n    }\n    else if (ctx.target === \"draft-04\") {\n        result.$schema = \"http://json-schema.org/draft-04/schema#\";\n    }\n    else if (ctx.target === \"openapi-3.0\") {\n        // OpenAPI 3.0 schema objects should not include a $schema property\n    }\n    else {\n        // Arbitrary string values are allowed but won't have a $schema property set\n    }\n    if (ctx.external?.uri) {\n        const id = ctx.external.registry.get(schema)?.id;\n        if (!id)\n            throw new Error(\"Schema is missing an `id` property\");\n        result.$id = ctx.external.uri(id);\n    }\n    // when the root was extracted into $defs, `root.schema` is the `$ref` wrapper and `root.def` is the body that now lives under $defs\n    assignProps(result, root.defId ? root.schema : (root.def ?? root.schema));\n    // The `id` in `.meta()` is a Zod-specific registration tag used to extract schemas into $defs — it is not user-facing JSON Schema metadata. Strip it from the output body where it would otherwise leak. The id is preserved implicitly via the $defs key (and via $ref paths).\n    const rootMetaId = ctx.metadataRegistry.get(schema)?.id;\n    if (rootMetaId !== undefined && result.id === rootMetaId)\n        delete result.id;\n    // build defs object. With `external`, `defs` is the shared object every schema writes into, so the same entries are reassigned on every call. Without it, `defs` is fresh per call and must be rebuilt.\n    const defs = ctx.external?.defs ?? {};\n    if (!ctx.external || ctx.sharedEmitDoneFor !== ctx.external) {\n        for (const entry of ctx.seen.entries()) {\n            const seen = entry[1];\n            if (seen.def && seen.defId) {\n                if (seen.def.id === seen.defId)\n                    delete seen.def.id;\n                assignProp(defs, seen.defId, seen.def);\n            }\n        }\n    }\n    if (ctx.external)\n        ctx.sharedEmitDoneFor = ctx.external;\n    // set definitions in result\n    if (ctx.external) {\n    }\n    else {\n        if (Object.keys(defs).length > 0) {\n            if (ctx.target === \"draft-2020-12\") {\n                result.$defs = defs;\n            }\n            else {\n                result.definitions = defs;\n            }\n        }\n    }\n    try {\n        // this \"finalizes\" this schema and ensures all cycles are removed each call to finalize() is functionally independent though the seen map is shared\n        const finalized = JSON.parse(JSON.stringify(result));\n        Object.defineProperty(finalized, \"~standard\", {\n            value: {\n                ...schema[\"~standard\"],\n                jsonSchema: {\n                    input: createStandardJSONSchemaMethod(schema, \"input\", ctx.processors),\n                    output: createStandardJSONSchemaMethod(schema, \"output\", ctx.processors),\n                },\n            },\n            enumerable: false,\n            writable: false,\n        });\n        return finalized;\n    }\n    catch (_err) {\n        throw new Error(\"Error converting schema to JSON.\");\n    }\n}", True, True, value_60, True)
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_63 = local_t2p_l1089_a8052eb324_7
        value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63, True)
        value_65 = _Cell(value_64)
        value_66 = local_t2p_l1083_5432959034_0
        value_67 = _Cell(value_66)
        value_68 = _Vector([value_65, value_67], 2)
        local_t2p_l1094_94c0690383_68 = _Cell(value_68)
        value_70 = local_t2p_l1094_94c0690383_68
        value_71 = value_70
        value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_61, value_62, value_71, "finalize", True, True)
        return value_72
        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_73
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cd525382fc = False
def fn____npm_cache_packages_e149b34141797f1bdf_cd525382fc(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cd525382fc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd525382fc, unit_73e301235121, unit_b4498f1e517c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd525382fc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_7 as unit_b4498f1e517c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd525382fc = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_cd2a48672c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_cd2a48672c, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_cd2a48672c), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:5372", "extractDefs", 2.0, "function extractDefs(ctx, schema\n// params: EmitParams\n) {\n    // iterate over seen map;\n    const root = ctx.seen.get(schema);\n    if (!root)\n        throw new Error(\"Unprocessed schema. This is a bug in Zod.\");\n    // With `external` set, every registered schema resolves through the external branch of `makeURI`, so the root branch below produces the same ref the external branch would — this pass is identical whichever schema it is called with, and only needs to run once.\n    if (ctx.external && ctx.sharedDefsExtractedFor === ctx.external)\n        return;\n    // Track ids to detect duplicates across different schemas\n    const idToSchema = new Map();\n    for (const entry of ctx.seen.entries()) {\n        const id = ctx.metadataRegistry.get(entry[0])?.id;\n        if (id) {\n            const existing = idToSchema.get(id);\n            if (existing && existing !== entry[0]) {\n                throw new Error(`Duplicate schema id \"${id}\" detected during JSON Schema conversion. Two different schemas cannot share the same id when converted together.`);\n            }\n            idToSchema.set(id, entry[0]);\n        }\n    }\n    // returns a ref to the schema defId will be empty if the ref points to an external schema (or #)\n    const makeURI = (entry) => {\n        // comparing the seen objects because sometimes multiple schemas map to the same seen object. e.g. lazy\n        // external is configured\n        const defsSegment = ctx.target === \"draft-2020-12\" ? \"$defs\" : \"definitions\";\n        if (ctx.external) {\n            const externalId = ctx.external.registry.get(entry[0])?.id; // ?? \"__shared\";// `__schema${ctx.counter++}`;\n            // check if schema is in the external registry\n            const uriGenerator = ctx.external.uri ?? ((id) => id);\n            if (externalId) {\n                return { ref: uriGenerator(externalId) };\n            }\n            // otherwise, add to __shared\n            const id = entry[1].defId ?? entry[1].schema.id ?? `schema${ctx.counter++}`;\n            entry[1].defId = id; // set defId so it will be reused if needed\n            return { defId: id, ref: `${uriGenerator(\"__shared\")}#/${defsSegment}/${encodeJSONPointerSegment(id)}` };\n        }\n        const uriPrefix = `#`;\n        const defUriPrefix = `${uriPrefix}/${defsSegment}/`;\n        // an id-less root has nowhere to be extracted to, so it stays inline and self-references as `#`\n        if (entry[1] === root && !entry[1].schema.id) {\n            return { ref: uriPrefix };\n        }\n        // self-contained schema\n        const defId = entry[1].schema.id ?? `__schema${ctx.counter++}`;\n        return { defId, ref: defUriPrefix + encodeJSONPointerSegment(defId) };\n    };\n    // stored cached version in `def` property remove all properties, set $ref\n    const extractToDef = (entry) => {\n        // if the schema is already a reference, do not extract it\n        if (entry[1].schema.$ref) {\n            return;\n        }\n        const seen = entry[1];\n        const { ref, defId } = makeURI(entry);\n        seen.def = { ...seen.schema };\n        // defId won't be set if the schema is a reference to an external schema or if the schema is the root schema\n        if (defId)\n            seen.defId = defId;\n        // wipe away all properties except $ref\n        const schema = seen.schema;\n        for (const key in schema) {\n            delete schema[key];\n        }\n        schema.$ref = ref;\n    };\n    // throw on cycles\n    // break cycles\n    if (ctx.cycles === \"throw\") {\n        for (const entry of ctx.seen.entries()) {\n            const seen = entry[1];\n            if (seen.cycle) {\n                throw new Error(\"Cycle detected: \" +\n                    `#/${seen.cycle?.join(\"/\")}/<root>` +\n                    '\\n\\nSet the `cycles` parameter to `\"ref\"` to resolve cyclical schemas with defs.');\n            }\n        }\n    }\n    // extract schemas into $defs\n    for (const entry of ctx.seen.entries()) {\n        const seen = entry[1];\n        // convert root schema to # $ref\n        if (schema === entry[0]) {\n            extractToDef(entry); // this has special handling for the root schema\n            continue;\n        }\n        // extract schemas that are in the external registry\n        if (ctx.external) {\n            const ext = ctx.external.registry.get(entry[0])?.id;\n            if (schema !== entry[0] && ext) {\n                extractToDef(entry);\n                continue;\n            }\n        }\n        // extract schemas with `id` meta\n        const id = ctx.metadataRegistry.get(entry[0])?.id;\n        if (id) {\n            extractToDef(entry);\n            continue;\n        }\n        // break cycles\n        if (seen.cycle) {\n            // any\n            extractToDef(entry);\n            continue;\n        }\n        // extract reused schemas\n        if (seen.count > 1) {\n            if (ctx.reused === \"ref\") {\n                extractToDef(entry);\n            }\n        }\n    }\n    if (ctx.external)\n        ctx.sharedDefsExtractedFor = ctx.external;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2fe9f90d0d = False
def fn____npm_cache_packages_e149b34141797f1bdf_2fe9f90d0d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2fe9f90d0d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2fe9f90d0d, unit_1cd8e40752bf
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2fe9f90d0d:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2fe9f90d0d = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9fe5025e50
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
