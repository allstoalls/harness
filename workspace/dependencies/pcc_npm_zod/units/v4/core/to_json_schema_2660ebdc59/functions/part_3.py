# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_d330493284 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d330493284(state, local_t2p_l488_78b76163f2_0, local_t2p_l489_42336b02b8_1, local_t2p_l490_58e23165ad_2, local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d330493284"
    if not _by_value:
        local_t2p_l491_126243e8fb_3 = local_t2p_l491_126243e8fb_3._value if not local_t2p_l491_126243e8fb_3._state else local_t2p_l491_126243e8fb_3.get()
        local_t2p_l492_e3178678e3_4 = local_t2p_l492_e3178678e3_4._value if not local_t2p_l492_e3178678e3_4._state else local_t2p_l492_e3178678e3_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d330493284, unit_1cd8e40752bf, unit_232313f05355, unit_27fa1200fdb8, unit_32323df03657, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_af36d2e1ca4c, unit_c5fed1039dd5, unit_d33207cfb7ea, unit_d79bc5f7d0bd, unit_d9bfb981a530, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d330493284:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_8 as unit_32323df03657
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_9 as unit_af36d2e1ca4c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_b as unit_d33207cfb7ea
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_f as unit_d9bfb981a530
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d330493284 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "root", False, True)
        local_t2p_l493_fa8f39ed4f_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "flattenRef", False, True)
        local_t2p_l494_ab787e6efb_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
        local_t2p_l495_67f356c5ec_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "rootMetaId", False, True)
        local_t2p_l496_5b2a6fdfe1_12 = value_12
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "defs", False, True)
        local_t2p_l497_ae6655a79d_14 = value_14
        value_16 = local_t2p_l493_fa8f39ed4f_6
        value_17 = local_t2p_l491_126243e8fb_3
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "seen", True)
        local_t2p_l498_469f77a78e_18 = value_18
        value_20 = local_t2p_l498_469f77a78e_18
        value_21 = "get"
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
        value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_20, value_22, True)
        local_t2p_l499_e1383f4d52_23 = value_23
        value_25 = local_t2p_l498_469f77a78e_18
        value_26 = local_t2p_l499_e1383f4d52_23
        value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_25, value_26, True)
        local_t2p_l500_93817ce5d7_27 = value_27
        value_29 = local_t2p_l500_93817ce5d7_27
        value_30 = local_t2p_l498_469f77a78e_18
        value_31 = local_t2p_l499_e1383f4d52_23
        value_32 = local_t2p_l492_e3178678e3_4
        value_33 = _Cell(value_32)
        value_34 = _Vector([value_33], 1)
        local_t2p_l501_1fb8749e80_34 = _Cell(value_34)
        value_36 = local_t2p_l501_1fb8749e80_34
        value_37 = value_36
        value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_29, value_30, value_31, value_37, True)
        value_39 = value_38
        value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_39, True)
        value_41 = local_t2p_l493_fa8f39ed4f_6
        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41, True)
        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_42, True)
        value_44 = not (value_43)
        value_45 = value_44
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_46, True)
        if value_47:
            value_48 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_49 = "Unprocessed schema. This is a bug in Zod."
            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
            value_51 = _Cell(value_50)
            value_52 = _Vector([value_51], 1)
            local_t2p_l502_99e128b1e4_52 = _Cell(value_52)
            value_54 = local_t2p_l502_99e128b1e4_52
            value_55 = value_54
            value_56 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_48, value_55, True)
            raise _Thrown("_exception_e18b50ad06c684", value_56, True)
        else:
            pass
        value_57 = local_t2p_l494_ab787e6efb_8
        value_58 = local_t2p_l491_126243e8fb_3
        value_59 = _Cell(value_58)
        value_60 = local_t2p_l494_ab787e6efb_8
        value_61 = _Cell(value_60)
        def value_62(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_af36d2e1ca4c.fn____npm_cache_packages_e149b34141797f1bdf_fe50b77c82(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_63 = capture0._value if not capture0._state else capture0.get()
                value_64 = _storage._copy_e18b50ad06c684(value_63, True)
                value_65 = _Cell(value_64)
                value_66 = capture1._value if not capture1._state else capture1.get()
                value_67 = _Cell(value_66)
                return value_62(value_65, value_67)
            return _Function(unit_af36d2e1ca4c.fn____npm_cache_packages_e149b34141797f1bdf_fe50b77c82, invoke, clone, state._function_code(unit_af36d2e1ca4c.fn____npm_cache_packages_e149b34141797f1bdf_fe50b77c82), (state, capture0, capture1,))
        value_68 = value_62(value_59, value_61)
        value_69 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "flattenRef", 1.0, "(zodSchema) => {\n        const seen = ctx.seen.get(zodSchema);\n        // already processed\n        if (seen.ref === null)\n            return;\n        const schema = seen.def ?? seen.schema;\n        const _cached = { ...schema };\n        const ref = seen.ref;\n        seen.ref = null; // prevent infinite recursion\n        if (ref) {\n            flattenRef(ref);\n            const refSeen = ctx.seen.get(ref);\n            const refSchema = refSeen.schema;\n            // merge referenced schema into current\n            if (refSchema.$ref && (ctx.target === \"draft-07\" || ctx.target === \"draft-04\" || ctx.target === \"openapi-3.0\")) {\n                // older drafts can't combine $ref with other properties\n                schema.allOf = schema.allOf ?? [];\n                schema.allOf.push(refSchema);\n            }\n            else {\n                assignProps(schema, refSchema);\n            }\n            // restore child's own properties (child wins)\n            assignProps(schema, _cached);\n            const isParentRef = zodSchema._zod.parent === ref;\n            // For parent chain, child is a refinement - remove parent-only properties\n            if (isParentRef) {\n                for (const key in schema) {\n                    if (key === \"$ref\" || key === \"allOf\")\n                        continue;\n                    if (!(key in _cached)) {\n                        delete schema[key];\n                    }\n                }\n            }\n            // When ref was extracted to $defs, remove properties that match the definition\n            if (refSchema.$ref && refSeen.def) {\n                for (const key in schema) {\n                    if (key === \"$ref\" || key === \"allOf\")\n                        continue;\n                    if (key in refSeen.def && JSON.stringify(schema[key]) === JSON.stringify(refSeen.def[key])) {\n                        delete schema[key];\n                    }\n                }\n            }\n        }\n        // If parent was extracted (has $ref), propagate $ref to this schema. This handles cases like: readonly().meta({id}).describe() where processor sets ref to innerType but parent should be referenced\n        const parent = zodSchema._zod.parent;\n        if (parent && parent !== ref) {\n            // Ensure parent is processed first so its def has inherited properties\n            flattenRef(parent);\n            const parentSeen = ctx.seen.get(parent);\n            if (parentSeen?.schema.$ref) {\n                schema.$ref = parentSeen.schema.$ref;\n                // De-duplicate with parent's definition\n                if (parentSeen.def) {\n                    for (const key in schema) {\n                        if (key === \"$ref\" || key === \"allOf\")\n                            continue;\n                        if (key in parentSeen.def && JSON.stringify(schema[key]) === JSON.stringify(parentSeen.def[key])) {\n                            delete schema[key];\n                        }\n                    }\n                }\n            }\n        }\n        // execute overrides\n        ctx.override({\n            zodSchema: zodSchema,\n            jsonSchema: schema,\n            path: seen.path ?? [],\n        });\n    }", False, True, value_68, True)
        value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_57, value_69, True)
        value_71 = local_t2p_l491_126243e8fb_3
        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_71, "external", True)
        value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_72, True)
        value_74 = not (value_73)
        value_75 = value_74
        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_75,))
        local_t2p_l503_ed16e6bea3_76 = value_76
        value_78 = local_t2p_l503_ed16e6bea3_76
        value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_78, True)
        if value_79:
            value_81 = local_t2p_l503_ed16e6bea3_76
            value_80 = value_81
        else:
            value_82 = local_t2p_l491_126243e8fb_3
            value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_82, "sharedEmitDoneFor", True)
            value_84 = local_t2p_l491_126243e8fb_3
            value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_84, "external", True)
            value_86 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_83, value_85, True)
            value_87 = not (value_86)
            value_88 = value_87
            value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_88,))
            value_80 = value_89
        value_90 = value_80
        value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_90, True)
        if value_91:
            def value_92():
                nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4
                value_93 = _Vector([], 0)
                local_t2p_l504_6040cb87d3_93 = _Cell(value_93)
                value_95 = local_t2p_l504_6040cb87d3_93
                value_96 = local_t2p_l491_126243e8fb_3
                value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_96, "seen", True)
                local_t2p_l505_c54c4e8bce_97 = value_97
                value_99 = local_t2p_l505_c54c4e8bce_97
                value_100 = "entries"
                value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
                value_102 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_99, value_101, True)
                local_t2p_l506_edb8dfdf9f_102 = value_102
                value_104 = local_t2p_l505_c54c4e8bce_97
                value_105 = local_t2p_l506_edb8dfdf9f_102
                value_106 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_104, value_105, True)
                local_t2p_l507_974132fc1e_106 = value_106
                value_108 = local_t2p_l507_974132fc1e_106
                value_109 = local_t2p_l505_c54c4e8bce_97
                value_110 = local_t2p_l506_edb8dfdf9f_102
                value_111 = _Vector([], 0)
                local_t2p_l508_c00033ee7a_111 = _Cell(value_111)
                value_113 = local_t2p_l508_c00033ee7a_111
                value_114 = value_113
                value_115 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_108, value_109, value_110, value_114, True)
                value_116 = value_115
                value_117 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_95, value_116, True)
                value_118 = local_t2p_l504_6040cb87d3_93
                value_119 = value_118
                return value_119
            value_120 = value_92()
            value_121 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_120, True)
            local_t2p_l509_30ff9f5cf5_121 = value_121
            value_123 = local_t2p_l509_30ff9f5cf5_121
            value_124 = "reverse"
            value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
            value_126 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_123, value_125, True)
            local_t2p_l510_f728cb540b_126 = value_126
            value_128 = local_t2p_l509_30ff9f5cf5_121
            value_129 = local_t2p_l510_f728cb540b_126
            value_130 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_128, value_129, True)
            local_t2p_l511_fda375da5f_130 = value_130
            value_132 = local_t2p_l511_fda375da5f_130
            value_133 = local_t2p_l509_30ff9f5cf5_121
            value_134 = local_t2p_l510_f728cb540b_126
            value_135 = _Vector([], 0)
            local_t2p_l512_06d1e42187_135 = _Cell(value_135)
            value_137 = local_t2p_l512_06d1e42187_135
            value_138 = value_137
            value_139 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_132, value_133, value_134, value_138, True)
            value_140 = value_139
            value_141 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_140, True)
            local_t2p_l513_e75f8ec5d5_141 = value_141
            value_143 = local_t2p_l513_e75f8ec5d5_141
            value_144 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_143, 0.0, True)
            local_t2p_l514_a1b60fd3d9_144 = value_144
            value_146 = None
            try:
                try:
                    def value_148():
                        nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l514_a1b60fd3d9_144
                        while True:
                            value_149 = local_t2p_l514_a1b60fd3d9_144
                            value_150 = value_149 >= 0.0
                            value_151 = value_150
                            if not value_151:
                                break
                            try:
                                value_152 = local_t2p_l513_e75f8ec5d5_141
                                value_153 = local_t2p_l514_a1b60fd3d9_144
                                value_154 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_152, value_153, True)
                                local_t2p_l515_5a7553e71f_154 = value_154
                                value_156 = local_t2p_l494_ab787e6efb_8
                                value_157 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_156, True)
                                value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_159 = local_t2p_l515_5a7553e71f_154
                                value_160 = 0.0
                                value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_160,))
                                value_162 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_159, value_161, True)
                                value_163 = _Cell(value_162)
                                value_164 = _Vector([value_163], 1)
                                local_t2p_l516_ae30b01bc5_164 = _Cell(value_164)
                                value_166 = local_t2p_l516_ae30b01bc5_164
                                value_167 = value_166
                                value_168 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_157, value_158, value_167, "flattenRef", True, True)
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_169 = local_t2p_l513_e75f8ec5d5_141
                                value_170 = local_t2p_l514_a1b60fd3d9_144
                                value_171 = value_170 + 1.0
                                value_172 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_169, value_171, True)
                                local_t2p_l514_a1b60fd3d9_144 = value_172
                            except _Continue:
                                continue
                            except _Break:
                                break
                    value_148()
                except _Thrown as value_147:
                    if value_147.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l517_0d317d136f_172 = _Cell(value_147.value)
                        value_174 = None
                        try:
                            try:
                                def value_176():
                                    nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l514_a1b60fd3d9_144
                                    value_177 = local_t2p_l513_e75f8ec5d5_141
                                    value_178 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_177, True)
                                value_176()
                            except _Thrown as value_175:
                                if value_175.type_key == "_exception_e18b50ad06c684":
                                    local_t2p_l518_0660c091ee_178 = _Cell(value_175.value)
                                else:
                                    raise
                        except BaseException as value_175:
                            value_174 = value_175
                        if not isinstance(value_174, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_174):
                                    pass
                            except BaseException as value_175:
                                value_174 = value_175
                        if value_174 is not None:
                            raise value_174
                        value_180 = local_t2p_l517_0d317d136f_172._value if not local_t2p_l517_0d317d136f_172._state else local_t2p_l517_0d317d136f_172.get()
                        raise _Thrown("_exception_e18b50ad06c684", value_180, True)
                    else:
                        raise
            except BaseException as value_147:
                value_146 = value_147
            if not isinstance(value_146, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_146):
                        def value_181():
                            nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l514_a1b60fd3d9_144
                            value_182 = local_t2p_l513_e75f8ec5d5_141
                            value_183 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_182, True)
                        value_181()
                except BaseException as value_147:
                    value_146 = value_147
            if value_146 is not None:
                raise value_146
            value_184 = local_t2p_l491_126243e8fb_3
            value_185 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_184, "target", True)
            value_186 = "openapi-3.0"
            value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_186,))
            value_188 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_185, value_187, True)
            value_189 = not (value_188)
            value_190 = value_189
            value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_190,))
            value_192 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_191, True)
            if value_192:
                def value_193():
                    nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4
                    value_194 = local_t2p_l491_126243e8fb_3
                    value_195 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_194, "seen", True)
                    local_t2p_l519_8cffd8b1b1_195 = value_195
                    value_197 = local_t2p_l519_8cffd8b1b1_195
                    value_198 = "entries"
                    value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_198,))
                    value_200 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_197, value_199, True)
                    local_t2p_l520_24a0ed1c81_200 = value_200
                    value_202 = local_t2p_l519_8cffd8b1b1_195
                    value_203 = local_t2p_l520_24a0ed1c81_200
                    value_204 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_202, value_203, True)
                    local_t2p_l521_fb7dbd9e24_204 = value_204
                    value_206 = local_t2p_l521_fb7dbd9e24_204
                    value_207 = local_t2p_l519_8cffd8b1b1_195
                    value_208 = local_t2p_l520_24a0ed1c81_200
                    value_209 = _Vector([], 0)
                    local_t2p_l522_60f1e343f3_209 = _Cell(value_209)
                    value_211 = local_t2p_l522_60f1e343f3_209
                    value_212 = value_211
                    value_213 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_206, value_207, value_208, value_212, True)
                    value_214 = value_213
                    return value_214
                value_215 = value_193()
                value_216 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_215, True)
                local_t2p_l523_dc52ff6926_216 = value_216
                value_218 = local_t2p_l523_dc52ff6926_216
                value_219 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_218, 0.0, True)
                local_t2p_l524_fe15ee999e_219 = value_219
                value_221 = None
                try:
                    try:
                        def value_223():
                            nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l524_fe15ee999e_219
                            while True:
                                value_224 = local_t2p_l524_fe15ee999e_219
                                value_225 = value_224 >= 0.0
                                value_226 = value_225
                                if not value_226:
                                    break
                                try:
                                    value_227 = local_t2p_l523_dc52ff6926_216
                                    value_228 = local_t2p_l524_fe15ee999e_219
                                    value_229 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_227, value_228, True)
                                    local_t2p_l525_a3d70e171d_229 = value_229
                                    def value_231():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_4ba506a880(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_231()
                                        return _Function(unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_4ba506a880, invoke, clone, state._function_code(unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_4ba506a880), (state, ))
                                    value_232 = value_231()
                                    value_233 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:11044", "compactTypeUnion", 1.0, "function compactTypeUnion(schema) {\n    const options = schema.anyOf;\n    if (!Array.isArray(options) || options.length === 0 || schema.type !== undefined)\n        return;\n    const types = [];\n    for (const option of options) {\n        if (!option || typeof option !== \"object\")\n            return;\n        // A branch that is itself a compactible union folds into this one — nested `anyOf` and a flat `type` array say the same thing. Compacting it first also makes the result independent of the order this pass walks the seen map in.\n        compactTypeUnion(option);\n        const keys = Object.keys(option);\n        if (keys.length !== 1 || keys[0] !== \"type\")\n            return;\n        const type = option.type;\n        for (const member of Array.isArray(type) ? type : [type]) {\n            if (typeof member !== \"string\")\n                return;\n            if (!types.includes(member))\n                types.push(member);\n        }\n    }\n    delete schema.anyOf;\n    // A `type` array must be non-empty and unique (metaschema); a single member is spelled as a bare string.\n    schema.type = types.length === 1 ? types[0] : types;\n}", True, True, value_232, True)
                                    value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_235 = local_t2p_l525_a3d70e171d_229
                                    value_236 = 1.0
                                    value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_236,))
                                    value_238 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_235, value_237, True)
                                    value_239 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_238, "def", True)
                                    local_t2p_l526_573d1a5220_239 = value_239
                                    value_241 = local_t2p_l526_573d1a5220_239
                                    value_242 = value_241.tag
                                    value_243 = value_242 == 0
                                    value_244 = value_243
                                    if not value_243:
                                        value_245 = local_t2p_l526_573d1a5220_239
                                        value_246 = value_245.tag
                                        value_247 = value_246 == 1
                                        value_244 = value_247
                                    if value_244:
                                        value_249 = local_t2p_l525_a3d70e171d_229
                                        value_250 = 1.0
                                        value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_250,))
                                        value_252 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_249, value_251, True)
                                        value_253 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_252, "schema", True)
                                        value_248 = value_253
                                    else:
                                        value_254 = local_t2p_l526_573d1a5220_239
                                        value_248 = value_254
                                    value_255 = value_248
                                    value_256 = _Cell(value_255)
                                    value_257 = _Vector([value_256], 1)
                                    local_t2p_l527_e0c5459c24_257 = _Cell(value_257)
                                    value_259 = local_t2p_l527_e0c5459c24_257
                                    value_260 = value_259
                                    value_261 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_233, value_234, value_260, "compactTypeUnion", True, True)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    value_262 = local_t2p_l523_dc52ff6926_216
                                    value_263 = local_t2p_l524_fe15ee999e_219
                                    value_264 = value_263 + 1.0
                                    value_265 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_262, value_264, True)
                                    local_t2p_l524_fe15ee999e_219 = value_265
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                        value_223()
                    except _Thrown as value_222:
                        if value_222.type_key == "_exception_e18b50ad06c684":
                            local_t2p_l528_c499f3437c_265 = _Cell(value_222.value)
                            value_267 = None
                            try:
                                try:
                                    def value_269():
                                        nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l524_fe15ee999e_219
                                        value_270 = local_t2p_l523_dc52ff6926_216
                                        value_271 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_270, True)
                                    value_269()
                                except _Thrown as value_268:
                                    if value_268.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l529_e1ecbfe862_271 = _Cell(value_268.value)
                                    else:
                                        raise
                            except BaseException as value_268:
                                value_267 = value_268
                            if not isinstance(value_267, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_267):
                                        pass
                                except BaseException as value_268:
                                    value_267 = value_268
                            if value_267 is not None:
                                raise value_267
                            value_273 = local_t2p_l528_c499f3437c_265._value if not local_t2p_l528_c499f3437c_265._state else local_t2p_l528_c499f3437c_265.get()
                            raise _Thrown("_exception_e18b50ad06c684", value_273, True)
                        else:
                            raise
                except BaseException as value_222:
                    value_221 = value_222
                if not isinstance(value_221, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_221):
                            def value_274():
                                nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l524_fe15ee999e_219
                                value_275 = local_t2p_l523_dc52ff6926_216
                                value_276 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_275, True)
                            value_274()
                    except BaseException as value_222:
                        value_221 = value_222
                if value_221 is not None:
                    raise value_221
            else:
                pass
            value_277 = local_t2p_l491_126243e8fb_3
            value_278 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_277, "deferred", True)
            value_279 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_278, True)
            local_t2p_l530_ba9203539e_279 = value_279
            value_281 = local_t2p_l530_ba9203539e_279
            value_282 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_281, 0.0, True)
            local_t2p_l531_fc838e851f_282 = value_282
            value_284 = None
            try:
                try:
                    def value_286():
                        nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l531_fc838e851f_282
                        while True:
                            value_287 = local_t2p_l531_fc838e851f_282
                            value_288 = value_287 >= 0.0
                            value_289 = value_288
                            if not value_289:
                                break
                            try:
                                value_290 = local_t2p_l530_ba9203539e_279
                                value_291 = local_t2p_l531_fc838e851f_282
                                value_292 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_290, value_291, True)
                                local_t2p_l532_691e756ac2_292 = value_292
                                value_294 = local_t2p_l532_691e756ac2_292
                                value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_296 = _Vector([], 0)
                                local_t2p_l533_ecda6dd5e5_296 = _Cell(value_296)
                                value_298 = local_t2p_l533_ecda6dd5e5_296
                                value_299 = value_298
                                value_300 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_294, value_295, value_299, "rewrite", True, True)
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_301 = local_t2p_l530_ba9203539e_279
                                value_302 = local_t2p_l531_fc838e851f_282
                                value_303 = value_302 + 1.0
                                value_304 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_301, value_303, True)
                                local_t2p_l531_fc838e851f_282 = value_304
                            except _Continue:
                                continue
                            except _Break:
                                break
                    value_286()
                except _Thrown as value_285:
                    if value_285.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l534_4bfc2a95c8_304 = _Cell(value_285.value)
                        value_306 = None
                        try:
                            try:
                                def value_308():
                                    nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l531_fc838e851f_282
                                    value_309 = local_t2p_l530_ba9203539e_279
                                    value_310 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_309, True)
                                value_308()
                            except _Thrown as value_307:
                                if value_307.type_key == "_exception_e18b50ad06c684":
                                    local_t2p_l535_ce7ac7303c_310 = _Cell(value_307.value)
                                else:
                                    raise
                        except BaseException as value_307:
                            value_306 = value_307
                        if not isinstance(value_306, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_306):
                                    pass
                            except BaseException as value_307:
                                value_306 = value_307
                        if value_306 is not None:
                            raise value_306
                        value_312 = local_t2p_l534_4bfc2a95c8_304._value if not local_t2p_l534_4bfc2a95c8_304._state else local_t2p_l534_4bfc2a95c8_304.get()
                        raise _Thrown("_exception_e18b50ad06c684", value_312, True)
                    else:
                        raise
            except BaseException as value_285:
                value_284 = value_285
            if not isinstance(value_284, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_284):
                        def value_313():
                            nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l531_fc838e851f_282
                            value_314 = local_t2p_l530_ba9203539e_279
                            value_315 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_314, True)
                        value_313()
                except BaseException as value_285:
                    value_284 = value_285
            if value_284 is not None:
                raise value_284
            value_316 = local_t2p_l491_126243e8fb_3
            value_317 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_316, "intersections", True)
            value_318 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_317, "length", True)
            value_319 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_318, True)
            if value_319:
                value_320 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "carriers", False, True)
                local_t2p_l536_9efe786c56_320 = value_320
                value_322 = local_t2p_l536_9efe786c56_320
                value_323 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Map", True, True)
                value_324 = _Vector([], 0)
                local_t2p_l537_b6bbef3564_324 = _Cell(value_324)
                value_326 = local_t2p_l537_b6bbef3564_324
                value_327 = value_326
                value_328 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_323, value_327, True)
                value_329 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_322, value_328, True)
                def value_330():
                    nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4
                    value_331 = local_t2p_l491_126243e8fb_3
                    value_332 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_331, "seen", True)
                    local_t2p_l538_5b7157ca52_332 = value_332
                    value_334 = local_t2p_l538_5b7157ca52_332
                    value_335 = "values"
                    value_336 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_335,))
                    value_337 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_334, value_336, True)
                    local_t2p_l539_8d81df9e6d_337 = value_337
                    value_339 = local_t2p_l538_5b7157ca52_332
                    value_340 = local_t2p_l539_8d81df9e6d_337
                    value_341 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_339, value_340, True)
                    local_t2p_l540_bee0969299_341 = value_341
                    value_343 = local_t2p_l540_bee0969299_341
                    value_344 = local_t2p_l538_5b7157ca52_332
                    value_345 = local_t2p_l539_8d81df9e6d_337
                    value_346 = _Vector([], 0)
                    local_t2p_l541_21c83f85b0_346 = _Cell(value_346)
                    value_348 = local_t2p_l541_21c83f85b0_346
                    value_349 = value_348
                    value_350 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_343, value_344, value_345, value_349, True)
                    value_351 = value_350
                    return value_351
                value_352 = value_330()
                value_353 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_352, True)
                local_t2p_l542_38d677de85_353 = value_353
                value_355 = local_t2p_l542_38d677de85_353
                value_356 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_355, 0.0, True)
                local_t2p_l543_2f6cc98940_356 = value_356
                value_358 = None
                try:
                    try:
                        def value_360():
                            nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l543_2f6cc98940_356
                            while True:
                                value_361 = local_t2p_l543_2f6cc98940_356
                                value_362 = value_361 >= 0.0
                                value_363 = value_362
                                if not value_363:
                                    break
                                try:
                                    value_364 = local_t2p_l542_38d677de85_353
                                    value_365 = local_t2p_l543_2f6cc98940_356
                                    value_366 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_364, value_365, True)
                                    local_t2p_l544_4bfd037262_366 = value_366
                                    value_368 = local_t2p_l544_4bfd037262_366
                                    value_369 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_368, "schema", True)
                                    value_370 = _Cell(value_369)
                                    value_371 = local_t2p_l544_4bfd037262_366
                                    value_372 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_371, "def", True)
                                    value_373 = _Cell(value_372)
                                    value_374 = _Vector([value_370, value_373], 2)
                                    local_t2p_l545_923cc8f8e1_374 = _Cell(value_374)
                                    value_376 = local_t2p_l545_923cc8f8e1_374
                                    value_377 = value_376
                                    value_378 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_377, True)
                                    value_379 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_378, True)
                                    local_t2p_l546_a6850d7b55_379 = value_379
                                    value_381 = local_t2p_l546_a6850d7b55_379
                                    value_382 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_381, 0.0, True)
                                    local_t2p_l547_9596fa1b52_382 = value_382
                                    value_384 = None
                                    try:
                                        try:
                                            while True:
                                                value_386 = local_t2p_l547_9596fa1b52_382
                                                value_387 = value_386 >= 0.0
                                                value_388 = value_387
                                                if not value_388:
                                                    break
                                                try:
                                                    def value_389():
                                                        nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l543_2f6cc98940_356, local_t2p_l547_9596fa1b52_382
                                                        value_390 = local_t2p_l546_a6850d7b55_379
                                                        value_391 = local_t2p_l547_9596fa1b52_382
                                                        value_392 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_390, value_391, True)
                                                        local_t2p_l548_ea772ff224_392 = value_392
                                                        value_394 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "allOf", False, True)
                                                        local_t2p_l549_ee579b0f4e_394 = value_394
                                                        value_396 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "existing", False, True)
                                                        local_t2p_l550_f2642d36b1_396 = value_396
                                                        value_398 = local_t2p_l549_ee579b0f4e_394
                                                        value_399 = local_t2p_l548_ea772ff224_392
                                                        local_t2p_l551_4aa9d21e64_399 = value_399
                                                        value_401 = local_t2p_l551_4aa9d21e64_399
                                                        value_402 = value_401.tag
                                                        value_403 = value_402 == 0
                                                        value_404 = value_403
                                                        if not value_403:
                                                            value_405 = local_t2p_l551_4aa9d21e64_399
                                                            value_406 = value_405.tag
                                                            value_407 = value_406 == 1
                                                            value_404 = value_407
                                                        if value_404:
                                                            value_409 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            value_408 = value_409
                                                        else:
                                                            value_410 = local_t2p_l551_4aa9d21e64_399
                                                            value_411 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_410, "allOf", True)
                                                            value_408 = value_411
                                                        value_412 = value_408
                                                        value_413 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_398, value_412, True)
                                                        value_414 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
                                                        local_t2p_l552_26016538c9_414 = value_414
                                                        value_416 = local_t2p_l552_26016538c9_414
                                                        value_417 = "isArray"
                                                        value_418 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_417,))
                                                        value_419 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_416, value_418, True)
                                                        local_t2p_l553_2a47907632_419 = value_419
                                                        value_421 = local_t2p_l552_26016538c9_414
                                                        value_422 = local_t2p_l553_2a47907632_419
                                                        value_423 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_421, value_422, True)
                                                        local_t2p_l554_0f472eb6b2_423 = value_423
                                                        value_425 = local_t2p_l554_0f472eb6b2_423
                                                        value_426 = local_t2p_l552_26016538c9_414
                                                        value_427 = local_t2p_l553_2a47907632_419
                                                        value_428 = local_t2p_l549_ee579b0f4e_394
                                                        value_429 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_428, True)
                                                        value_430 = _Cell(value_429)
                                                        value_431 = _Vector([value_430], 1)
                                                        local_t2p_l555_dfdcbc3755_431 = _Cell(value_431)
                                                        value_433 = local_t2p_l555_dfdcbc3755_431
                                                        value_434 = value_433
                                                        value_435 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_425, value_426, value_427, value_434, True)
                                                        value_436 = value_435
                                                        value_437 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_436, True)
                                                        value_438 = not (value_437)
                                                        value_439 = value_438
                                                        value_440 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_439,))
                                                        value_441 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_440, True)
                                                        if value_441:
                                                            raise _Continue()
                                                        else:
                                                            pass
                                                        value_442 = local_t2p_l550_f2642d36b1_396
                                                        value_443 = local_t2p_l536_9efe786c56_320
                                                        value_444 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_443, True)
                                                        local_t2p_l556_15b400df29_444 = value_444
                                                        value_446 = local_t2p_l556_15b400df29_444
                                                        value_447 = "get"
                                                        value_448 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_447,))
                                                        value_449 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_446, value_448, True)
                                                        local_t2p_l557_e2803761bd_449 = value_449
                                                        value_451 = local_t2p_l556_15b400df29_444
                                                        value_452 = local_t2p_l557_e2803761bd_449
                                                        value_453 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_451, value_452, True)
                                                        local_t2p_l558_a50ee4c0e6_453 = value_453
                                                        value_455 = local_t2p_l558_a50ee4c0e6_453
                                                        value_456 = local_t2p_l556_15b400df29_444
                                                        value_457 = local_t2p_l557_e2803761bd_449
                                                        value_458 = local_t2p_l549_ee579b0f4e_394
                                                        value_459 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_458, True)
                                                        value_460 = _Cell(value_459)
                                                        value_461 = _Vector([value_460], 1)
                                                        local_t2p_l559_2c535902bc_461 = _Cell(value_461)
                                                        value_463 = local_t2p_l559_2c535902bc_461
                                                        value_464 = value_463
                                                        value_465 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_455, value_456, value_457, value_464, True)
                                                        value_466 = value_465
                                                        value_467 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_442, value_466, True)
                                                        value_468 = local_t2p_l550_f2642d36b1_396
                                                        value_469 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_468, True)
                                                        value_470 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_469, True)
                                                        if value_470:
                                                            value_471 = local_t2p_l550_f2642d36b1_396
                                                            value_472 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_471, True)
                                                            local_t2p_l560_5d6fc149fa_472 = value_472
                                                            value_474 = local_t2p_l560_5d6fc149fa_472
                                                            value_475 = "push"
                                                            value_476 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_475,))
                                                            value_477 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_474, value_476, True)
                                                            local_t2p_l561_b018810c9d_477 = value_477
                                                            value_479 = local_t2p_l560_5d6fc149fa_472
                                                            value_480 = local_t2p_l561_b018810c9d_477
                                                            value_481 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_479, value_480, True)
                                                            local_t2p_l562_5ff29ab6b7_481 = value_481
                                                            value_483 = local_t2p_l562_5ff29ab6b7_481
                                                            value_484 = local_t2p_l560_5d6fc149fa_472
                                                            value_485 = local_t2p_l561_b018810c9d_477
                                                            value_486 = local_t2p_l548_ea772ff224_392
                                                            value_487 = _Cell(value_486)
                                                            value_488 = _Vector([value_487], 1)
                                                            local_t2p_l563_4270d02cdb_488 = _Cell(value_488)
                                                            value_490 = local_t2p_l563_4270d02cdb_488
                                                            value_491 = value_490
                                                            value_492 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_483, value_484, value_485, value_491, True)
                                                            value_493 = value_492
                                                        else:
                                                            value_494 = local_t2p_l536_9efe786c56_320
                                                            value_495 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_494, True)
                                                            local_t2p_l564_efa1141083_495 = value_495
                                                            value_497 = local_t2p_l564_efa1141083_495
                                                            value_498 = "set"
                                                            value_499 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_498,))
                                                            value_500 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_497, value_499, True)
                                                            local_t2p_l565_579a05e406_500 = value_500
                                                            value_502 = local_t2p_l564_efa1141083_495
                                                            value_503 = local_t2p_l565_579a05e406_500
                                                            value_504 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_502, value_503, True)
                                                            local_t2p_l566_9f1d9cc683_504 = value_504
                                                            value_506 = local_t2p_l566_9f1d9cc683_504
                                                            value_507 = local_t2p_l564_efa1141083_495
                                                            value_508 = local_t2p_l565_579a05e406_500
                                                            value_509 = local_t2p_l549_ee579b0f4e_394
                                                            value_510 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_509, True)
                                                            value_511 = _Cell(value_510)
                                                            value_512 = local_t2p_l548_ea772ff224_392
                                                            value_513 = _Cell(value_512)
                                                            value_514 = _Vector([value_513], 1)
                                                            local_t2p_l567_87123bd059_514 = _Cell(value_514)
                                                            value_516 = local_t2p_l567_87123bd059_514
                                                            value_517 = value_516
                                                            value_518 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_517, True)
                                                            value_519 = _Cell(value_518)
                                                            value_520 = _Vector([value_511, value_519], 2)
                                                            local_t2p_l568_4d938ee070_520 = _Cell(value_520)
                                                            value_522 = local_t2p_l568_4d938ee070_520
                                                            value_523 = value_522
                                                            value_524 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_506, value_507, value_508, value_523, True)
                                                            value_525 = value_524
                                                    value_389()
                                                except _Continue:
                                                    pass
                                                except _Break:
                                                    break
                                                try:
                                                    def value_526():
                                                        nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l543_2f6cc98940_356, local_t2p_l547_9596fa1b52_382
                                                        value_527 = local_t2p_l546_a6850d7b55_379
                                                        value_528 = local_t2p_l547_9596fa1b52_382
                                                        value_529 = value_528 + 1.0
                                                        value_530 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_527, value_529, True)
                                                        local_t2p_l547_9596fa1b52_382 = value_530
                                                    value_526()
                                                except _Continue:
                                                    continue
                                                except _Break:
                                                    break
                                        except _Thrown as value_385:
                                            if value_385.type_key == "_exception_e18b50ad06c684":
                                                local_t2p_l569_e4066fede4_530 = _Cell(value_385.value)
                                                value_532 = None
                                                try:
                                                    try:
                                                        def value_534():
                                                            nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l543_2f6cc98940_356, local_t2p_l547_9596fa1b52_382
                                                            value_535 = local_t2p_l546_a6850d7b55_379
                                                            value_536 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_535, True)
                                                        value_534()
                                                    except _Thrown as value_533:
                                                        if value_533.type_key == "_exception_e18b50ad06c684":
                                                            local_t2p_l570_031a6232cd_536 = _Cell(value_533.value)
                                                        else:
                                                            raise
                                                except BaseException as value_533:
                                                    value_532 = value_533
                                                if not isinstance(value_532, (_Exit, _Abort)):
                                                    try:
                                                        with _Unwinding(state, value_532):
                                                            pass
                                                    except BaseException as value_533:
                                                        value_532 = value_533
                                                if value_532 is not None:
                                                    raise value_532
                                                value_538 = local_t2p_l569_e4066fede4_530._value if not local_t2p_l569_e4066fede4_530._state else local_t2p_l569_e4066fede4_530.get()
                                                raise _Thrown("_exception_e18b50ad06c684", value_538, True)
                                            else:
                                                raise
                                    except BaseException as value_385:
                                        value_384 = value_385
                                    if not isinstance(value_384, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_384):
                                                def value_539():
                                                    nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l543_2f6cc98940_356, local_t2p_l547_9596fa1b52_382
                                                    value_540 = local_t2p_l546_a6850d7b55_379
                                                    value_541 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_540, True)
                                                value_539()
                                        except BaseException as value_385:
                                            value_384 = value_385
                                    if value_384 is not None:
                                        raise value_384
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    value_542 = local_t2p_l542_38d677de85_353
                                    value_543 = local_t2p_l543_2f6cc98940_356
                                    value_544 = value_543 + 1.0
                                    value_545 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_542, value_544, True)
                                    local_t2p_l543_2f6cc98940_356 = value_545
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                        value_360()
                    except _Thrown as value_359:
                        if value_359.type_key == "_exception_e18b50ad06c684":
                            local_t2p_l571_1d9b267f7c_545 = _Cell(value_359.value)
                            value_547 = None
                            try:
                                try:
                                    def value_549():
                                        nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l543_2f6cc98940_356
                                        value_550 = local_t2p_l542_38d677de85_353
                                        value_551 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_550, True)
                                    value_549()
                                except _Thrown as value_548:
                                    if value_548.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l572_9c6a68fa26_551 = _Cell(value_548.value)
                                    else:
                                        raise
                            except BaseException as value_548:
                                value_547 = value_548
                            if not isinstance(value_547, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_547):
                                        pass
                                except BaseException as value_548:
                                    value_547 = value_548
                            if value_547 is not None:
                                raise value_547
                            value_553 = local_t2p_l571_1d9b267f7c_545._value if not local_t2p_l571_1d9b267f7c_545._state else local_t2p_l571_1d9b267f7c_545.get()
                            raise _Thrown("_exception_e18b50ad06c684", value_553, True)
                        else:
                            raise
                except BaseException as value_359:
                    value_358 = value_359
                if not isinstance(value_358, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_358):
                            def value_554():
                                nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l543_2f6cc98940_356
                                value_555 = local_t2p_l542_38d677de85_353
                                value_556 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_555, True)
                            value_554()
                    except BaseException as value_359:
                        value_358 = value_359
                if value_358 is not None:
                    raise value_358
                value_557 = local_t2p_l491_126243e8fb_3
                value_558 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_557, "intersections", True)
                value_559 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_558, True)
                local_t2p_l573_faea95a5e7_559 = value_559
                value_561 = local_t2p_l573_faea95a5e7_559
                value_562 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_561, 0.0, True)
                local_t2p_l574_0796ad2be3_562 = value_562
                value_564 = None
                try:
                    try:
                        def value_566():
                            nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l574_0796ad2be3_562
                            while True:
                                value_567 = local_t2p_l574_0796ad2be3_562
                                value_568 = value_567 >= 0.0
                                value_569 = value_568
                                if not value_569:
                                    break
                                try:
                                    value_570 = local_t2p_l573_faea95a5e7_559
                                    value_571 = local_t2p_l574_0796ad2be3_562
                                    value_572 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_570, value_571, True)
                                    local_t2p_l575_47f4bb310b_572 = value_572
                                    value_574 = local_t2p_l536_9efe786c56_320
                                    value_575 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_574, True)
                                    local_t2p_l576_40d0b7954d_575 = value_575
                                    value_577 = local_t2p_l576_40d0b7954d_575
                                    value_578 = "get"
                                    value_579 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_578,))
                                    value_580 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_577, value_579, True)
                                    local_t2p_l577_ad277bd12b_580 = value_580
                                    value_582 = local_t2p_l576_40d0b7954d_575
                                    value_583 = local_t2p_l577_ad277bd12b_580
                                    value_584 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_582, value_583, True)
                                    local_t2p_l578_3cf192e1e4_584 = value_584
                                    value_586 = local_t2p_l578_3cf192e1e4_584
                                    value_587 = local_t2p_l576_40d0b7954d_575
                                    value_588 = local_t2p_l577_ad277bd12b_580
                                    def value_589():
                                        nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l574_0796ad2be3_562
                                        value_590 = local_t2p_l575_47f4bb310b_572
                                        value_591 = _Cell(value_590)
                                        value_592 = _Vector([value_591], 1)
                                        local_t2p_l579_5663c96628_592 = _Cell(value_592)
                                        value_594 = local_t2p_l579_5663c96628_592
                                        value_595 = value_594
                                        return value_595
                                    value_596 = value_589()
                                    value_597 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_586, value_587, value_588, value_596, True)
                                    value_598 = value_597
                                    local_t2p_l580_2e3b90f1e5_598 = value_598
                                    value_600 = local_t2p_l580_2e3b90f1e5_598
                                    value_601 = value_600.tag
                                    value_602 = value_601 == 0
                                    value_603 = value_602
                                    if not value_602:
                                        value_604 = local_t2p_l580_2e3b90f1e5_598
                                        value_605 = value_604.tag
                                        value_606 = value_605 == 1
                                        value_603 = value_606
                                    if value_603:
                                        value_608 = _Vector([], 0)
                                        local_t2p_l581_a21ccbd132_608 = _Cell(value_608)
                                        value_610 = local_t2p_l581_a21ccbd132_608
                                        value_611 = value_610
                                        value_612 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_611, True)
                                        value_607 = value_612
                                    else:
                                        value_613 = local_t2p_l580_2e3b90f1e5_598
                                        value_607 = value_613
                                    value_614 = value_607
                                    value_615 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_614, True)
                                    local_t2p_l582_9d7e92cd4c_615 = value_615
                                    value_617 = local_t2p_l582_9d7e92cd4c_615
                                    value_618 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_617, 0.0, True)
                                    local_t2p_l583_86a49d153c_618 = value_618
                                    value_620 = None
                                    try:
                                        try:
                                            while True:
                                                value_622 = local_t2p_l583_86a49d153c_618
                                                value_623 = value_622 >= 0.0
                                                value_624 = value_623
                                                if not value_624:
                                                    break
                                                try:
                                                    def value_625():
                                                        nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l574_0796ad2be3_562, local_t2p_l583_86a49d153c_618
                                                        value_626 = local_t2p_l582_9d7e92cd4c_615
                                                        value_627 = local_t2p_l583_86a49d153c_618
                                                        value_628 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_626, value_627, True)
                                                        local_t2p_l584_57f02854f9_628 = value_628
                                                        def value_630():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return unit_d33207cfb7ea.fn____npm_cache_packages_e149b34141797f1bdf_1c20e6c6e3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_630()
                                                            return _Function(unit_d33207cfb7ea.fn____npm_cache_packages_e149b34141797f1bdf_1c20e6c6e3, invoke, clone, state._function_code(unit_d33207cfb7ea.fn____npm_cache_packages_e149b34141797f1bdf_1c20e6c6e3), (state, ))
                                                        value_631 = value_630()
                                                        value_632 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:16631", "foldIntersection", 1.0, "function foldIntersection(json) {\n    const allOf = json.allOf;\n    if (!Array.isArray(allOf) || allOf.length < 2)\n        return;\n    // An `override` runs before this pass and may have written object keywords onto the intersection itself. Those are deliberate, so decline rather than overwrite them.\n    for (const key of FOLDABLE_KEYS)\n        if (key in json)\n            return;\n    // An intersection distributes over a union: `A & (X | Y)` is `(A & X) | (A & Y)`. Only the first union is distributed over; a second one stays among the members every branch folds against, where it fails the object check and declines the whole intersection rather than multiplying out.\n    const unions = allOf.filter((m) => UNION_KEYS.some((k) => Array.isArray(m[k])));\n    let folded = null;\n    if (!unions.length) {\n        folded = foldObjects(allOf);\n    }\n    else {\n        const union = unions[0];\n        const keyword = UNION_KEYS.find((k) => Array.isArray(union[k]));\n        if (Object.keys(union).length !== 1)\n            return;\n        const rest = allOf.filter((m) => m !== union);\n        const branches = union[keyword].map((branch) => foldObjects([...rest, branch]));\n        if (branches.some((b) => !b))\n            return;\n        folded = { [keyword]: branches };\n    }\n    if (!folded)\n        return;\n    delete json.allOf;\n    assignProps(json, folded);\n}", True, True, value_631, True)
                                                        value_633 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        value_634 = local_t2p_l584_57f02854f9_628
                                                        value_635 = _Cell(value_634)
                                                        value_636 = _Vector([value_635], 1)
                                                        local_t2p_l585_ac66cdd81c_636 = _Cell(value_636)
                                                        value_638 = local_t2p_l585_ac66cdd81c_636
                                                        value_639 = value_638
                                                        value_640 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_632, value_633, value_639, "foldIntersection", True, True)
                                                    value_625()
                                                except _Continue:
                                                    pass
                                                except _Break:
                                                    break
                                                try:
                                                    def value_641():
                                                        nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l574_0796ad2be3_562, local_t2p_l583_86a49d153c_618
                                                        value_642 = local_t2p_l582_9d7e92cd4c_615
                                                        value_643 = local_t2p_l583_86a49d153c_618
                                                        value_644 = value_643 + 1.0
                                                        value_645 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_642, value_644, True)
                                                        local_t2p_l583_86a49d153c_618 = value_645
                                                    value_641()
                                                except _Continue:
                                                    continue
                                                except _Break:
                                                    break
                                        except _Thrown as value_621:
                                            if value_621.type_key == "_exception_e18b50ad06c684":
                                                local_t2p_l586_d888c7611e_645 = _Cell(value_621.value)
                                                value_647 = None
                                                try:
                                                    try:
                                                        def value_649():
                                                            nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l574_0796ad2be3_562, local_t2p_l583_86a49d153c_618
                                                            value_650 = local_t2p_l582_9d7e92cd4c_615
                                                            value_651 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_650, True)
                                                        value_649()
                                                    except _Thrown as value_648:
                                                        if value_648.type_key == "_exception_e18b50ad06c684":
                                                            local_t2p_l587_ef53ba7415_651 = _Cell(value_648.value)
                                                        else:
                                                            raise
                                                except BaseException as value_648:
                                                    value_647 = value_648
                                                if not isinstance(value_647, (_Exit, _Abort)):
                                                    try:
                                                        with _Unwinding(state, value_647):
                                                            pass
                                                    except BaseException as value_648:
                                                        value_647 = value_648
                                                if value_647 is not None:
                                                    raise value_647
                                                value_653 = local_t2p_l586_d888c7611e_645._value if not local_t2p_l586_d888c7611e_645._state else local_t2p_l586_d888c7611e_645.get()
                                                raise _Thrown("_exception_e18b50ad06c684", value_653, True)
                                            else:
                                                raise
                                    except BaseException as value_621:
                                        value_620 = value_621
                                    if not isinstance(value_620, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_620):
                                                def value_654():
                                                    nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l574_0796ad2be3_562, local_t2p_l583_86a49d153c_618
                                                    value_655 = local_t2p_l582_9d7e92cd4c_615
                                                    value_656 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_655, True)
                                                value_654()
                                        except BaseException as value_621:
                                            value_620 = value_621
                                    if value_620 is not None:
                                        raise value_620
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    value_657 = local_t2p_l573_faea95a5e7_559
                                    value_658 = local_t2p_l574_0796ad2be3_562
                                    value_659 = value_658 + 1.0
                                    value_660 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_657, value_659, True)
                                    local_t2p_l574_0796ad2be3_562 = value_660
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                        value_566()
                    except _Thrown as value_565:
                        if value_565.type_key == "_exception_e18b50ad06c684":
                            local_t2p_l588_bc059e6636_660 = _Cell(value_565.value)
                            value_662 = None
                            try:
                                try:
                                    def value_664():
                                        nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l574_0796ad2be3_562
                                        value_665 = local_t2p_l573_faea95a5e7_559
                                        value_666 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_665, True)
                                    value_664()
                                except _Thrown as value_663:
                                    if value_663.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l589_4a5b73129b_666 = _Cell(value_663.value)
                                    else:
                                        raise
                            except BaseException as value_663:
                                value_662 = value_663
                            if not isinstance(value_662, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_662):
                                        pass
                                except BaseException as value_663:
                                    value_662 = value_663
                            if value_662 is not None:
                                raise value_662
                            value_668 = local_t2p_l588_bc059e6636_660._value if not local_t2p_l588_bc059e6636_660._state else local_t2p_l588_bc059e6636_660.get()
                            raise _Thrown("_exception_e18b50ad06c684", value_668, True)
                        else:
                            raise
                except BaseException as value_565:
                    value_564 = value_565
                if not isinstance(value_564, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_564):
                            def value_669():
                                nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l574_0796ad2be3_562
                                value_670 = local_t2p_l573_faea95a5e7_559
                                value_671 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_670, True)
                            value_669()
                    except BaseException as value_565:
                        value_564 = value_565
                if value_564 is not None:
                    raise value_564
            else:
                pass
        else:
            pass
        value_672 = local_t2p_l495_67f356c5ec_10
        value_673 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l590_c8a82b8591_673 = value_673
        value_675 = local_t2p_l590_c8a82b8591_673
        value_676 = value_675
        value_677 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_672, value_676, True)
        local_t2p_l591_f4ccb114d8_677 = True
        value_679 = local_t2p_l591_f4ccb114d8_677
        if value_679:
            value_680 = local_t2p_l491_126243e8fb_3
            value_681 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_680, "target", True)
            value_682 = "draft-2020-12"
            value_683 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_682,))
            value_684 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_681, value_683, True)
            value_685 = value_684
            value_686 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_685,))
            value_687 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_686, True)
            if value_687:
                local_t2p_l591_f4ccb114d8_677 = False
                value_688 = local_t2p_l495_67f356c5ec_10
                value_689 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_688, True)
                local_t2p_l592_8741627745_689 = value_689
                value_691 = "$schema"
                value_692 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_691,))
                local_t2p_l593_49880a0aff_692 = value_692
                def value_694():
                    nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l591_f4ccb114d8_677
                    value_695 = "https://json-schema.org/draft/2020-12/schema"
                    value_696 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_695,))
                    local_t2p_l594_2eb9e74e20_696 = value_696
                    value_698 = local_t2p_l592_8741627745_689
                    value_699 = local_t2p_l593_49880a0aff_692
                    value_700 = local_t2p_l594_2eb9e74e20_696
                    value_701 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_698, value_699, value_700, True, True)
                    value_702 = local_t2p_l594_2eb9e74e20_696
                    value_703 = value_702
                    return value_703
                value_704 = value_694()
                value_705 = value_704
            else:
                pass
        else:
            pass
        value_706 = local_t2p_l591_f4ccb114d8_677
        if value_706:
            value_707 = local_t2p_l491_126243e8fb_3
            value_708 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_707, "target", True)
            value_709 = "draft-07"
            value_710 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_709,))
            value_711 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_708, value_710, True)
            value_712 = value_711
            value_713 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_712,))
            value_714 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_713, True)
            if value_714:
                local_t2p_l591_f4ccb114d8_677 = False
                value_715 = local_t2p_l495_67f356c5ec_10
                value_716 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_715, True)
                local_t2p_l595_702cd2a90c_716 = value_716
                value_718 = "$schema"
                value_719 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_718,))
                local_t2p_l596_a29b823e1a_719 = value_719
                def value_721():
                    nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l591_f4ccb114d8_677
                    value_722 = "http://json-schema.org/draft-07/schema#"
                    value_723 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_722,))
                    local_t2p_l597_1c17ea01e4_723 = value_723
                    value_725 = local_t2p_l595_702cd2a90c_716
                    value_726 = local_t2p_l596_a29b823e1a_719
                    value_727 = local_t2p_l597_1c17ea01e4_723
                    value_728 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_725, value_726, value_727, True, True)
                    value_729 = local_t2p_l597_1c17ea01e4_723
                    value_730 = value_729
                    return value_730
                value_731 = value_721()
                value_732 = value_731
            else:
                pass
        else:
            pass
        value_733 = local_t2p_l591_f4ccb114d8_677
        if value_733:
            value_734 = local_t2p_l491_126243e8fb_3
            value_735 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_734, "target", True)
            value_736 = "draft-04"
            value_737 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_736,))
            value_738 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_735, value_737, True)
            value_739 = value_738
            value_740 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_739,))
            value_741 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_740, True)
            if value_741:
                local_t2p_l591_f4ccb114d8_677 = False
                value_742 = local_t2p_l495_67f356c5ec_10
                value_743 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_742, True)
                local_t2p_l598_9c43c683aa_743 = value_743
                value_745 = "$schema"
                value_746 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_745,))
                local_t2p_l599_5709d435a3_746 = value_746
                def value_748():
                    nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l591_f4ccb114d8_677
                    value_749 = "http://json-schema.org/draft-04/schema#"
                    value_750 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_749,))
                    local_t2p_l600_fe6a3b0fe8_750 = value_750
                    value_752 = local_t2p_l598_9c43c683aa_743
                    value_753 = local_t2p_l599_5709d435a3_746
                    value_754 = local_t2p_l600_fe6a3b0fe8_750
                    value_755 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_752, value_753, value_754, True, True)
                    value_756 = local_t2p_l600_fe6a3b0fe8_750
                    value_757 = value_756
                    return value_757
                value_758 = value_748()
                value_759 = value_758
            else:
                pass
        else:
            pass
        value_760 = local_t2p_l591_f4ccb114d8_677
        if value_760:
            value_761 = local_t2p_l491_126243e8fb_3
            value_762 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_761, "target", True)
            value_763 = "openapi-3.0"
            value_764 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_763,))
            value_765 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_762, value_764, True)
            value_766 = value_765
            value_767 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_766,))
            value_768 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_767, True)
            if value_768:
                local_t2p_l591_f4ccb114d8_677 = False
            else:
                pass
        else:
            pass
        value_769 = local_t2p_l591_f4ccb114d8_677
        if value_769:
            pass
        else:
            pass
        value_770 = local_t2p_l491_126243e8fb_3
        value_771 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_770, "external", True)
        local_t2p_l601_17bd24895f_771 = value_771
        value_773 = local_t2p_l601_17bd24895f_771
        value_774 = value_773.tag
        value_775 = value_774 == 0
        value_776 = value_775
        if not value_775:
            value_777 = local_t2p_l601_17bd24895f_771
            value_778 = value_777.tag
            value_779 = value_778 == 1
            value_776 = value_779
        if value_776:
            value_781 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_780 = value_781
        else:
            value_782 = local_t2p_l601_17bd24895f_771
            value_783 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_782, "uri", True)
            value_780 = value_783
        value_784 = value_780
        value_785 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_784, True)
        if value_785:
            value_786 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "id", False, True)
            local_t2p_l602_35ad8f350d_786 = value_786
            value_788 = local_t2p_l602_35ad8f350d_786
            value_789 = local_t2p_l491_126243e8fb_3
            value_790 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_789, "external", True)
            value_791 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_790, "registry", True)
            local_t2p_l603_659002e41b_791 = value_791
            value_793 = local_t2p_l603_659002e41b_791
            value_794 = "get"
            value_795 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_794,))
            value_796 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_793, value_795, True)
            local_t2p_l604_5c73495b6a_796 = value_796
            value_798 = local_t2p_l603_659002e41b_791
            value_799 = local_t2p_l604_5c73495b6a_796
            value_800 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_798, value_799, True)
            local_t2p_l605_f3210bc4db_800 = value_800
            value_802 = local_t2p_l605_f3210bc4db_800
            value_803 = local_t2p_l603_659002e41b_791
            value_804 = local_t2p_l604_5c73495b6a_796
            def value_805():
                nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4
                value_806 = local_t2p_l492_e3178678e3_4
                value_807 = _Cell(value_806)
                value_808 = _Vector([value_807], 1)
                local_t2p_l606_548bfca67e_808 = _Cell(value_808)
                value_810 = local_t2p_l606_548bfca67e_808
                value_811 = value_810
                return value_811
            value_812 = value_805()
            value_813 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_802, value_803, value_804, value_812, True)
            value_814 = value_813
            local_t2p_l607_d1388aeabe_814 = value_814
            value_816 = local_t2p_l607_d1388aeabe_814
            value_817 = value_816.tag
            value_818 = value_817 == 0
            value_819 = value_818
            if not value_818:
                value_820 = local_t2p_l607_d1388aeabe_814
                value_821 = value_820.tag
                value_822 = value_821 == 1
                value_819 = value_822
            if value_819:
                value_824 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_823 = value_824
            else:
                value_825 = local_t2p_l607_d1388aeabe_814
                value_826 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_825, "id", True)
                value_823 = value_826
            value_827 = value_823
            value_828 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_788, value_827, True)
            value_829 = local_t2p_l602_35ad8f350d_786
            value_830 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_829, True)
            value_831 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_830, True)
            value_832 = not (value_831)
            value_833 = value_832
            value_834 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_833,))
            value_835 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_834, True)
            if value_835:
                value_836 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
                value_837 = "Schema is missing an `id` property"
                value_838 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_837,))
                value_839 = _Cell(value_838)
                value_840 = _Vector([value_839], 1)
                local_t2p_l608_0813a5c274_840 = _Cell(value_840)
                value_842 = local_t2p_l608_0813a5c274_840
                value_843 = value_842
                value_844 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_836, value_843, True)
                raise _Thrown("_exception_e18b50ad06c684", value_844, True)
            else:
                pass
            value_845 = local_t2p_l495_67f356c5ec_10
            value_846 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_845, True)
            local_t2p_l609_8eb6f84026_846 = value_846
            value_848 = "$id"
            value_849 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_848,))
            local_t2p_l610_8fcb7e5587_849 = value_849
            def value_851():
                nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4
                value_852 = local_t2p_l491_126243e8fb_3
                value_853 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_852, "external", True)
                local_t2p_l611_023b6f0a0f_853 = value_853
                value_855 = local_t2p_l611_023b6f0a0f_853
                value_856 = "uri"
                value_857 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_856,))
                value_858 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_855, value_857, True)
                local_t2p_l612_762577214f_858 = value_858
                value_860 = local_t2p_l611_023b6f0a0f_853
                value_861 = local_t2p_l612_762577214f_858
                value_862 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_860, value_861, True)
                local_t2p_l613_d8b1291d46_862 = value_862
                value_864 = local_t2p_l613_d8b1291d46_862
                value_865 = local_t2p_l611_023b6f0a0f_853
                value_866 = local_t2p_l612_762577214f_858
                value_867 = local_t2p_l602_35ad8f350d_786
                value_868 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_867, True)
                value_869 = _Cell(value_868)
                value_870 = _Vector([value_869], 1)
                local_t2p_l614_a15f3c9119_870 = _Cell(value_870)
                value_872 = local_t2p_l614_a15f3c9119_870
                value_873 = value_872
                value_874 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_864, value_865, value_866, value_873, True)
                value_875 = value_874
                return value_875
            value_876 = value_851()
            local_t2p_l615_35d3ad9da5_876 = value_876
            value_878 = local_t2p_l609_8eb6f84026_846
            value_879 = local_t2p_l610_8fcb7e5587_849
            value_880 = local_t2p_l615_35d3ad9da5_876
            value_881 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_878, value_879, value_880, True, True)
            value_882 = local_t2p_l615_35d3ad9da5_876
            value_883 = value_882
            value_884 = value_883
        else:
            pass
        def value_885():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_885()
            return _Function(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b, invoke, clone, state._function_code(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b), (state, ))
        value_886 = value_885()
        value_887 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:99", "assignProps", 1.0, "function assignProps(target, ...sources) {\n    for (const source of sources) {\n        for (const key of Reflect.ownKeys(source)) {\n            if (Object.prototype.propertyIsEnumerable.call(source, key)) {\n                assignProp(target, key, source[key]);\n            }\n        }\n    }\n    return target;\n}", True, True, value_886, True)
        value_888 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_889 = local_t2p_l495_67f356c5ec_10
        value_890 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_889, True)
        value_891 = _Cell(value_890)
        value_892 = local_t2p_l493_fa8f39ed4f_6
        value_893 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_892, True)
        value_894 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_893, "defId", True)
        value_895 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_894, True)
        if value_895:
            value_897 = local_t2p_l493_fa8f39ed4f_6
            value_898 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_897, True)
            value_899 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_898, "schema", True)
            value_896 = value_899
        else:
            value_900 = local_t2p_l493_fa8f39ed4f_6
            value_901 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_900, True)
            value_902 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_901, "def", True)
            local_t2p_l616_95e6760c10_902 = value_902
            value_904 = local_t2p_l616_95e6760c10_902
            value_905 = value_904.tag
            value_906 = value_905 == 0
            value_907 = value_906
            if not value_906:
                value_908 = local_t2p_l616_95e6760c10_902
                value_909 = value_908.tag
                value_910 = value_909 == 1
                value_907 = value_910
            if value_907:
                value_912 = local_t2p_l493_fa8f39ed4f_6
                value_913 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_912, True)
                value_914 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_913, "schema", True)
                value_911 = value_914
            else:
                value_915 = local_t2p_l616_95e6760c10_902
                value_911 = value_915
            value_916 = value_911
            value_896 = value_916
        value_917 = _Cell(value_896)
        value_918 = _Vector([value_891, value_917], 2)
        local_t2p_l617_d121c3d9aa_918 = _Cell(value_918)
        value_920 = local_t2p_l617_d121c3d9aa_918
        value_921 = value_920
        value_922 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_887, value_888, value_921, "assignProps", True, True)
        value_923 = local_t2p_l496_5b2a6fdfe1_12
        value_924 = local_t2p_l491_126243e8fb_3
        value_925 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_924, "metadataRegistry", True)
        local_t2p_l618_d76d2823e2_925 = value_925
        value_927 = local_t2p_l618_d76d2823e2_925
        value_928 = "get"
        value_929 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_928,))
        value_930 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_927, value_929, True)
        local_t2p_l619_1075a75d17_930 = value_930
        value_932 = local_t2p_l618_d76d2823e2_925
        value_933 = local_t2p_l619_1075a75d17_930
        value_934 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_932, value_933, True)
        local_t2p_l620_e3a4465859_934 = value_934
        value_936 = local_t2p_l620_e3a4465859_934
        value_937 = local_t2p_l618_d76d2823e2_925
        value_938 = local_t2p_l619_1075a75d17_930
        value_939 = local_t2p_l492_e3178678e3_4
        value_940 = _Cell(value_939)
        value_941 = _Vector([value_940], 1)
        local_t2p_l621_978a7447ec_941 = _Cell(value_941)
        value_943 = local_t2p_l621_978a7447ec_941
        value_944 = value_943
        value_945 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_936, value_937, value_938, value_944, True)
        value_946 = value_945
        local_t2p_l622_45ac3b43a3_946 = value_946
        value_948 = local_t2p_l622_45ac3b43a3_946
        value_949 = value_948.tag
        value_950 = value_949 == 0
        value_951 = value_950
        if not value_950:
            value_952 = local_t2p_l622_45ac3b43a3_946
            value_953 = value_952.tag
            value_954 = value_953 == 1
            value_951 = value_954
        if value_951:
            value_956 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_955 = value_956
        else:
            value_957 = local_t2p_l622_45ac3b43a3_946
            value_958 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_957, "id", True)
            value_955 = value_958
        value_959 = value_955
        value_960 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_923, value_959, True)
        value_961 = local_t2p_l496_5b2a6fdfe1_12
        value_962 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_961, True)
        value_963 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_964 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_962, value_963, True)
        value_965 = not (value_964)
        value_966 = value_965
        value_967 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_966,))
        local_t2p_l623_9ee99d117b_967 = value_967
        value_969 = local_t2p_l623_9ee99d117b_967
        value_970 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_969, True)
        if value_970:
            value_972 = local_t2p_l495_67f356c5ec_10
            value_973 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_972, True)
            value_974 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_973, "id", True)
            value_975 = local_t2p_l496_5b2a6fdfe1_12
            value_976 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_975, True)
            value_977 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_974, value_976, True)
            value_978 = value_977
            value_979 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_978,))
            value_971 = value_979
        else:
            value_980 = local_t2p_l623_9ee99d117b_967
            value_971 = value_980
        value_981 = value_971
        value_982 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_981, True)
        if value_982:
            value_983 = local_t2p_l495_67f356c5ec_10
            value_984 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_983, True)
            value_985 = "id"
            value_986 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_985,))
            value_987 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_984, value_986, True, True)
            value_988 = value_987
            value_989 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_988,))
        else:
            pass
        value_990 = local_t2p_l497_ae6655a79d_14
        value_991 = local_t2p_l491_126243e8fb_3
        value_992 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_991, "external", True)
        local_t2p_l624_a8286437f2_992 = value_992
        value_994 = local_t2p_l624_a8286437f2_992
        value_995 = value_994.tag
        value_996 = value_995 == 0
        value_997 = value_996
        if not value_996:
            value_998 = local_t2p_l624_a8286437f2_992
            value_999 = value_998.tag
            value_1000 = value_999 == 1
            value_997 = value_1000
        if value_997:
            value_1002 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_1001 = value_1002
        else:
            value_1003 = local_t2p_l624_a8286437f2_992
            value_1004 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1003, "defs", True)
            value_1001 = value_1004
        value_1005 = value_1001
        local_t2p_l625_0c37b66775_1005 = value_1005
        value_1007 = local_t2p_l625_0c37b66775_1005
        value_1008 = value_1007.tag
        value_1009 = value_1008 == 0
        value_1010 = value_1009
        if not value_1009:
            value_1011 = local_t2p_l625_0c37b66775_1005
            value_1012 = value_1011.tag
            value_1013 = value_1012 == 1
            value_1010 = value_1013
        if value_1010:
            value_1015 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l626_61cc1c48af_1015 = value_1015
            value_1017 = local_t2p_l626_61cc1c48af_1015
            value_1018 = value_1017
            value_1014 = value_1018
        else:
            value_1019 = local_t2p_l625_0c37b66775_1005
            value_1014 = value_1019
        value_1020 = value_1014
        value_1021 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_990, value_1020, True)
        value_1022 = local_t2p_l491_126243e8fb_3
        value_1023 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1022, "external", True)
        value_1024 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1023, True)
        value_1025 = not (value_1024)
        value_1026 = value_1025
        value_1027 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1026,))
        local_t2p_l627_ec02110cf1_1027 = value_1027
        value_1029 = local_t2p_l627_ec02110cf1_1027
        value_1030 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1029, True)
        if value_1030:
            value_1032 = local_t2p_l627_ec02110cf1_1027
            value_1031 = value_1032
        else:
            value_1033 = local_t2p_l491_126243e8fb_3
            value_1034 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1033, "sharedEmitDoneFor", True)
            value_1035 = local_t2p_l491_126243e8fb_3
            value_1036 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1035, "external", True)
            value_1037 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_1034, value_1036, True)
            value_1038 = not (value_1037)
            value_1039 = value_1038
            value_1040 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1039,))
            value_1031 = value_1040
        value_1041 = value_1031
        value_1042 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1041, True)
        if value_1042:
            value_1043 = local_t2p_l491_126243e8fb_3
            value_1044 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1043, "seen", True)
            local_t2p_l628_7e537a3793_1044 = value_1044
            value_1046 = local_t2p_l628_7e537a3793_1044
            value_1047 = "entries"
            value_1048 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1047,))
            value_1049 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_1046, value_1048, True)
            local_t2p_l629_84820646ce_1049 = value_1049
            value_1051 = local_t2p_l628_7e537a3793_1044
            value_1052 = local_t2p_l629_84820646ce_1049
            value_1053 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_1051, value_1052, True)
            local_t2p_l630_3cf3c6f06c_1053 = value_1053
            value_1055 = local_t2p_l630_3cf3c6f06c_1053
            value_1056 = local_t2p_l628_7e537a3793_1044
            value_1057 = local_t2p_l629_84820646ce_1049
            value_1058 = _Vector([], 0)
            local_t2p_l631_a651988f89_1058 = _Cell(value_1058)
            value_1060 = local_t2p_l631_a651988f89_1058
            value_1061 = value_1060
            value_1062 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_1055, value_1056, value_1057, value_1061, True)
            value_1063 = value_1062
            value_1064 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_1063, True)
            local_t2p_l632_8be0073996_1064 = value_1064
            value_1066 = local_t2p_l632_8be0073996_1064
            value_1067 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_1066, 0.0, True)
            local_t2p_l633_e0a42c7c9f_1067 = value_1067
            value_1069 = None
            try:
                try:
                    def value_1071():
                        nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l633_e0a42c7c9f_1067
                        while True:
                            value_1072 = local_t2p_l633_e0a42c7c9f_1067
                            value_1073 = value_1072 >= 0.0
                            value_1074 = value_1073
                            if not value_1074:
                                break
                            try:
                                value_1075 = local_t2p_l632_8be0073996_1064
                                value_1076 = local_t2p_l633_e0a42c7c9f_1067
                                value_1077 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_1075, value_1076, True)
                                local_t2p_l634_a026369f9e_1077 = value_1077
                                value_1079 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "seen", False, True)
                                local_t2p_l635_82f0ee5a18_1079 = value_1079
                                value_1081 = local_t2p_l635_82f0ee5a18_1079
                                value_1082 = local_t2p_l634_a026369f9e_1077
                                value_1083 = 1.0
                                value_1084 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1083,))
                                value_1085 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_1082, value_1084, True)
                                value_1086 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1081, value_1085, True)
                                value_1087 = local_t2p_l635_82f0ee5a18_1079
                                value_1088 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1087, True)
                                value_1089 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1088, "def", True)
                                local_t2p_l636_6650c94c34_1089 = value_1089
                                value_1091 = local_t2p_l636_6650c94c34_1089
                                value_1092 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1091, True)
                                if value_1092:
                                    value_1094 = local_t2p_l635_82f0ee5a18_1079
                                    value_1095 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1094, True)
                                    value_1096 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1095, "defId", True)
                                    value_1093 = value_1096
                                else:
                                    value_1097 = local_t2p_l636_6650c94c34_1089
                                    value_1093 = value_1097
                                value_1098 = value_1093
                                value_1099 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1098, True)
                                if value_1099:
                                    value_1100 = local_t2p_l635_82f0ee5a18_1079
                                    value_1101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1100, True)
                                    value_1102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1101, "def", True)
                                    value_1103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1102, "id", True)
                                    value_1104 = local_t2p_l635_82f0ee5a18_1079
                                    value_1105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1104, True)
                                    value_1106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1105, "defId", True)
                                    value_1107 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_1103, value_1106, True)
                                    value_1108 = value_1107
                                    value_1109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1108,))
                                    value_1110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1109, True)
                                    if value_1110:
                                        value_1111 = local_t2p_l635_82f0ee5a18_1079
                                        value_1112 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1111, True)
                                        value_1113 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1112, "def", True)
                                        value_1114 = "id"
                                        value_1115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1114,))
                                        value_1116 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_1113, value_1115, True, True)
                                        value_1117 = value_1116
                                        value_1118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1117,))
                                    else:
                                        pass
                                    value_1119 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
                                    value_1119 = value_1119._value if not value_1119._state else value_1119.get()
                                    value_1120 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_1119, "assignProp", "assignProp", True)
                                    value_1121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_1122 = local_t2p_l497_ae6655a79d_14
                                    value_1123 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1122, True)
                                    value_1124 = _Cell(value_1123)
                                    value_1125 = local_t2p_l635_82f0ee5a18_1079
                                    value_1126 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1125, True)
                                    value_1127 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1126, "defId", True)
                                    value_1128 = _Cell(value_1127)
                                    value_1129 = local_t2p_l635_82f0ee5a18_1079
                                    value_1130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1129, True)
                                    value_1131 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1130, "def", True)
                                    value_1132 = _Cell(value_1131)
                                    value_1133 = _Vector([value_1124, value_1128, value_1132], 3)
                                    local_t2p_l637_47b830c661_1133 = _Cell(value_1133)
                                    value_1135 = local_t2p_l637_47b830c661_1133
                                    value_1136 = value_1135
                                    value_1137 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1120, value_1121, value_1136, "assignProp", True, True)
                                else:
                                    pass
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_1138 = local_t2p_l632_8be0073996_1064
                                value_1139 = local_t2p_l633_e0a42c7c9f_1067
                                value_1140 = value_1139 + 1.0
                                value_1141 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_1138, value_1140, True)
                                local_t2p_l633_e0a42c7c9f_1067 = value_1141
                            except _Continue:
                                continue
                            except _Break:
                                break
                    value_1071()
                except _Thrown as value_1070:
                    if value_1070.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l638_6444e06f1d_1141 = _Cell(value_1070.value)
                        value_1143 = None
                        try:
                            try:
                                def value_1145():
                                    nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l633_e0a42c7c9f_1067
                                    value_1146 = local_t2p_l632_8be0073996_1064
                                    value_1147 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_1146, True)
                                value_1145()
                            except _Thrown as value_1144:
                                if value_1144.type_key == "_exception_e18b50ad06c684":
                                    local_t2p_l639_d53044111a_1147 = _Cell(value_1144.value)
                                else:
                                    raise
                        except BaseException as value_1144:
                            value_1143 = value_1144
                        if not isinstance(value_1143, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_1143):
                                    pass
                            except BaseException as value_1144:
                                value_1143 = value_1144
                        if value_1143 is not None:
                            raise value_1143
                        value_1149 = local_t2p_l638_6444e06f1d_1141._value if not local_t2p_l638_6444e06f1d_1141._state else local_t2p_l638_6444e06f1d_1141.get()
                        raise _Thrown("_exception_e18b50ad06c684", value_1149, True)
                    else:
                        raise
            except BaseException as value_1070:
                value_1069 = value_1070
            if not isinstance(value_1069, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_1069):
                        def value_1150():
                            nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4, local_t2p_l633_e0a42c7c9f_1067
                            value_1151 = local_t2p_l632_8be0073996_1064
                            value_1152 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_1151, True)
                        value_1150()
                except BaseException as value_1070:
                    value_1069 = value_1070
            if value_1069 is not None:
                raise value_1069
        else:
            pass
        value_1153 = local_t2p_l491_126243e8fb_3
        value_1154 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1153, "external", True)
        value_1155 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1154, True)
        if value_1155:
            value_1156 = local_t2p_l491_126243e8fb_3
            local_t2p_l640_85f8367caa_1156 = value_1156
            value_1158 = "sharedEmitDoneFor"
            value_1159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1158,))
            local_t2p_l641_85da2fe7a1_1159 = value_1159
            value_1161 = local_t2p_l491_126243e8fb_3
            value_1162 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1161, "external", True)
            local_t2p_l642_998f1173c8_1162 = value_1162
            value_1164 = local_t2p_l640_85f8367caa_1156
            value_1165 = local_t2p_l641_85da2fe7a1_1159
            value_1166 = local_t2p_l642_998f1173c8_1162
            value_1167 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1164, value_1165, value_1166, True, True)
            value_1168 = local_t2p_l642_998f1173c8_1162
            value_1169 = value_1168
            value_1170 = value_1169
        else:
            pass
        value_1171 = local_t2p_l491_126243e8fb_3
        value_1172 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1171, "external", True)
        value_1173 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1172, True)
        if value_1173:
            pass
        else:
            value_1174 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
            local_t2p_l643_9b82357b6d_1174 = value_1174
            value_1176 = local_t2p_l643_9b82357b6d_1174
            value_1177 = "keys"
            value_1178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1177,))
            value_1179 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_1176, value_1178, True)
            local_t2p_l644_1fb6468999_1179 = value_1179
            value_1181 = local_t2p_l643_9b82357b6d_1174
            value_1182 = local_t2p_l644_1fb6468999_1179
            value_1183 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_1181, value_1182, True)
            local_t2p_l645_e74e9d1d11_1183 = value_1183
            value_1185 = local_t2p_l645_e74e9d1d11_1183
            value_1186 = local_t2p_l643_9b82357b6d_1174
            value_1187 = local_t2p_l644_1fb6468999_1179
            value_1188 = local_t2p_l497_ae6655a79d_14
            value_1189 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1188, True)
            value_1190 = _Cell(value_1189)
            value_1191 = _Vector([value_1190], 1)
            local_t2p_l646_9f9576e58c_1191 = _Cell(value_1191)
            value_1193 = local_t2p_l646_9f9576e58c_1191
            value_1194 = value_1193
            value_1195 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_1185, value_1186, value_1187, value_1194, True)
            value_1196 = value_1195
            value_1197 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1196, "length", True)
            value_1198 = 0.0
            value_1199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1198,))
            value_1200 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_1197, value_1199, "Gt", True)
            value_1201 = value_1200
            value_1202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1201,))
            value_1203 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1202, True)
            if value_1203:
                value_1204 = local_t2p_l491_126243e8fb_3
                value_1205 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1204, "target", True)
                value_1206 = "draft-2020-12"
                value_1207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1206,))
                value_1208 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_1205, value_1207, True)
                value_1209 = value_1208
                value_1210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1209,))
                value_1211 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1210, True)
                if value_1211:
                    def value_1212():
                        nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4
                        value_1213 = local_t2p_l495_67f356c5ec_10
                        value_1214 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1213, True)
                        local_t2p_l647_f7fab69391_1214 = value_1214
                        value_1216 = "$defs"
                        value_1217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1216,))
                        local_t2p_l648_ad779565a6_1217 = value_1217
                        value_1219 = local_t2p_l497_ae6655a79d_14
                        value_1220 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1219, True)
                        local_t2p_l649_05842a0753_1220 = value_1220
                        value_1222 = local_t2p_l647_f7fab69391_1214
                        value_1223 = local_t2p_l648_ad779565a6_1217
                        value_1224 = local_t2p_l649_05842a0753_1220
                        value_1225 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1222, value_1223, value_1224, True, True)
                        value_1226 = local_t2p_l649_05842a0753_1220
                        value_1227 = value_1226
                        value_1228 = value_1227
                        return value_1228
                    value_1229 = value_1212()
                else:
                    def value_1230():
                        nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4
                        value_1231 = local_t2p_l495_67f356c5ec_10
                        value_1232 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1231, True)
                        local_t2p_l650_18d74559bc_1232 = value_1232
                        value_1234 = "definitions"
                        value_1235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1234,))
                        local_t2p_l651_34cfb1359f_1235 = value_1235
                        value_1237 = local_t2p_l497_ae6655a79d_14
                        value_1238 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1237, True)
                        local_t2p_l652_5894f26a25_1238 = value_1238
                        value_1240 = local_t2p_l650_18d74559bc_1232
                        value_1241 = local_t2p_l651_34cfb1359f_1235
                        value_1242 = local_t2p_l652_5894f26a25_1238
                        value_1243 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1240, value_1241, value_1242, True, True)
                        value_1244 = local_t2p_l652_5894f26a25_1238
                        value_1245 = value_1244
                        value_1246 = value_1245
                        return value_1246
                    value_1247 = value_1230()
            else:
                pass
        value_1248 = None
        try:
            try:
                value_1250 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "finalized", False, True)
                local_t2p_l653_07b27e793e_1250 = value_1250
                value_1252 = local_t2p_l653_07b27e793e_1250
                value_1253 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
                local_t2p_l654_678a640f03_1253 = value_1253
                value_1255 = local_t2p_l654_678a640f03_1253
                value_1256 = "parse"
                value_1257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1256,))
                value_1258 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_1255, value_1257, True)
                local_t2p_l655_353af15445_1258 = value_1258
                value_1260 = local_t2p_l654_678a640f03_1253
                value_1261 = local_t2p_l655_353af15445_1258
                value_1262 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_1260, value_1261, True)
                local_t2p_l656_cd98ff9fb5_1262 = value_1262
                value_1264 = local_t2p_l656_cd98ff9fb5_1262
                value_1265 = local_t2p_l654_678a640f03_1253
                value_1266 = local_t2p_l655_353af15445_1258
                def value_1267():
                    nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4
                    value_1268 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
                    local_t2p_l657_7d4f4a1a81_1268 = value_1268
                    value_1270 = local_t2p_l657_7d4f4a1a81_1268
                    value_1271 = "stringify"
                    value_1272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1271,))
                    value_1273 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_1270, value_1272, True)
                    local_t2p_l658_63d3135f75_1273 = value_1273
                    value_1275 = local_t2p_l657_7d4f4a1a81_1268
                    value_1276 = local_t2p_l658_63d3135f75_1273
                    value_1277 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_1275, value_1276, True)
                    local_t2p_l659_baca5b472a_1277 = value_1277
                    value_1279 = local_t2p_l659_baca5b472a_1277
                    value_1280 = local_t2p_l657_7d4f4a1a81_1268
                    value_1281 = local_t2p_l658_63d3135f75_1273
                    value_1282 = local_t2p_l495_67f356c5ec_10
                    value_1283 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1282, True)
                    value_1284 = _Cell(value_1283)
                    value_1285 = _Vector([value_1284], 1)
                    local_t2p_l660_4f8a1c8e3f_1285 = _Cell(value_1285)
                    value_1287 = local_t2p_l660_4f8a1c8e3f_1285
                    value_1288 = value_1287
                    value_1289 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_1279, value_1280, value_1281, value_1288, True)
                    value_1290 = value_1289
                    return value_1290
                value_1291 = value_1267()
                value_1292 = _Cell(value_1291)
                value_1293 = _Vector([value_1292], 1)
                local_t2p_l661_e945fede9b_1293 = _Cell(value_1293)
                value_1295 = local_t2p_l661_e945fede9b_1293
                value_1296 = value_1295
                value_1297 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_1264, value_1265, value_1266, value_1296, True)
                value_1298 = value_1297
                value_1299 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1252, value_1298, True)
                value_1300 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                local_t2p_l662_a458eb8ed8_1300 = value_1300
                value_1302 = local_t2p_l662_a458eb8ed8_1300
                value_1303 = "defineProperty"
                value_1304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1303,))
                value_1305 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_1302, value_1304, True)
                local_t2p_l663_97fcd78a94_1305 = value_1305
                value_1307 = local_t2p_l662_a458eb8ed8_1300
                value_1308 = local_t2p_l663_97fcd78a94_1305
                value_1309 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_1307, value_1308, True)
                local_t2p_l664_0e5f0726fa_1309 = value_1309
                value_1311 = local_t2p_l664_0e5f0726fa_1309
                value_1312 = local_t2p_l662_a458eb8ed8_1300
                value_1313 = local_t2p_l663_97fcd78a94_1305
                value_1314 = local_t2p_l653_07b27e793e_1250
                value_1315 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1314, True)
                value_1316 = _Cell(value_1315)
                value_1317 = "~standard"
                value_1318 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1317,))
                value_1319 = _Cell(value_1318)
                def value_1320():
                    nonlocal local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4
                    value_1321 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                    local_t2p_l665_f03452befc_1321 = value_1321
                    value_1323 = local_t2p_l665_f03452befc_1321
                    value_1324 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                    local_t2p_l666_e16dd55cc3_1324 = value_1324
                    value_1326 = local_t2p_l666_e16dd55cc3_1324
                    value_1327 = local_t2p_l492_e3178678e3_4
                    value_1328 = "~standard"
                    value_1329 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1328,))
                    value_1330 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_1327, value_1329, True)
                    value_1331 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_1326, value_1330, True)
                    value_1332 = local_t2p_l666_e16dd55cc3_1324
                    value_1333 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                    local_t2p_l667_78a377b956_1333 = value_1333
                    value_1335 = local_t2p_l667_78a377b956_1333
                    value_1336 = state.global____npm_cache_packages_e149b34141797f1bdf_9fe5025e50
                    value_1336 = value_1336._value if not value_1336._state else value_1336.get()
                    value_1337 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1336, "createStandardJSONSchemaMethod", True)
                    value_1338 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_1339 = local_t2p_l492_e3178678e3_4
                    value_1340 = _Cell(value_1339)
                    value_1341 = "input"
                    value_1342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1341,))
                    value_1343 = _Cell(value_1342)
                    value_1344 = local_t2p_l491_126243e8fb_3
                    value_1345 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1344, "processors", True)
                    value_1346 = _Cell(value_1345)
                    value_1347 = _Vector([value_1340, value_1343, value_1346], 3)
                    local_t2p_l668_105b601752_1347 = _Cell(value_1347)
                    value_1349 = local_t2p_l668_105b601752_1347
                    value_1350 = value_1349
                    value_1351 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1337, value_1338, value_1350, "createStandardJSONSchemaMethod", True, True)
                    value_1352 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_1335, "input", value_1351, True)
                    value_1353 = local_t2p_l667_78a377b956_1333
                    value_1354 = state.global____npm_cache_packages_e149b34141797f1bdf_9fe5025e50
                    value_1354 = value_1354._value if not value_1354._state else value_1354.get()
                    value_1355 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1354, "createStandardJSONSchemaMethod", True)
                    value_1356 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_1357 = local_t2p_l492_e3178678e3_4
                    value_1358 = _Cell(value_1357)
                    value_1359 = "output"
                    value_1360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1359,))
                    value_1361 = _Cell(value_1360)
                    value_1362 = local_t2p_l491_126243e8fb_3
                    value_1363 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1362, "processors", True)
                    value_1364 = _Cell(value_1363)
                    value_1365 = _Vector([value_1358, value_1361, value_1364], 3)
                    local_t2p_l669_b5eb9cb06d_1365 = _Cell(value_1365)
                    value_1367 = local_t2p_l669_b5eb9cb06d_1365
                    value_1368 = value_1367
                    value_1369 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1355, value_1356, value_1368, "createStandardJSONSchemaMethod", True, True)
                    value_1370 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_1353, "output", value_1369, True)
                    value_1371 = local_t2p_l667_78a377b956_1333
                    value_1372 = value_1371
                    value_1373 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_1332, "jsonSchema", value_1372, True)
                    value_1374 = local_t2p_l666_e16dd55cc3_1324
                    value_1375 = value_1374
                    value_1376 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_1323, "value", value_1375, True)
                    value_1377 = local_t2p_l665_f03452befc_1321
                    value_1378 = False
                    value_1379 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1378,))
                    value_1380 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_1377, "enumerable", value_1379, True)
                    value_1381 = local_t2p_l665_f03452befc_1321
                    value_1382 = False
                    value_1383 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1382,))
                    value_1384 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_1381, "writable", value_1383, True)
                    value_1385 = local_t2p_l665_f03452befc_1321
                    value_1386 = value_1385
                    return value_1386
                value_1387 = value_1320()
                value_1388 = _Cell(value_1387)
                value_1389 = _Vector([value_1316, value_1319, value_1388], 3)
                local_t2p_l670_82db0306ec_1389 = _Cell(value_1389)
                value_1391 = local_t2p_l670_82db0306ec_1389
                value_1392 = value_1391
                value_1393 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_1311, value_1312, value_1313, value_1392, True)
                value_1394 = value_1393
                value_1395 = local_t2p_l653_07b27e793e_1250
                value_1396 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1395, True)
                raise _Return(value_1396)
            except _Thrown as value_1249:
                if value_1249.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l671_de96e09137_1396 = _Cell(value_1249.value)
                    value_1398 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
                    value_1399 = "Error converting schema to JSON."
                    value_1400 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1399,))
                    value_1401 = _Cell(value_1400)
                    value_1402 = _Vector([value_1401], 1)
                    local_t2p_l672_cebd02ed0f_1402 = _Cell(value_1402)
                    value_1404 = local_t2p_l672_cebd02ed0f_1402
                    value_1405 = value_1404
                    value_1406 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_1398, value_1405, True)
                    raise _Thrown("_exception_e18b50ad06c684", value_1406, True)
                else:
                    raise
        except BaseException as value_1249:
            value_1248 = value_1249
        if not isinstance(value_1248, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_1248):
                    pass
            except BaseException as value_1249:
                value_1248 = value_1249
        if value_1248 is not None:
            raise value_1248
        value_1407 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_1407)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_eb2b45e618 = False
