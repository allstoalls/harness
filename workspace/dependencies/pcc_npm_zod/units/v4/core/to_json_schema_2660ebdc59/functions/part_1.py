# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_6e6dc1d2e1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6e6dc1d2e1(state, local_t2p_l438_aa2616c465_0, local_t2p_l439_3c123da189_1, local_t2p_l440_8d797c0d3a_2, local_t2p_l441_8510a59661_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6e6dc1d2e1"
    if not _by_value:
        local_t2p_l441_8510a59661_3 = local_t2p_l441_8510a59661_3._value if not local_t2p_l441_8510a59661_3._state else local_t2p_l441_8510a59661_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e6dc1d2e1, unit_1cd8e40752bf, unit_232313f05355, unit_316a08267009, unit_32323df03657, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e5ce1b0e2243, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e6dc1d2e1:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_3 as unit_316a08267009
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_8 as unit_32323df03657
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_5 as unit_e5ce1b0e2243
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e6dc1d2e1 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "allOf", False, True)
        local_t2p_l442_981916214f_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "unions", False, True)
        local_t2p_l443_7cdff1acde_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "folded", True, True)
        local_t2p_l444_0c7325cf67_9 = value_9
        value_11 = local_t2p_l442_981916214f_5
        value_12 = local_t2p_l441_8510a59661_3
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "allOf", True)
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_13, True)
        value_15 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
        local_t2p_l445_8af2c7bced_15 = value_15
        value_17 = local_t2p_l445_8af2c7bced_15
        value_18 = "isArray"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_17, value_19, True)
        local_t2p_l446_a340583acc_20 = value_20
        value_22 = local_t2p_l445_8af2c7bced_15
        value_23 = local_t2p_l446_a340583acc_20
        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_22, value_23, True)
        local_t2p_l447_55e12650b7_24 = value_24
        value_26 = local_t2p_l447_55e12650b7_24
        value_27 = local_t2p_l445_8af2c7bced_15
        value_28 = local_t2p_l446_a340583acc_20
        value_29 = local_t2p_l442_981916214f_5
        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29, True)
        value_31 = _Cell(value_30)
        value_32 = _Vector([value_31], 1)
        local_t2p_l448_5962b1b3fa_32 = _Cell(value_32)
        value_34 = local_t2p_l448_5962b1b3fa_32
        value_35 = value_34
        value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_26, value_27, value_28, value_35, True)
        value_37 = value_36
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_37, True)
        value_39 = not (value_38)
        value_40 = value_39
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_40,))
        local_t2p_l449_a4336b834a_41 = value_41
        value_43 = local_t2p_l449_a4336b834a_41
        value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_43, True)
        if value_44:
            value_46 = local_t2p_l449_a4336b834a_41
            value_45 = value_46
        else:
            value_47 = local_t2p_l442_981916214f_5
            value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47, True)
            value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_48, "length", True)
            value_50 = 2.0
            value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_50,))
            value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_49, value_51, "Lt", True)
            value_53 = value_52
            value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_53,))
            value_45 = value_54
        value_55 = value_45
        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_55, True)
        if value_56:
            value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            raise _Return(value_57)
        else:
            pass
        value_58 = state.global____npm_cache_packages_e149b34141797f1bdf_bf4161540c
        value_58 = value_58._value if not value_58._state else value_58.get()
        value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_58, "FOLDABLE_KEYS", True)
        value_60 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_59, True)
        local_t2p_l450_ac16e4845a_60 = value_60
        value_62 = local_t2p_l450_ac16e4845a_60
        value_63 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_62, 0.0, True)
        local_t2p_l451_be64301109_63 = value_63
        value_65 = None
        try:
            try:
                while True:
                    value_67 = local_t2p_l451_be64301109_63
                    value_68 = value_67 >= 0.0
                    value_69 = value_68
                    if not value_69:
                        break
                    try:
                        def value_70():
                            nonlocal local_t2p_l441_8510a59661_3, local_t2p_l451_be64301109_63
                            value_71 = local_t2p_l450_ac16e4845a_60
                            value_72 = local_t2p_l451_be64301109_63
                            value_73 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_71, value_72, True)
                            value_74 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, value_73, True)
                            local_t2p_l452_bb5b1c697e_74 = value_74
                            value_76 = local_t2p_l441_8510a59661_3
                            value_77 = local_t2p_l452_bb5b1c697e_74
                            value_78 = value_77
                            value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
                            value_80 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_76, value_79, True)
                            value_81 = value_80
                            value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_81,))
                            value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_82, True)
                            if value_83:
                                value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                raise _Return(value_84)
                            else:
                                pass
                        value_70()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_85():
                            nonlocal local_t2p_l441_8510a59661_3, local_t2p_l451_be64301109_63
                            value_86 = local_t2p_l450_ac16e4845a_60
                            value_87 = local_t2p_l451_be64301109_63
                            value_88 = value_87 + 1.0
                            value_89 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_86, value_88, True)
                            local_t2p_l451_be64301109_63 = value_89
                        value_85()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_66:
                if value_66.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l453_89415d9cf4_89 = _Cell(value_66.value)
                    value_91 = None
                    try:
                        try:
                            def value_93():
                                nonlocal local_t2p_l441_8510a59661_3, local_t2p_l451_be64301109_63
                                value_94 = local_t2p_l450_ac16e4845a_60
                                value_95 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_94, True)
                            value_93()
                        except _Thrown as value_92:
                            if value_92.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l454_5c168e2a85_95 = _Cell(value_92.value)
                            else:
                                raise
                    except BaseException as value_92:
                        value_91 = value_92
                    if not isinstance(value_91, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_91):
                                pass
                        except BaseException as value_92:
                            value_91 = value_92
                    if value_91 is not None:
                        raise value_91
                    value_97 = local_t2p_l453_89415d9cf4_89._value if not local_t2p_l453_89415d9cf4_89._state else local_t2p_l453_89415d9cf4_89.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_97, True)
                else:
                    raise
        except BaseException as value_66:
            value_65 = value_66
        if not isinstance(value_65, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_65):
                    value_98 = local_t2p_l450_ac16e4845a_60
                    value_99 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_98, True)
            except BaseException as value_66:
                value_65 = value_66
        if value_65 is not None:
            raise value_65
        value_100 = local_t2p_l443_7cdff1acde_7
        value_101 = local_t2p_l442_981916214f_5
        value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_101, True)
        local_t2p_l455_0676711305_102 = value_102
        value_104 = local_t2p_l455_0676711305_102
        value_105 = "filter"
        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
        value_107 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_104, value_106, True)
        local_t2p_l456_b9221b7e47_107 = value_107
        value_109 = local_t2p_l455_0676711305_102
        value_110 = local_t2p_l456_b9221b7e47_107
        value_111 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_109, value_110, True)
        local_t2p_l457_5c93c63624_111 = value_111
        value_113 = local_t2p_l457_5c93c63624_111
        value_114 = local_t2p_l455_0676711305_102
        value_115 = local_t2p_l456_b9221b7e47_107
        def value_116():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_e5ce1b0e2243.fn____npm_cache_packages_e149b34141797f1bdf_019a7112c5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_116()
            return _Function(unit_e5ce1b0e2243.fn____npm_cache_packages_e149b34141797f1bdf_019a7112c5, invoke, clone, state._function_code(unit_e5ce1b0e2243.fn____npm_cache_packages_e149b34141797f1bdf_019a7112c5), (state, ))
        value_117 = value_116()
        value_118 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(m) => UNION_KEYS.some((k) => Array.isArray(m[k]))", False, True, value_117, True)
        value_119 = _Cell(value_118)
        value_120 = _Vector([value_119], 1)
        local_t2p_l458_738c2d6f83_120 = _Cell(value_120)
        value_122 = local_t2p_l458_738c2d6f83_120
        value_123 = value_122
        value_124 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_113, value_114, value_115, value_123, True)
        value_125 = value_124
        value_126 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_100, value_125, True)
        value_127 = local_t2p_l444_0c7325cf67_9
        value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_129 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_127, value_128, True)
        value_130 = local_t2p_l443_7cdff1acde_7
        value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_130, True)
        value_132 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_131, "length", True)
        value_133 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_132, True)
        value_134 = not (value_133)
        value_135 = value_134
        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_135,))
        value_137 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_136, True)
        if value_137:
            def value_138():
                def invoke(argument0, argument1, argument2, argument3):
                    return fn____npm_cache_packages_e149b34141797f1bdf_4e19576038(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_138()
                return _Function(fn____npm_cache_packages_e149b34141797f1bdf_4e19576038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_4e19576038), (state, ))
            value_139 = value_138()
            value_140 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:13220", "foldObjects", 1.0, "function foldObjects(members) {\n    const objects = [];\n    for (const member of members) {\n        // A boolean subschema is legal JSON Schema and carries no keywords to fold.\n        if (typeof member !== \"object\" || member.type !== \"object\")\n            return null;\n        for (const key in member) {\n            if (!FOLDABLE_KEYS.has(key))\n                return null;\n        }\n        objects.push(member);\n    }\n    const properties = {};\n    const required = new Set();\n    for (const object of objects) {\n        for (const key in object.properties) {\n            // `in` would report a `__proto__` key as already present via the prototype chain and skip it.\n            if (Object.prototype.hasOwnProperty.call(properties, key))\n                continue;\n            // Every member constrains this key: the ones that declare it say how, and a `catchall` member constrains it too even though it does not name it. The key has to satisfy all of them, which is the same intersection one level down.\n            const parts = [];\n            for (const other of objects) {\n                const part = other.properties?.[key] ?? undeclaredConstraint(other);\n                if (part === null || part === undefined)\n                    continue;\n                if (!parts.some((seen) => JSON.stringify(seen) === JSON.stringify(part)))\n                    parts.push(part);\n            }\n            const merged = parts.length === 1\n                ? parts[0]\n                : (foldObjects(parts) ?? { allOf: parts });\n            assignProp(properties, key, merged);\n        }\n        for (const key of object.required ?? [])\n            required.add(key);\n    }\n    const folded = { type: \"object\", properties };\n    if (required.size)\n        folded.required = [...required];\n    // A key no member declares is rejected only when every member rejects it, so the fold is closed only when every member is. Otherwise it carries whatever the `catchall` members demand of such a key.\n    if (objects.every((object) => object.additionalProperties === false)) {\n        folded.additionalProperties = false;\n    }\n    else {\n        const constraints = [];\n        for (const object of objects) {\n            const constraint = undeclaredConstraint(object);\n            if (constraint && !constraints.some((seen) => JSON.stringify(seen) === JSON.stringify(constraint)))\n                constraints.push(constraint);\n        }\n        if (constraints.length === 1)\n            folded.additionalProperties = constraints[0];\n        else if (constraints.length > 1)\n            folded.additionalProperties = { allOf: constraints };\n    }\n    return folded;\n}", True, True, value_139, True)
            value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_142 = local_t2p_l442_981916214f_5
            value_143 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_142, True)
            value_144 = _Cell(value_143)
            value_145 = _Vector([value_144], 1)
            local_t2p_l459_f025a8fe43_145 = _Cell(value_145)
            value_147 = local_t2p_l459_f025a8fe43_145
            value_148 = value_147
            value_149 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_140, value_141, value_148, "foldObjects", True, True)
            local_t2p_l460_9b507ad7c4_149 = value_149
            value_151 = local_t2p_l444_0c7325cf67_9
            value_152 = local_t2p_l460_9b507ad7c4_149
            value_153 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_151, value_152, True)
            value_154 = local_t2p_l460_9b507ad7c4_149
            value_155 = value_154
            value_156 = value_155
        else:
            value_157 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "union", False, True)
            local_t2p_l461_2459c399db_157 = value_157
            value_159 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "keyword", False, True)
            local_t2p_l462_8dbc4a143e_159 = value_159
            value_161 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "rest", False, True)
            local_t2p_l463_04970c883d_161 = value_161
            value_163 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "branches", False, True)
            local_t2p_l464_06b95a23fa_163 = value_163
            value_165 = local_t2p_l461_2459c399db_157
            value_166 = local_t2p_l443_7cdff1acde_7
            value_167 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_166, True)
            value_168 = 0.0
            value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_168,))
            value_170 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_167, value_169, True)
            value_171 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_165, value_170, True)
            value_172 = local_t2p_l462_8dbc4a143e_159
            value_173 = state.global____npm_cache_packages_e149b34141797f1bdf_5e81ec2984
            value_173 = value_173._value if not value_173._state else value_173.get()
            value_174 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_173, "UNION_KEYS", True)
            local_t2p_l465_674f3ec0aa_174 = value_174
            value_176 = local_t2p_l465_674f3ec0aa_174
            value_177 = "find"
            value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_177,))
            value_179 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_176, value_178, True)
            local_t2p_l466_b2a921a891_179 = value_179
            value_181 = local_t2p_l465_674f3ec0aa_174
            value_182 = local_t2p_l466_b2a921a891_179
            value_183 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_181, value_182, True)
            local_t2p_l467_77efe3b9a4_183 = value_183
            value_185 = local_t2p_l467_77efe3b9a4_183
            value_186 = local_t2p_l465_674f3ec0aa_174
            value_187 = local_t2p_l466_b2a921a891_179
            value_188 = local_t2p_l461_2459c399db_157
            value_189 = _Cell(value_188)
            def value_190(capture0):
                def invoke(argument1, argument2, argument3, argument4):
                    return fn____npm_cache_packages_e149b34141797f1bdf_291a5f7d03(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                def clone():
                    value_191 = capture0._value if not capture0._state else capture0.get()
                    value_192 = _Cell(value_191)
                    return value_190(value_192)
                return _Function(fn____npm_cache_packages_e149b34141797f1bdf_291a5f7d03, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_291a5f7d03), (state, capture0,))
            value_193 = value_190(value_189)
            value_194 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(k) => Array.isArray(union[k])", False, True, value_193, True)
            value_195 = _Cell(value_194)
            value_196 = _Vector([value_195], 1)
            local_t2p_l468_2160f67ed6_196 = _Cell(value_196)
            value_198 = local_t2p_l468_2160f67ed6_196
            value_199 = value_198
            value_200 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_185, value_186, value_187, value_199, True)
            value_201 = value_200
            value_202 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_172, value_201, True)
            value_203 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
            local_t2p_l469_aa49a37ac2_203 = value_203
            value_205 = local_t2p_l469_aa49a37ac2_203
            value_206 = "keys"
            value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_206,))
            value_208 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_205, value_207, True)
            local_t2p_l470_0dc2b312c2_208 = value_208
            value_210 = local_t2p_l469_aa49a37ac2_203
            value_211 = local_t2p_l470_0dc2b312c2_208
            value_212 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_210, value_211, True)
            local_t2p_l471_c83676c4ec_212 = value_212
            value_214 = local_t2p_l471_c83676c4ec_212
            value_215 = local_t2p_l469_aa49a37ac2_203
            value_216 = local_t2p_l470_0dc2b312c2_208
            value_217 = local_t2p_l461_2459c399db_157
            value_218 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_217, True)
            value_219 = _Cell(value_218)
            value_220 = _Vector([value_219], 1)
            local_t2p_l472_0e053d156a_220 = _Cell(value_220)
            value_222 = local_t2p_l472_0e053d156a_220
            value_223 = value_222
            value_224 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_214, value_215, value_216, value_223, True)
            value_225 = value_224
            value_226 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_225, "length", True)
            value_227 = 1.0
            value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_227,))
            value_229 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_226, value_228, True)
            value_230 = not (value_229)
            value_231 = value_230
            value_232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_231,))
            value_233 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_232, True)
            if value_233:
                value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                raise _Return(value_234)
            else:
                pass
            value_235 = local_t2p_l463_04970c883d_161
            value_236 = local_t2p_l442_981916214f_5
            value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_236, True)
            local_t2p_l473_c953517ffb_237 = value_237
            value_239 = local_t2p_l473_c953517ffb_237
            value_240 = "filter"
            value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_240,))
            value_242 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_239, value_241, True)
            local_t2p_l474_1c07885d0b_242 = value_242
            value_244 = local_t2p_l473_c953517ffb_237
            value_245 = local_t2p_l474_1c07885d0b_242
            value_246 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_244, value_245, True)
            local_t2p_l475_7e914a0058_246 = value_246
            value_248 = local_t2p_l475_7e914a0058_246
            value_249 = local_t2p_l473_c953517ffb_237
            value_250 = local_t2p_l474_1c07885d0b_242
            value_251 = local_t2p_l461_2459c399db_157
            value_252 = _Cell(value_251)
            def value_253(capture0):
                def invoke(argument1, argument2, argument3, argument4):
                    return unit_316a08267009.fn____npm_cache_packages_e149b34141797f1bdf_67909b23bb(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                def clone():
                    value_254 = capture0._value if not capture0._state else capture0.get()
                    value_255 = _Cell(value_254)
                    return value_253(value_255)
                return _Function(unit_316a08267009.fn____npm_cache_packages_e149b34141797f1bdf_67909b23bb, invoke, clone, state._function_code(unit_316a08267009.fn____npm_cache_packages_e149b34141797f1bdf_67909b23bb), (state, capture0,))
            value_256 = value_253(value_252)
            value_257 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(m) => m !== union", False, True, value_256, True)
            value_258 = _Cell(value_257)
            value_259 = _Vector([value_258], 1)
            local_t2p_l476_ffeb3cef7b_259 = _Cell(value_259)
            value_261 = local_t2p_l476_ffeb3cef7b_259
            value_262 = value_261
            value_263 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_248, value_249, value_250, value_262, True)
            value_264 = value_263
            value_265 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_235, value_264, True)
            value_266 = local_t2p_l464_06b95a23fa_163
            value_267 = local_t2p_l461_2459c399db_157
            value_268 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_267, True)
            value_269 = local_t2p_l462_8dbc4a143e_159
            value_270 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_269, True)
            value_271 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_268, value_270, True)
            local_t2p_l477_c38470c0d3_271 = value_271
            value_273 = local_t2p_l477_c38470c0d3_271
            value_274 = "map"
            value_275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_274,))
            value_276 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_273, value_275, True)
            local_t2p_l478_ae37251f97_276 = value_276
            value_278 = local_t2p_l477_c38470c0d3_271
            value_279 = local_t2p_l478_ae37251f97_276
            value_280 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_278, value_279, True)
            local_t2p_l479_05409d6a8c_280 = value_280
            value_282 = local_t2p_l479_05409d6a8c_280
            value_283 = local_t2p_l477_c38470c0d3_271
            value_284 = local_t2p_l478_ae37251f97_276
            value_285 = local_t2p_l463_04970c883d_161
            value_286 = _Cell(value_285)
            def value_287(capture0):
                def invoke(argument1, argument2, argument3, argument4):
                    return unit_316a08267009.fn____npm_cache_packages_e149b34141797f1bdf_ed25a5cb6b(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                def clone():
                    value_288 = capture0._value if not capture0._state else capture0.get()
                    value_289 = _Cell(value_288)
                    return value_287(value_289)
                return _Function(unit_316a08267009.fn____npm_cache_packages_e149b34141797f1bdf_ed25a5cb6b, invoke, clone, state._function_code(unit_316a08267009.fn____npm_cache_packages_e149b34141797f1bdf_ed25a5cb6b), (state, capture0,))
            value_290 = value_287(value_286)
            value_291 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(branch) => foldObjects([...rest, branch])", False, True, value_290, True)
            value_292 = _Cell(value_291)
            value_293 = _Vector([value_292], 1)
            local_t2p_l480_3616a0eccc_293 = _Cell(value_293)
            value_295 = local_t2p_l480_3616a0eccc_293
            value_296 = value_295
            value_297 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_282, value_283, value_284, value_296, True)
            value_298 = value_297
            value_299 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_266, value_298, True)
            value_300 = local_t2p_l464_06b95a23fa_163
            value_301 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_300, True)
            local_t2p_l481_b96326ab50_301 = value_301
            value_303 = local_t2p_l481_b96326ab50_301
            value_304 = "some"
            value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_304,))
            value_306 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_303, value_305, True)
            local_t2p_l482_951451dd01_306 = value_306
            value_308 = local_t2p_l481_b96326ab50_301
            value_309 = local_t2p_l482_951451dd01_306
            value_310 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_308, value_309, True)
            local_t2p_l483_22f2ebc3d5_310 = value_310
            value_312 = local_t2p_l483_22f2ebc3d5_310
            value_313 = local_t2p_l481_b96326ab50_301
            value_314 = local_t2p_l482_951451dd01_306
            def value_315():
                def invoke(argument0, argument1, argument2, argument3):
                    return fn____npm_cache_packages_e149b34141797f1bdf_02eda9aad9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_315()
                return _Function(fn____npm_cache_packages_e149b34141797f1bdf_02eda9aad9, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_02eda9aad9), (state, ))
            value_316 = value_315()
            value_317 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(b) => !b", False, True, value_316, True)
            value_318 = _Cell(value_317)
            value_319 = _Vector([value_318], 1)
            local_t2p_l484_6f79ce13b2_319 = _Cell(value_319)
            value_321 = local_t2p_l484_6f79ce13b2_319
            value_322 = value_321
            value_323 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_312, value_313, value_314, value_322, True)
            value_324 = value_323
            value_325 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_324, True)
            if value_325:
                value_326 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                raise _Return(value_326)
            else:
                pass
            def value_327():
                nonlocal local_t2p_l441_8510a59661_3
                value_328 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                local_t2p_l485_5c45851d91_328 = value_328
                value_330 = local_t2p_l485_5c45851d91_328
                value_331 = local_t2p_l462_8dbc4a143e_159
                value_332 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_331, True)
                value_333 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_332, True)
                value_334 = local_t2p_l464_06b95a23fa_163
                value_335 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_334, True)
                value_336 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_330, value_333, value_335, True)
                value_337 = local_t2p_l485_5c45851d91_328
                value_338 = value_337
                return value_338
            value_339 = value_327()
            local_t2p_l486_cac44bebe9_339 = value_339
            value_341 = local_t2p_l444_0c7325cf67_9
            value_342 = local_t2p_l486_cac44bebe9_339
            value_343 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_341, value_342, True)
            value_344 = local_t2p_l486_cac44bebe9_339
            value_345 = value_344
            value_346 = value_345
        value_347 = local_t2p_l444_0c7325cf67_9
        value_348 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_347, True)
        value_349 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_348, True)
        value_350 = not (value_349)
        value_351 = value_350
        value_352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_351,))
        value_353 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_352, True)
        if value_353:
            value_354 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            raise _Return(value_354)
        else:
            pass
        value_355 = local_t2p_l441_8510a59661_3
        value_356 = "allOf"
        value_357 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_356,))
        value_358 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_355, value_357, True, True)
        value_359 = value_358
        value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_359,))
        def value_361():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_361()
            return _Function(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b, invoke, clone, state._function_code(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b), (state, ))
        value_362 = value_361()
        value_363 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:99", "assignProps", 1.0, "function assignProps(target, ...sources) {\n    for (const source of sources) {\n        for (const key of Reflect.ownKeys(source)) {\n            if (Object.prototype.propertyIsEnumerable.call(source, key)) {\n                assignProp(target, key, source[key]);\n            }\n        }\n    }\n    return target;\n}", True, True, value_362, True)
        value_364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_365 = local_t2p_l441_8510a59661_3
        value_366 = _Cell(value_365)
        value_367 = local_t2p_l444_0c7325cf67_9
        value_368 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_367, True)
        value_369 = _Cell(value_368)
        value_370 = _Vector([value_366, value_369], 2)
        local_t2p_l487_b0a398fc1c_370 = _Cell(value_370)
        value_372 = local_t2p_l487_b0a398fc1c_370
        value_373 = value_372
        value_374 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_363, value_364, value_373, "assignProps", True, True)
        value_375 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_375)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b701f33b57 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b701f33b57(state, local_t2p_l840_306f836722_0, local_t2p_l841_64d3f155f0_1, local_t2p_l842_6642327029_2, local_t2p_l843_fa5e63dcb0_3, local_t2p_l844_629c53ca5e_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b701f33b57"
    if not _by_value:
        local_t2p_l840_306f836722_0 = local_t2p_l840_306f836722_0._value if not local_t2p_l840_306f836722_0._state else local_t2p_l840_306f836722_0.get()
        local_t2p_l841_64d3f155f0_1 = local_t2p_l841_64d3f155f0_1._value if not local_t2p_l841_64d3f155f0_1._state else local_t2p_l841_64d3f155f0_1.get()
        local_t2p_l842_6642327029_2 = local_t2p_l842_6642327029_2._value if not local_t2p_l842_6642327029_2._state else local_t2p_l842_6642327029_2.get()
        local_t2p_l844_629c53ca5e_4 = local_t2p_l844_629c53ca5e_4._value if not local_t2p_l844_629c53ca5e_4._state else local_t2p_l844_629c53ca5e_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b701f33b57, unit_51fda80c043a, unit_8c3c7782337c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b701f33b57:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_4 as unit_8c3c7782337c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b701f33b57 = True
    try:
        value_6 = local_t2p_l840_306f836722_0
        value_7 = local_t2p_l844_629c53ca5e_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l841_64d3f155f0_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l842_6642327029_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l844_629c53ca5e_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_8c3c7782337c.fn____npm_cache_packages_e149b34141797f1bdf_a8dc44878b(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4e19576038 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4e19576038(state, local_t2p_l871_93477ab4a2_0, local_t2p_l872_b37558516d_1, local_t2p_l873_0f0d041dcc_2, local_t2p_l874_6b05b47c9c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4e19576038"
    if not _by_value:
        local_t2p_l871_93477ab4a2_0 = local_t2p_l871_93477ab4a2_0._value if not local_t2p_l871_93477ab4a2_0._state else local_t2p_l871_93477ab4a2_0.get()
        local_t2p_l872_b37558516d_1 = local_t2p_l872_b37558516d_1._value if not local_t2p_l872_b37558516d_1._state else local_t2p_l872_b37558516d_1.get()
        local_t2p_l874_6b05b47c9c_3 = local_t2p_l874_6b05b47c9c_3._value if not local_t2p_l874_6b05b47c9c_3._state else local_t2p_l874_6b05b47c9c_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4e19576038, unit_42743286b416, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4e19576038:
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_d as unit_42743286b416
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4e19576038 = True
    try:
        value_5 = local_t2p_l872_b37558516d_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l874_6b05b47c9c_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l871_93477ab4a2_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l874_6b05b47c9c_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_42743286b416.fn____npm_cache_packages_e149b34141797f1bdf_38028331e4(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4f70919dc8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4f70919dc8(state, local_t2p_l915_8f4ac80bf9_0, local_t2p_l916_39a91f0ae6_1, local_t2p_l917_2f1829726b_2, local_t2p_l918_0317907e44_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4f70919dc8"
    if not _by_value:
        local_t2p_l918_0317907e44_3 = local_t2p_l918_0317907e44_3._value if not local_t2p_l918_0317907e44_3._state else local_t2p_l918_0317907e44_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f70919dc8, unit_1cd8e40752bf, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_af36d2e1ca4c, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f70919dc8:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_9 as unit_af36d2e1ca4c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f70919dc8 = True
    try:
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_5e81ec2984
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_5, "UNION_KEYS", True)
        local_t2p_l919_656cf0cafa_6 = value_6
        value_8 = local_t2p_l919_656cf0cafa_6
        value_9 = "some"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l920_69fd72e8f7_11 = value_11
        value_13 = local_t2p_l919_656cf0cafa_6
        value_14 = local_t2p_l920_69fd72e8f7_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l921_7b8cf40a5a_15 = value_15
        value_17 = local_t2p_l921_7b8cf40a5a_15
        value_18 = local_t2p_l919_656cf0cafa_6
        value_19 = local_t2p_l920_69fd72e8f7_11
        value_20 = local_t2p_l918_0317907e44_3
        value_21 = _Cell(value_20)
        def value_22(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_af36d2e1ca4c.fn____npm_cache_packages_e149b34141797f1bdf_c25e049cb3(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                value_25 = _Cell(value_24)
                return value_22(value_25)
            return _Function(unit_af36d2e1ca4c.fn____npm_cache_packages_e149b34141797f1bdf_c25e049cb3, invoke, clone, state._function_code(unit_af36d2e1ca4c.fn____npm_cache_packages_e149b34141797f1bdf_c25e049cb3), (state, capture0,))
        value_26 = value_22(value_21)
        value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(k) => Array.isArray(m[k])", False, True, value_26, True)
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_28], 1)
        local_t2p_l922_ec6882db8b_29 = _Cell(value_29)
        value_31 = local_t2p_l922_ec6882db8b_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_32, True)
        value_34 = value_33
        return value_34
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_291a5f7d03 = False
def fn____npm_cache_packages_e149b34141797f1bdf_291a5f7d03(state, local_t2p_l936_06c9f58fca_0, local_t2p_l937_05a72c8605_1, local_t2p_l938_4acf75f896_2, local_t2p_l939_cbe7f05893_3, local_t2p_l940_d44095e315_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_291a5f7d03"
    if not _by_value:
        local_t2p_l936_06c9f58fca_0 = local_t2p_l936_06c9f58fca_0._value if not local_t2p_l936_06c9f58fca_0._state else local_t2p_l936_06c9f58fca_0.get()
        local_t2p_l937_05a72c8605_1 = local_t2p_l937_05a72c8605_1._value if not local_t2p_l937_05a72c8605_1._state else local_t2p_l937_05a72c8605_1.get()
        local_t2p_l938_4acf75f896_2 = local_t2p_l938_4acf75f896_2._value if not local_t2p_l938_4acf75f896_2._state else local_t2p_l938_4acf75f896_2.get()
        local_t2p_l940_d44095e315_4 = local_t2p_l940_d44095e315_4._value if not local_t2p_l940_d44095e315_4._state else local_t2p_l940_d44095e315_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_291a5f7d03, unit_51fda80c043a, unit_d9bfb981a530
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_291a5f7d03:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_f as unit_d9bfb981a530
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_291a5f7d03 = True
    try:
        value_6 = local_t2p_l936_06c9f58fca_0
        value_7 = local_t2p_l940_d44095e315_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l937_05a72c8605_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l938_4acf75f896_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l940_d44095e315_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_77e84b3490(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_02eda9aad9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_02eda9aad9(state, local_t2p_l967_d5ebaad8cd_0, local_t2p_l968_65a52202e9_1, local_t2p_l969_1e297a988f_2, local_t2p_l970_28eefd140d_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_02eda9aad9"
    if not _by_value:
        local_t2p_l967_d5ebaad8cd_0 = local_t2p_l967_d5ebaad8cd_0._value if not local_t2p_l967_d5ebaad8cd_0._state else local_t2p_l967_d5ebaad8cd_0.get()
        local_t2p_l968_65a52202e9_1 = local_t2p_l968_65a52202e9_1._value if not local_t2p_l968_65a52202e9_1._state else local_t2p_l968_65a52202e9_1.get()
        local_t2p_l970_28eefd140d_3 = local_t2p_l970_28eefd140d_3._value if not local_t2p_l970_28eefd140d_3._state else local_t2p_l970_28eefd140d_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_02eda9aad9, unit_51fda80c043a, unit_d9bcd139abe3
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_02eda9aad9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_c as unit_d9bcd139abe3
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_02eda9aad9 = True
    try:
        value_5 = local_t2p_l970_28eefd140d_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l967_d5ebaad8cd_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l968_65a52202e9_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l970_28eefd140d_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_d9bcd139abe3.fn____npm_cache_packages_e149b34141797f1bdf_f048376cd8(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_18076d31ac = False
def fn____npm_cache_packages_e149b34141797f1bdf_18076d31ac(state, local_t2p_l1149_9821e3a5c3_0, local_t2p_l1150_5c304d2740_1, local_t2p_l1151_df4acaaa09_2, local_t2p_l1152_98e9b8f484_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_18076d31ac"
    if not _by_value:
        local_t2p_l1149_9821e3a5c3_0 = local_t2p_l1149_9821e3a5c3_0._value if not local_t2p_l1149_9821e3a5c3_0._state else local_t2p_l1149_9821e3a5c3_0.get()
        local_t2p_l1150_5c304d2740_1 = local_t2p_l1150_5c304d2740_1._value if not local_t2p_l1150_5c304d2740_1._state else local_t2p_l1150_5c304d2740_1.get()
        local_t2p_l1152_98e9b8f484_3 = local_t2p_l1152_98e9b8f484_3._value if not local_t2p_l1152_98e9b8f484_3._state else local_t2p_l1152_98e9b8f484_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_18076d31ac, unit_51fda80c043a, unit_d33207cfb7ea
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_18076d31ac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_b as unit_d33207cfb7ea
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_18076d31ac = True
    try:
        value_5 = local_t2p_l1152_98e9b8f484_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1149_9821e3a5c3_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1150_5c304d2740_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1152_98e9b8f484_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1152_98e9b8f484_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1152_98e9b8f484_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_d33207cfb7ea.fn____npm_cache_packages_e149b34141797f1bdf_864b58facf(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_79d6a80cca = False
def fn____npm_cache_packages_e149b34141797f1bdf_79d6a80cca(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_79d6a80cca"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_79d6a80cca, unit_42743286b416, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_79d6a80cca:
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_d as unit_42743286b416
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_79d6a80cca = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_42743286b416.fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_42743286b416.fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980, invoke, clone, state._function_code(unit_42743286b416.fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:771", "initializeContext", 1.0, "function initializeContext(params) {\n    // Normalize target: convert old non-hyphenated versions to hyphenated versions\n    let target = params?.target ?? \"draft-2020-12\";\n    if (target === \"draft-4\")\n        target = \"draft-04\";\n    if (target === \"draft-7\")\n        target = \"draft-07\";\n    return {\n        processors: params.processors ?? {},\n        metadataRegistry: params?.metadata ?? globalRegistry,\n        target,\n        unrepresentable: params?.unrepresentable ?? \"throw\",\n        override: params?.override ?? (() => { }),\n        io: params?.io ?? \"output\",\n        counter: 0,\n        seen: new Map(),\n        sharedDefsExtractedFor: undefined,\n        sharedEmitDoneFor: undefined,\n        cycles: params?.cycles ?? \"ref\",\n        reused: params?.reused ?? \"inline\",\n        intersections: [],\n        deferred: [],\n        external: params?.external ?? undefined,\n    };\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b7b53914f2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b7b53914f2(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b7b53914f2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7b53914f2, unit_1cd8e40752bf, unit_46b05f7d8c25, unit_5f1acd6a945c, unit_b4498f1e517c, unit_d9bfb981a530, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7b53914f2:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_e as unit_46b05f7d8c25
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_7 as unit_b4498f1e517c
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_f as unit_d9bfb981a530
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7b53914f2 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_9724fd2f41(state)
            def clone():
                return value_2()
            return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_9724fd2f41, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_9724fd2f41), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_ba627f5ef8(state)
            def clone():
                return value_4()
            return _Function(unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_ba627f5ef8, invoke, clone, state._function_code(unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_ba627f5ef8), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return unit_46b05f7d8c25.fn____npm_cache_packages_e149b34141797f1bdf_6f65aafc3c(state)
            def clone():
                return value_8()
            return _Function(unit_46b05f7d8c25.fn____npm_cache_packages_e149b34141797f1bdf_6f65aafc3c, invoke, clone, state._function_code(unit_46b05f7d8c25.fn____npm_cache_packages_e149b34141797f1bdf_6f65aafc3c), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_46700a2266(state)
            def clone():
                return value_10()
            return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_46700a2266, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_46700a2266), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_42638101ce = False
def fn____npm_cache_packages_e149b34141797f1bdf_42638101ce(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_42638101ce"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_42638101ce, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_42638101ce:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_42638101ce = True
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