def fn____npm_cache_packages_e149b34141797f1bdf_eb2b45e618(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_eb2b45e618"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb2b45e618, unit_1cd8e40752bf, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb2b45e618:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb2b45e618 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1b7fe99d5b = False
def fn____npm_cache_packages_e149b34141797f1bdf_1b7fe99d5b(state, local_t2p_l849_f06c4e3c00_0, local_t2p_l850_0b696ecda2_1, local_t2p_l851_e0ba5d4a20_2, local_t2p_l852_424eb2d74c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1b7fe99d5b"
    if not _by_value:
        local_t2p_l849_f06c4e3c00_0 = local_t2p_l849_f06c4e3c00_0._value if not local_t2p_l849_f06c4e3c00_0._state else local_t2p_l849_f06c4e3c00_0.get()
        local_t2p_l850_0b696ecda2_1 = local_t2p_l850_0b696ecda2_1._value if not local_t2p_l850_0b696ecda2_1._state else local_t2p_l850_0b696ecda2_1.get()
        local_t2p_l852_424eb2d74c_3 = local_t2p_l852_424eb2d74c_3._value if not local_t2p_l852_424eb2d74c_3._state else local_t2p_l852_424eb2d74c_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b7fe99d5b, unit_51fda80c043a, unit_8c3c7782337c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b7fe99d5b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_4 as unit_8c3c7782337c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b7fe99d5b = True
    try:
        value_5 = local_t2p_l850_0b696ecda2_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l852_424eb2d74c_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l849_f06c4e3c00_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l852_424eb2d74c_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_8c3c7782337c.fn____npm_cache_packages_e149b34141797f1bdf_907acd20c4(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ce024ea04b = False
def fn____npm_cache_packages_e149b34141797f1bdf_ce024ea04b(state, local_t2p_l875_a1e9e482e6_0, local_t2p_l876_47a0f54ff9_1, local_t2p_l877_419d30831f_2, local_t2p_l878_8a378dbd45_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ce024ea04b"
    if not _by_value:
        local_t2p_l878_8a378dbd45_3 = local_t2p_l878_8a378dbd45_3._value if not local_t2p_l878_8a378dbd45_3._state else local_t2p_l878_8a378dbd45_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ce024ea04b, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ce024ea04b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ce024ea04b = True
    try:
        value_5 = local_t2p_l878_8a378dbd45_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "additionalProperties", True)
        value_7 = False
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_7,))
        value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_6, value_8, True)
        value_10 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_67909b23bb = False
def fn____npm_cache_packages_e149b34141797f1bdf_67909b23bb(state, local_t2p_l946_98d75d0a2a_0, local_t2p_l947_dfaeb78d22_1, local_t2p_l948_6a49b6293e_2, local_t2p_l949_8b2ab5495f_3, local_t2p_l950_7de07bd2bf_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_67909b23bb"
    if not _by_value:
        local_t2p_l946_98d75d0a2a_0 = local_t2p_l946_98d75d0a2a_0._value if not local_t2p_l946_98d75d0a2a_0._state else local_t2p_l946_98d75d0a2a_0.get()
        local_t2p_l947_dfaeb78d22_1 = local_t2p_l947_dfaeb78d22_1._value if not local_t2p_l947_dfaeb78d22_1._state else local_t2p_l947_dfaeb78d22_1.get()
        local_t2p_l948_6a49b6293e_2 = local_t2p_l948_6a49b6293e_2._value if not local_t2p_l948_6a49b6293e_2._state else local_t2p_l948_6a49b6293e_2.get()
        local_t2p_l950_7de07bd2bf_4 = local_t2p_l950_7de07bd2bf_4._value if not local_t2p_l950_7de07bd2bf_4._state else local_t2p_l950_7de07bd2bf_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_67909b23bb, unit_51fda80c043a, unit_d9bcd139abe3
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_67909b23bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_c as unit_d9bcd139abe3
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_67909b23bb = True
    try:
        value_6 = local_t2p_l946_98d75d0a2a_0
        value_7 = local_t2p_l950_7de07bd2bf_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l947_dfaeb78d22_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l948_6a49b6293e_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l950_7de07bd2bf_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_d9bcd139abe3.fn____npm_cache_packages_e149b34141797f1bdf_f90dcafe7a(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ed25a5cb6b = False
def fn____npm_cache_packages_e149b34141797f1bdf_ed25a5cb6b(state, local_t2p_l958_98f1915cd5_0, local_t2p_l959_2bb5b029e5_1, local_t2p_l960_822107ecc4_2, local_t2p_l961_2d46d8b4ae_3, local_t2p_l962_0bd80b9ec5_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ed25a5cb6b"
    if not _by_value:
        local_t2p_l958_98f1915cd5_0 = local_t2p_l958_98f1915cd5_0._value if not local_t2p_l958_98f1915cd5_0._state else local_t2p_l958_98f1915cd5_0.get()
        local_t2p_l959_2bb5b029e5_1 = local_t2p_l959_2bb5b029e5_1._value if not local_t2p_l959_2bb5b029e5_1._state else local_t2p_l959_2bb5b029e5_1.get()
        local_t2p_l960_822107ecc4_2 = local_t2p_l960_822107ecc4_2._value if not local_t2p_l960_822107ecc4_2._state else local_t2p_l960_822107ecc4_2.get()
        local_t2p_l962_0bd80b9ec5_4 = local_t2p_l962_0bd80b9ec5_4._value if not local_t2p_l962_0bd80b9ec5_4._state else local_t2p_l962_0bd80b9ec5_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed25a5cb6b, unit_32323df03657, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed25a5cb6b:
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_8 as unit_32323df03657
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed25a5cb6b = True
    try:
        value_6 = local_t2p_l958_98f1915cd5_0
        value_7 = local_t2p_l962_0bd80b9ec5_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l959_2bb5b029e5_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l960_822107ecc4_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l962_0bd80b9ec5_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_199ea70827(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0419676b5d = False
def fn____npm_cache_packages_e149b34141797f1bdf_0419676b5d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0419676b5d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0419676b5d, unit_1cd8e40752bf
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0419676b5d:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0419676b5d = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
