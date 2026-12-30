# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_719833f874 = False
def fn____npm_cache_packages_e149b34141797f1bdf_719833f874(state, local_t2p_l192_b4c235048b_0, local_t2p_l193_447a231ebb_1, local_t2p_l194_cfeac37c04_2, local_t2p_l195_c327a541d6_3, local_t2p_l196_c7afb23433_4, local_t2p_l197_205f8a75d2_5, local_t2p_l198_da5bf2b888_6, local_t2p_l199_7c77063e68_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_719833f874"
    if not _by_value:
        local_t2p_l195_c327a541d6_3 = local_t2p_l195_c327a541d6_3._value if not local_t2p_l195_c327a541d6_3._state else local_t2p_l195_c327a541d6_3.get()
        local_t2p_l196_c7afb23433_4 = local_t2p_l196_c7afb23433_4._value if not local_t2p_l196_c7afb23433_4._state else local_t2p_l196_c7afb23433_4.get()
        local_t2p_l197_205f8a75d2_5 = local_t2p_l197_205f8a75d2_5._value if not local_t2p_l197_205f8a75d2_5._state else local_t2p_l197_205f8a75d2_5.get()
        local_t2p_l198_da5bf2b888_6 = local_t2p_l198_da5bf2b888_6._value if not local_t2p_l198_da5bf2b888_6._state else local_t2p_l198_da5bf2b888_6.get()
        local_t2p_l199_7c77063e68_7 = local_t2p_l199_7c77063e68_7._value if not local_t2p_l199_7c77063e68_7._state else local_t2p_l199_7c77063e68_7.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_719833f874, unit_2fd2b32da27f, unit_3d0c4d3b503e, unit_444b26dc5b65, unit_4d89f1d7a209, unit_51fda80c043a, unit_67ea2f6cc884, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_719833f874:
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_b as unit_444b26dc5b65
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_719833f874 = True
    try:
        value_9 = local_t2p_l199_7c77063e68_7
        local_t2p_l200_41909c15b8_9 = value_9
        value_11 = local_t2p_l200_41909c15b8_9
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = _storage._equal_e18b50ad06c684(value_11, value_12)
        if value_13:
            value_15 = True
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
            value_14 = value_16
        else:
            value_17 = local_t2p_l200_41909c15b8_9
            value_14 = value_17
        value_18 = value_14
        local_t2p_l201_6cec617665_18 = value_18
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "contentLen", False, True)
        local_t2p_l202_29620d5fd4_20 = value_20
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "constantCount", False, True)
        local_t2p_l203_4e0e49947a_22 = value_22
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "constantCounter", False, True)
        local_t2p_l204_5d2babe075_24 = value_24
        value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "varCounter", False, True)
        local_t2p_l205_1523613f66_26 = value_26
        value_28 = local_t2p_l202_29620d5fd4_20
        value_29 = local_t2p_l195_c327a541d6_3
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "content", True)
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, "length", True)
        value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_31, True)
        value_33 = local_t2p_l203_4e0e49947a_22
        value_34 = local_t2p_l196_c7afb23433_4
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "constants", True)
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "size", True)
        value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_33, value_36, True)
        value_38 = local_t2p_l204_5d2babe075_24
        value_39 = local_t2p_l196_c7afb23433_4
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "constantCounter", True)
        value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_38, value_40, True)
        value_42 = local_t2p_l205_1523613f66_26
        value_43 = local_t2p_l196_c7afb23433_4
        value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_43, "varCounter", True)
        value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_42, value_44, True)
        value_46 = None
        try:
            try:
                def value_48():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_48()
                    return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d), (state, ))
                value_49 = value_48()
                value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:34243", "generateCheck", 4.0, "function generateCheck(doc, ctx, schema, accessor, needsValue = true) {\n    const def = schema._zod.def;\n    const type = def.type;\n    // A coercing schema would compile to the bare type test and reject what it should convert; inside a union that reads as a rejected branch, so refuse at codegen.\n    if (def.coerce) {\n        throw new ZodCompileUnsupportedError(`coercion (z.coerce.${type}())`);\n    }\n    // A node builds its output when its caller reads one, or when it carries checks of its own, since a check reads what was built. One polarity for the whole walk: this is what the node does, and it is what its children are told they need.\n    const buildsValue = needsValue || !!def.checks?.length;\n    let typeAccessor;\n    switch (type) {\n        case \"string\":\n            typeAccessor = generateStringCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"number\":\n            typeAccessor = generateNumberCheck(doc, schema, accessor);\n            break;\n        case \"boolean\":\n            typeAccessor = generateBooleanCheck(doc, accessor);\n            break;\n        case \"bigint\":\n            typeAccessor = generateBigIntCheck(doc, schema, accessor);\n            break;\n        case \"symbol\":\n            typeAccessor = generateSymbolCheck(doc, accessor);\n            break;\n        case \"undefined\":\n            typeAccessor = generateUndefinedCheck(doc, accessor);\n            break;\n        case \"null\":\n            typeAccessor = generateNullCheck(doc, accessor);\n            break;\n        case \"any\":\n        case \"unknown\":\n            // No check needed - pass through\n            typeAccessor = accessor;\n            break;\n        case \"never\":\n            doc.write(\"return INVALID;\");\n            typeAccessor = accessor;\n            break;\n        case \"void\":\n            typeAccessor = generateVoidCheck(doc, accessor);\n            break;\n        case \"nan\":\n            typeAccessor = generateNaNCheck(doc, accessor);\n            break;\n        case \"date\":\n            typeAccessor = generateDateCheck(doc, accessor);\n            break;\n        case \"object\":\n            typeAccessor = generateObjectCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"optional\":\n            typeAccessor = generateOptionalCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"nullable\":\n            typeAccessor = generateNullableCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"array\":\n            typeAccessor = generateArrayCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"literal\":\n            typeAccessor = generateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"enum\":\n            typeAccessor = generateEnumCheck(doc, ctx, schema, accessor);\n            break;\n        case \"readonly\": {\n            const innerOut = generateWrapperCheck(doc, ctx, schema, accessor);\n            // Runtime freezes the parsed value (schemas.ts handleReadonlyResult).\n            const frozenVar = newVar(ctx);\n            doc.write(`const ${frozenVar} = Object.freeze(${innerOut});`);\n            typeAccessor = frozenVar;\n            break;\n        }\n        case \"success\":\n            // Runtime output is `issues.length === 0`. The fast path only reaches\n            // here when the inner check passed (failure returns INVALID and the\n            // runtime fallback reproduces the inner issues), so the output is\n            // always `true`.\n            generateWrapperCheck(doc, ctx, schema, accessor);\n            typeAccessor = \"true\";\n            break;\n        case \"default\":\n        case \"prefault\":\n            typeAccessor = generateDefaultCheck(doc, ctx, schema, accessor);\n            break;\n        case \"nonoptional\":\n            typeAccessor = generateNonOptionalCheck(doc, ctx, schema, accessor);\n            break;\n        case \"tuple\":\n            typeAccessor = generateTupleCheck(doc, ctx, schema, accessor);\n            break;\n        case \"union\":\n            typeAccessor = generateUnionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"intersection\":\n            typeAccessor = generateIntersectionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"record\":\n            typeAccessor = generateRecordCheck(doc, ctx, schema, accessor);\n            break;\n        case \"map\":\n            typeAccessor = generateMapCheck(doc, ctx, schema, accessor);\n            break;\n        case \"set\":\n            typeAccessor = generateSetCheck(doc, ctx, schema, accessor);\n            break;\n        case \"file\":\n            typeAccessor = generateFileCheck(doc, accessor);\n            break;\n        case \"template_literal\":\n            typeAccessor = generateTemplateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"lazy\":\n            typeAccessor = generateLazyCheck(doc, ctx, schema, accessor);\n            break;\n        case \"pipe\":\n            typeAccessor = generatePipeCheck(doc, ctx, schema, accessor);\n            break;\n        case \"custom\":\n            typeAccessor = generateCustomCheck(doc, ctx, schema, accessor);\n            break;\n        case \"transform\":\n            typeAccessor = generateTransformCheck(doc, ctx, schema, accessor);\n            break;\n        case \"catch\":\n            typeAccessor = generateCatchCheck(doc, ctx, schema, accessor);\n            break;\n        default: {\n            void type;\n            throw new ZodCompileUnsupportedError(`schema type ${type}`);\n        }\n    }\n    // a node that built nothing has no checks to run: not building requires an empty check list\n    if (typeAccessor === null)\n        return null;\n    // Generate checks after the type-specific validation (may transform value)\n    return generateChecks(doc, ctx, schema, typeAccessor);\n}", True, True, value_49, True)
                value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_52 = local_t2p_l195_c327a541d6_3
                value_53 = _Cell(value_52)
                value_54 = local_t2p_l196_c7afb23433_4
                value_55 = _Cell(value_54)
                value_56 = local_t2p_l197_205f8a75d2_5
                value_57 = _Cell(value_56)
                value_58 = local_t2p_l198_da5bf2b888_6
                value_59 = _Cell(value_58)
                value_60 = local_t2p_l201_6cec617665_18
                value_61 = _Cell(value_60)
                value_62 = _Vector([value_53, value_55, value_57, value_59, value_61], 5)
                local_t2p_l206_5d7f623191_62 = _Cell(value_62)
                value_64 = local_t2p_l206_5d7f623191_62
                value_65 = value_64
                value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_50, value_51, value_65, "generateCheck", True, True)
                raise _Return(value_66)
            except _Thrown as value_47:
                if value_47.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l207_f203ca8f52_66 = _Cell(value_47.value)
                    value_68 = local_t2p_l207_f203ca8f52_66._value if not local_t2p_l207_f203ca8f52_66._state else local_t2p_l207_f203ca8f52_66.get()
                    value_69 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb
                    value_69 = value_69._value if not value_69._state else value_69.get()
                    value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_69, "ZodCompileUnsupportedError", True)
                    value_71 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_68, value_70, True)
                    value_72 = value_71
                    value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_72,))
                    value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_73, True)
                    value_75 = not (value_74)
                    value_76 = value_75
                    value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_76,))
                    local_t2p_l208_22c452a454_77 = value_77
                    value_79 = local_t2p_l208_22c452a454_77
                    value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_79, True)
                    if value_80:
                        value_82 = local_t2p_l208_22c452a454_77
                        value_81 = value_82
                    else:
                        value_83 = local_t2p_l207_f203ca8f52_66._value if not local_t2p_l207_f203ca8f52_66._state else local_t2p_l207_f203ca8f52_66.get()
                        value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_83, "islandable", True)
                        value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_84, True)
                        value_86 = not (value_85)
                        value_87 = value_86
                        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_87,))
                        value_81 = value_88
                    value_89 = value_81
                    value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_89, True)
                    if value_90:
                        def value_91():
                            nonlocal local_t2p_l195_c327a541d6_3, local_t2p_l196_c7afb23433_4, local_t2p_l197_205f8a75d2_5, local_t2p_l198_da5bf2b888_6, local_t2p_l199_7c77063e68_7
                            value_92 = local_t2p_l207_f203ca8f52_66._value if not local_t2p_l207_f203ca8f52_66._state else local_t2p_l207_f203ca8f52_66.get()
                            raise _Thrown("_exception_e18b50ad06c684", value_92, True)
                        value_91()
                    else:
                        pass
                    value_93 = local_t2p_l195_c327a541d6_3
                    value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_93, "content", True)
                    local_t2p_l209_724b6680cc_94 = value_94
                    value_96 = "length"
                    value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
                    local_t2p_l210_0f00f135c2_97 = value_97
                    def value_99():
                        nonlocal local_t2p_l195_c327a541d6_3, local_t2p_l196_c7afb23433_4, local_t2p_l197_205f8a75d2_5, local_t2p_l198_da5bf2b888_6, local_t2p_l199_7c77063e68_7
                        value_100 = local_t2p_l202_29620d5fd4_20
                        value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_100, True)
                        local_t2p_l211_804722c2e7_101 = value_101
                        value_103 = local_t2p_l209_724b6680cc_94
                        value_104 = local_t2p_l210_0f00f135c2_97
                        value_105 = local_t2p_l211_804722c2e7_101
                        value_106 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_103, value_104, value_105, True, True)
                        value_107 = local_t2p_l211_804722c2e7_101
                        value_108 = value_107
                        return value_108
                    value_109 = value_99()
                    value_110 = value_109
                    value_111 = local_t2p_l196_c7afb23433_4
                    value_112 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_111, "constants", True)
                    value_113 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_112, "size", True)
                    value_114 = local_t2p_l203_4e0e49947a_22
                    value_115 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_114, True)
                    value_116 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_113, value_115, "Gt", True)
                    value_117 = value_116
                    value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_117,))
                    value_119 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_118, True)
                    if value_119:
                        def value_120():
                            nonlocal local_t2p_l195_c327a541d6_3, local_t2p_l196_c7afb23433_4, local_t2p_l197_205f8a75d2_5, local_t2p_l198_da5bf2b888_6, local_t2p_l199_7c77063e68_7
                            value_121 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "trailing", False, True)
                            local_t2p_l212_c44a312e45_121 = value_121
                            value_123 = local_t2p_l212_c44a312e45_121
                            value_124 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
                            local_t2p_l213_82c75efeee_124 = value_124
                            value_126 = local_t2p_l213_82c75efeee_124
                            value_127 = "from"
                            value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
                            value_129 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_126, value_128, True)
                            local_t2p_l214_0cab2ba1c0_129 = value_129
                            value_131 = local_t2p_l213_82c75efeee_124
                            value_132 = local_t2p_l214_0cab2ba1c0_129
                            value_133 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_131, value_132, True)
                            local_t2p_l215_d22d0faa12_133 = value_133
                            value_135 = local_t2p_l215_d22d0faa12_133
                            value_136 = local_t2p_l213_82c75efeee_124
                            value_137 = local_t2p_l214_0cab2ba1c0_129
                            value_138 = local_t2p_l196_c7afb23433_4
                            value_139 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_138, "constants", True)
                            local_t2p_l216_8c17a7d239_139 = value_139
                            value_141 = local_t2p_l216_8c17a7d239_139
                            value_142 = "keys"
                            value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_142,))
                            value_144 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_141, value_143, True)
                            local_t2p_l217_b4ca42f6f8_144 = value_144
                            value_146 = local_t2p_l216_8c17a7d239_139
                            value_147 = local_t2p_l217_b4ca42f6f8_144
                            value_148 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_146, value_147, True)
                            local_t2p_l218_d0778f7314_148 = value_148
                            value_150 = local_t2p_l218_d0778f7314_148
                            value_151 = local_t2p_l216_8c17a7d239_139
                            value_152 = local_t2p_l217_b4ca42f6f8_144
                            value_153 = _Vector([], 0)
                            local_t2p_l219_02df5149c4_153 = _Cell(value_153)
                            value_155 = local_t2p_l219_02df5149c4_153
                            value_156 = value_155
                            value_157 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_150, value_151, value_152, value_156, True)
                            value_158 = value_157
                            value_159 = _Cell(value_158)
                            value_160 = _Vector([value_159], 1)
                            local_t2p_l220_e44eb8cb0e_160 = _Cell(value_160)
                            value_162 = local_t2p_l220_e44eb8cb0e_160
                            value_163 = value_162
                            value_164 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_135, value_136, value_137, value_163, True)
                            value_165 = value_164
                            local_t2p_l221_d6c300ab65_165 = value_165
                            value_167 = local_t2p_l221_d6c300ab65_165
                            value_168 = "slice"
                            value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_168,))
                            value_170 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_167, value_169, True)
                            local_t2p_l222_6f0d581dde_170 = value_170
                            value_172 = local_t2p_l221_d6c300ab65_165
                            value_173 = local_t2p_l222_6f0d581dde_170
                            value_174 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_172, value_173, True)
                            local_t2p_l223_5ab93ccfa9_174 = value_174
                            value_176 = local_t2p_l223_5ab93ccfa9_174
                            value_177 = local_t2p_l221_d6c300ab65_165
                            value_178 = local_t2p_l222_6f0d581dde_170
                            value_179 = local_t2p_l203_4e0e49947a_22
                            value_180 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_179, True)
                            value_181 = _Cell(value_180)
                            value_182 = _Vector([value_181], 1)
                            local_t2p_l224_cf6aece5de_182 = _Cell(value_182)
                            value_184 = local_t2p_l224_cf6aece5de_182
                            value_185 = value_184
                            value_186 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_176, value_177, value_178, value_185, True)
                            value_187 = value_186
                            value_188 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_123, value_187, True)
                            value_189 = local_t2p_l212_c44a312e45_121
                            value_190 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_189, True)
                            value_191 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_190, True)
                            local_t2p_l225_a8efe57cb0_191 = value_191
                            value_193 = local_t2p_l225_a8efe57cb0_191
                            value_194 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_193, 0.0, True)
                            local_t2p_l226_6c9e9c148d_194 = value_194
                            value_196 = None
                            try:
                                try:
                                    while True:
                                        value_198 = local_t2p_l226_6c9e9c148d_194
                                        value_199 = value_198 >= 0.0
                                        value_200 = value_199
                                        if not value_200:
                                            break
                                        try:
                                            value_201 = local_t2p_l225_a8efe57cb0_191
                                            value_202 = local_t2p_l226_6c9e9c148d_194
                                            value_203 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_201, value_202, True)
                                            local_t2p_l227_2d4d13c241_203 = value_203
                                            def value_205():
                                                nonlocal local_t2p_l195_c327a541d6_3, local_t2p_l196_c7afb23433_4, local_t2p_l197_205f8a75d2_5, local_t2p_l198_da5bf2b888_6, local_t2p_l199_7c77063e68_7, local_t2p_l226_6c9e9c148d_194
                                                value_206 = local_t2p_l196_c7afb23433_4
                                                value_207 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_206, "constants", True)
                                                local_t2p_l228_6a7fb1bc94_207 = value_207
                                                value_209 = local_t2p_l228_6a7fb1bc94_207
                                                value_210 = "delete"
                                                value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_210,))
                                                value_212 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_209, value_211, True)
                                                local_t2p_l229_5aaa784563_212 = value_212
                                                value_214 = local_t2p_l228_6a7fb1bc94_207
                                                value_215 = local_t2p_l229_5aaa784563_212
                                                value_216 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_214, value_215, True)
                                                local_t2p_l230_8e22a7c75d_216 = value_216
                                                value_218 = local_t2p_l230_8e22a7c75d_216
                                                value_219 = local_t2p_l228_6a7fb1bc94_207
                                                value_220 = local_t2p_l229_5aaa784563_212
                                                value_221 = local_t2p_l227_2d4d13c241_203
                                                value_222 = _Cell(value_221)
                                                value_223 = _Vector([value_222], 1)
                                                local_t2p_l231_a364d5672e_223 = _Cell(value_223)
                                                value_225 = local_t2p_l231_a364d5672e_223
                                                value_226 = value_225
                                                value_227 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_218, value_219, value_220, value_226, True)
                                                value_228 = value_227
                                                return value_228
                                            value_229 = value_205()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            value_230 = local_t2p_l225_a8efe57cb0_191
                                            value_231 = local_t2p_l226_6c9e9c148d_194
                                            value_232 = value_231 + 1.0
                                            value_233 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_230, value_232, True)
                                            local_t2p_l226_6c9e9c148d_194 = value_233
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                                except _Thrown as value_197:
                                    if value_197.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l232_30d45adcf1_233 = _Cell(value_197.value)
                                        value_235 = None
                                        try:
                                            try:
                                                def value_237():
                                                    nonlocal local_t2p_l195_c327a541d6_3, local_t2p_l196_c7afb23433_4, local_t2p_l197_205f8a75d2_5, local_t2p_l198_da5bf2b888_6, local_t2p_l199_7c77063e68_7, local_t2p_l226_6c9e9c148d_194
                                                    value_238 = local_t2p_l225_a8efe57cb0_191
                                                    value_239 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_238, True)
                                                value_237()
                                            except _Thrown as value_236:
                                                if value_236.type_key == "_exception_e18b50ad06c684":
                                                    local_t2p_l233_e0ea624ee3_239 = _Cell(value_236.value)
                                                else:
                                                    raise
                                        except BaseException as value_236:
                                            value_235 = value_236
                                        if not isinstance(value_235, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_235):
                                                    pass
                                            except BaseException as value_236:
                                                value_235 = value_236
                                        if value_235 is not None:
                                            raise value_235
                                        value_241 = local_t2p_l232_30d45adcf1_233._value if not local_t2p_l232_30d45adcf1_233._state else local_t2p_l232_30d45adcf1_233.get()
                                        raise _Thrown("_exception_e18b50ad06c684", value_241, True)
                                    else:
                                        raise
                            except BaseException as value_197:
                                value_196 = value_197
                            if not isinstance(value_196, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_196):
                                        value_242 = local_t2p_l225_a8efe57cb0_191
                                        value_243 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_242, True)
                                except BaseException as value_197:
                                    value_196 = value_197
                            if value_196 is not None:
                                raise value_196
                        value_120()
                    else:
                        pass
                    value_244 = local_t2p_l196_c7afb23433_4
                    local_t2p_l234_99f8724dff_244 = value_244
                    value_246 = "constantCounter"
                    value_247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_246,))
                    local_t2p_l235_26c22d455c_247 = value_247
                    def value_249():
                        nonlocal local_t2p_l195_c327a541d6_3, local_t2p_l196_c7afb23433_4, local_t2p_l197_205f8a75d2_5, local_t2p_l198_da5bf2b888_6, local_t2p_l199_7c77063e68_7
                        value_250 = local_t2p_l204_5d2babe075_24
                        value_251 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_250, True)
                        local_t2p_l236_fe30b3e5b5_251 = value_251
                        value_253 = local_t2p_l234_99f8724dff_244
                        value_254 = local_t2p_l235_26c22d455c_247
                        value_255 = local_t2p_l236_fe30b3e5b5_251
                        value_256 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_253, value_254, value_255, True, True)
                        value_257 = local_t2p_l236_fe30b3e5b5_251
                        value_258 = value_257
                        return value_258
                    value_259 = value_249()
                    value_260 = value_259
                    value_261 = local_t2p_l196_c7afb23433_4
                    local_t2p_l237_c486ecb3d7_261 = value_261
                    value_263 = "varCounter"
                    value_264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_263,))
                    local_t2p_l238_82cc8a8f4f_264 = value_264
                    def value_266():
                        nonlocal local_t2p_l195_c327a541d6_3, local_t2p_l196_c7afb23433_4, local_t2p_l197_205f8a75d2_5, local_t2p_l198_da5bf2b888_6, local_t2p_l199_7c77063e68_7
                        value_267 = local_t2p_l205_1523613f66_26
                        value_268 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_267, True)
                        local_t2p_l239_4a1fc9c484_268 = value_268
                        value_270 = local_t2p_l237_c486ecb3d7_261
                        value_271 = local_t2p_l238_82cc8a8f4f_264
                        value_272 = local_t2p_l239_4a1fc9c484_268
                        value_273 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_270, value_271, value_272, True, True)
                        value_274 = local_t2p_l239_4a1fc9c484_268
                        value_275 = value_274
                        return value_275
                    value_276 = value_266()
                    value_277 = value_276
                    def value_278():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_f04bd33750(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_278()
                        return _Function(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_f04bd33750, invoke, clone, state._function_code(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_f04bd33750), (state, ))
                    value_279 = value_278()
                    value_280 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:12326", "emitRuntimeIsland", 4.0, "function emitRuntimeIsland(doc, ctx, schema, accessor) {\n    // an islanded child answers INVALID for an async run too, which the interpreter throws for\n    ctx.definite = false;\n    const schemaConst = addConstant(ctx, schema);\n    const runConst = addConstant(ctx, runtimeRun);\n    const outVar = newVar(ctx);\n    doc.write(`const ${outVar} = ${runConst}(${schemaConst}, ${accessor});`);\n    doc.write(`if (${outVar} === INVALID) return INVALID;`);\n    return outVar;\n}", True, True, value_279, True)
                    value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_282 = local_t2p_l195_c327a541d6_3
                    value_283 = _Cell(value_282)
                    value_284 = local_t2p_l196_c7afb23433_4
                    value_285 = _Cell(value_284)
                    value_286 = local_t2p_l197_205f8a75d2_5
                    value_287 = _Cell(value_286)
                    value_288 = local_t2p_l198_da5bf2b888_6
                    value_289 = _Cell(value_288)
                    value_290 = _Vector([value_283, value_285, value_287, value_289], 4)
                    local_t2p_l240_b2de68daa3_290 = _Cell(value_290)
                    value_292 = local_t2p_l240_b2de68daa3_290
                    value_293 = value_292
                    value_294 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_280, value_281, value_293, "emitRuntimeIsland", True, True)
                    raise _Return(value_294)
                else:
                    raise
        except BaseException as value_47:
            value_46 = value_47
        if not isinstance(value_46, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_46):
                    pass
            except BaseException as value_47:
                value_46 = value_47
        if value_46 is not None:
            raise value_46
        value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_295)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6d7d63488e = False
def fn____npm_cache_packages_e149b34141797f1bdf_6d7d63488e(state, local_t2p_l575_47f4bb310b_0, local_t2p_l576_40d0b7954d_1, local_t2p_l577_ad277bd12b_2, local_t2p_l578_3cf192e1e4_3, local_t2p_l579_5663c96628_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6d7d63488e"
    if not _by_value:
        local_t2p_l575_47f4bb310b_0 = local_t2p_l575_47f4bb310b_0._value if not local_t2p_l575_47f4bb310b_0._state else local_t2p_l575_47f4bb310b_0.get()
        local_t2p_l579_5663c96628_4 = local_t2p_l579_5663c96628_4._value if not local_t2p_l579_5663c96628_4._state else local_t2p_l579_5663c96628_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d7d63488e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d7d63488e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d7d63488e = True
    try:
        value_6 = local_t2p_l575_47f4bb310b_0
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "issues", True)
        local_t2p_l580_2e3b90f1e5_7 = value_7
        value_9 = local_t2p_l580_2e3b90f1e5_7
        value_10 = "push"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l581_a21ccbd132_12 = value_12
        value_14 = local_t2p_l580_2e3b90f1e5_7
        value_15 = local_t2p_l581_a21ccbd132_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l582_9d7e92cd4c_16 = value_16
        value_18 = local_t2p_l582_9d7e92cd4c_16
        value_19 = local_t2p_l580_2e3b90f1e5_7
        value_20 = local_t2p_l581_a21ccbd132_12
        value_21 = local_t2p_l579_5663c96628_4
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l583_86a49d153c_23 = _Cell(value_23)
        value_25 = local_t2p_l583_86a49d153c_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_26, True)
        value_28 = value_27
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_29
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_044e12bc71 = False
def fn____npm_cache_packages_e149b34141797f1bdf_044e12bc71(state, local_t2p_l892_9fa616feda_0, local_t2p_l893_e4f1de5e53_1, local_t2p_l894_2801a66eb1_2, local_t2p_l895_a5e669fba9_3, local_t2p_l896_cb333022e9_4, local_t2p_l897_3dd52b6d85_5, local_t2p_l898_3a443874b5_6, local_t2p_l899_4fde799f57_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_044e12bc71"
    if not _by_value:
        local_t2p_l895_a5e669fba9_3 = local_t2p_l895_a5e669fba9_3._value if not local_t2p_l895_a5e669fba9_3._state else local_t2p_l895_a5e669fba9_3.get()
        local_t2p_l896_cb333022e9_4 = local_t2p_l896_cb333022e9_4._value if not local_t2p_l896_cb333022e9_4._state else local_t2p_l896_cb333022e9_4.get()
        local_t2p_l897_3dd52b6d85_5 = local_t2p_l897_3dd52b6d85_5._value if not local_t2p_l897_3dd52b6d85_5._state else local_t2p_l897_3dd52b6d85_5.get()
        local_t2p_l898_3a443874b5_6 = local_t2p_l898_3a443874b5_6._value if not local_t2p_l898_3a443874b5_6._state else local_t2p_l898_3a443874b5_6.get()
        local_t2p_l899_4fde799f57_7 = local_t2p_l899_4fde799f57_7._value if not local_t2p_l899_4fde799f57_7._state else local_t2p_l899_4fde799f57_7.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_044e12bc71, unit_444b26dc5b65, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_044e12bc71:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_b as unit_444b26dc5b65
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_044e12bc71 = True
    try:
        value_9 = local_t2p_l899_4fde799f57_7
        local_t2p_l900_89fe1ccc52_9 = value_9
        value_11 = local_t2p_l900_89fe1ccc52_9
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = _storage._equal_e18b50ad06c684(value_11, value_12)
        if value_13:
            value_15 = True
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
            value_14 = value_16
        else:
            value_17 = local_t2p_l900_89fe1ccc52_9
            value_14 = value_17
        value_18 = value_14
        local_t2p_l901_5009d65922_18 = value_18
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l902_a41dcfb6d4_20 = value_20
        value_22 = local_t2p_l895_a5e669fba9_3
        local_t2p_l903_d57d2019b6_22 = value_22
        value_24 = local_t2p_l903_d57d2019b6_22
        value_25 = "write"
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
        value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_24, value_26, True)
        local_t2p_l904_e7b9d7ae21_27 = value_27
        value_29 = local_t2p_l903_d57d2019b6_22
        value_30 = local_t2p_l904_e7b9d7ae21_27
        value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_29, value_30, True)
        local_t2p_l905_9650a0a178_31 = value_31
        value_33 = local_t2p_l905_9650a0a178_31
        value_34 = local_t2p_l903_d57d2019b6_22
        value_35 = local_t2p_l904_e7b9d7ae21_27
        value_36 = "if (typeof "
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
        value_38 = local_t2p_l898_3a443874b5_6
        value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_38, True)
        value_40 = " !== \"string\") return INVALID;"
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
        value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_39, value_41, True)
        value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_37, value_42, True)
        value_44 = _Cell(value_43)
        value_45 = _Vector([value_44], 1)
        local_t2p_l906_90092b2cc7_45 = _Cell(value_45)
        value_47 = local_t2p_l906_90092b2cc7_45
        value_48 = value_47
        value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_33, value_34, value_35, value_48, True)
        value_50 = value_49
        value_51 = local_t2p_l902_a41dcfb6d4_20
        value_52 = local_t2p_l897_3dd52b6d85_5
        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_52, "_zod", True)
        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_53, "def", True)
        value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_51, value_54, True)
        value_56 = local_t2p_l902_a41dcfb6d4_20
        value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56, True)
        value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_57, "format", True)
        value_59 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_60 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_58, value_59, True)
        value_61 = value_60
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_61,))
        value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_62, True)
        if value_63:
            value_64 = local_t2p_l898_3a443874b5_6
            return value_64
        else:
            pass
        def value_65():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_7089797e74(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_65()
            return _Function(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_7089797e74, invoke, clone, state._function_code(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_7089797e74), (state, ))
        value_66 = value_65()
        value_67 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:28545", "generateStringFormatCheck", 4.0, "function generateStringFormatCheck(doc, ctx, def, accessor, needsValue = true) {\n    // Some string formats do runtime validation beyond their advertised pattern. For cheap pure utility checks, hoist the runtime function and call it so the fast path stays correct without cloning the utility logic into codegen.\n    const fmt = def.format;\n    if (fmt === \"base64\") {\n        const validator = addConstant(ctx, isValidBase64);\n        doc.write(`if (!${validator}(${accessor})) return INVALID;`);\n        return accessor;\n    }\n    if (fmt === \"base64url\") {\n        const validator = addConstant(ctx, isValidBase64URL);\n        doc.write(`if (!${validator}(${accessor})) return INVALID;`);\n        return accessor;\n    }\n    if (fmt === \"jwt\") {\n        const validator = addConstant(ctx, isValidJWT);\n        const alg = addConstant(ctx, def.alg ?? null);\n        doc.write(`if (!${validator}(${accessor}, ${alg})) return INVALID;`);\n        return accessor;\n    }\n    if (fmt === \"ipv6\") {\n        const validator = addConstant(ctx, isValidIPv6);\n        doc.write(`if (!${validator}(${accessor})) return INVALID;`);\n        return accessor;\n    }\n    if (fmt === \"cidrv6\") {\n        const validator = addConstant(ctx, isValidCIDRv6);\n        doc.write(`if (!${validator}(${accessor})) return INVALID;`);\n        return accessor;\n    }\n    if (fmt === \"credit_card\") {\n        const validator = addConstant(ctx, isValidCreditCard);\n        doc.write(`if (!${validator}(${accessor})) return INVALID;`);\n        return accessor;\n    }\n    if (fmt === \"iban\") {\n        const validator = addConstant(ctx, isValidIBAN);\n        doc.write(`if (!${validator}(${accessor})) return INVALID;`);\n        return accessor;\n    }\n    const formatDef = def;\n    if (fmt === \"url\" ||\n        fmt === \"httpurl\" ||\n        formatDef.normalize ||\n        formatDef.hostname !== undefined ||\n        formatDef.protocol !== undefined) {\n        // Same three predicates the runtime calls, in the same order, so there is no second URL implementation to drift. Which options exist is known now, so the calls the runtime makes conditionally are emitted conditionally instead.\n        const parseConst = addConstant(ctx, validateURL);\n        const defConst = addConstant(ctx, def);\n        const trimVar = newVar(ctx);\n        const urlVar = newVar(ctx);\n        doc.write(`const ${trimVar} = ${accessor}.trim();`);\n        doc.write(`const ${urlVar} = ${parseConst}(${trimVar}, ${defConst});`);\n        doc.write(`if (typeof ${urlVar} === \"number\") return INVALID;`);\n        if (formatDef.hostname !== undefined) {\n            const hostnameConst = addConstant(ctx, urlHostnameOk);\n            doc.write(`if (!${hostnameConst}(${urlVar}, ${defConst}.hostname)) return INVALID;`);\n        }\n        if (formatDef.protocol !== undefined) {\n            const protocolConst = addConstant(ctx, urlProtocolOk);\n            doc.write(`if (!${protocolConst}(${urlVar}, ${defConst}.protocol)) return INVALID;`);\n        }\n        if (!needsValue)\n            return null;\n        const outputVar = newVar(ctx);\n        const outputExpr = formatDef.normalize ? `${urlVar}.href` : `${addConstant(ctx, stripTabAndNewline)}(${trimVar})`;\n        doc.write(`const ${outputVar} = ${outputExpr};`);\n        return outputVar;\n    }\n    // A custom string format carries the predicate the runtime actually calls. Hoist and call it instead of testing `def.pattern`: the two only coincide when the format was built from a RegExp, and relying on that coupling is how supplemental validation gets dropped.\n    const customFn = def.fn;\n    if (customFn) {\n        if (isAsyncFunction(customFn))\n            throw new ZodCompileUnsupportedError(`async string format ${fmt}`);\n        const fnConst = addConstant(ctx, customFn);\n        doc.write(`if (!${fnConst}(${accessor})) return INVALID;`);\n        return accessor;\n    }\n    // Formats whose `pattern` IS the whole check. An allowlist rather than `if (def.pattern)`, because credit_card, base64 and ipv6 carry a shape-only pattern and validate the rest separately.\n    if (PATTERN_IS_COMPLETE.has(fmt) && def.pattern) {\n        const patternConst = addConstant(ctx, def.pattern);\n        doc.write(`${patternConst}.lastIndex = 0;`);\n        doc.write(`if (!${patternConst}.test(${accessor})) return INVALID;`);\n        return accessor;\n    }\n    const format = def.format;\n    switch (format) {\n        case \"regex\":\n            // A regex check with a pattern returned above. Reaching here means there is no pattern to test, and accepting unconditionally would pass every input, so hand the schema back to the runtime.\n            throw new ZodCompileUnsupportedError(\"regex format without a pattern\");\n        case \"lowercase\":\n            doc.write(`if (${accessor} !== ${accessor}.toLowerCase()) return INVALID;`);\n            break;\n        case \"uppercase\":\n            doc.write(`if (${accessor} !== ${accessor}.toUpperCase()) return INVALID;`);\n            break;\n        case \"includes\":\n            doc.write(`if (!${accessor}.includes(${util.esc(def.includes)})) return INVALID;`);\n            break;\n        case \"starts_with\": {\n            const prefix = def.prefix;\n            doc.write(`if (${accessor}.slice(0, ${prefix.length}) !== ${util.esc(prefix)}) return INVALID;`);\n            break;\n        }\n        case \"ends_with\": {\n            const suffix = def.suffix;\n            doc.write(`if (${accessor}.slice(-${suffix.length}) !== ${util.esc(suffix)}) return INVALID;`);\n            break;\n        }\n        default: {\n            void format;\n            throw new ZodCompileUnsupportedError(`string format ${format}`);\n        }\n    }\n    return accessor;\n}", True, True, value_66, True)
        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_69 = local_t2p_l895_a5e669fba9_3
        value_70 = _Cell(value_69)
        value_71 = local_t2p_l896_cb333022e9_4
        value_72 = _Cell(value_71)
        value_73 = local_t2p_l902_a41dcfb6d4_20
        value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73, True)
        value_75 = _Cell(value_74)
        value_76 = local_t2p_l898_3a443874b5_6
        value_77 = _Cell(value_76)
        value_78 = local_t2p_l901_5009d65922_18
        value_79 = _Cell(value_78)
        value_80 = _Vector([value_70, value_72, value_75, value_77, value_79], 5)
        local_t2p_l907_a3437a993c_80 = _Cell(value_80)
        value_82 = local_t2p_l907_a3437a993c_80
        value_83 = value_82
        value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_67, value_68, value_83, "generateStringFormatCheck", True, True)
        return value_84
        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_85
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2a94e47f3a = False
def fn____npm_cache_packages_e149b34141797f1bdf_2a94e47f3a(state, local_t2p_l1288_bb17b16ab2_0, local_t2p_l1289_4acf7b4858_1, local_t2p_l1290_1f4f246d68_2, local_t2p_l1291_6c83bfb5c3_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2a94e47f3a"
    if not _by_value:
        local_t2p_l1291_6c83bfb5c3_3 = local_t2p_l1291_6c83bfb5c3_3._value if not local_t2p_l1291_6c83bfb5c3_3._state else local_t2p_l1291_6c83bfb5c3_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2a94e47f3a, unit_3096248fcb8f, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2a94e47f3a:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_5 as unit_3096248fcb8f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2a94e47f3a = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l1292_b7f473c893_5 = value_5
        value_7 = local_t2p_l1291_6c83bfb5c3_3
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "_zod", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "def", True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "coerce", True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_10, True)
        if value_11:
            value_12 = True
            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
            raise _Return(value_13)
        else:
            pass
        value_14 = local_t2p_l1292_b7f473c893_5
        value_15 = local_t2p_l1291_6c83bfb5c3_3
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "_zod", True)
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "def", True)
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_17, True)
        value_19 = local_t2p_l1292_b7f473c893_5
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_19, True)
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "type", True)
        local_t2p_l1293_d1227a5353_21 = value_21
        local_t2p_l1294_54ab7f0ac5_22 = 38
        value_24 = None
        try:
            try:
                value_26 = local_t2p_l1294_54ab7f0ac5_22
                value_27 = value_26 == 38
                value_28 = value_27
                if value_27:
                    value_29 = local_t2p_l1293_d1227a5353_21
                    value_30 = "any"
                    value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                    value_32 = _storage._equal_e18b50ad06c684(value_29, value_31)
                    value_28 = value_32
                if value_28:
                    def value_33():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 0
                    value_33()
                else:
                    pass
                value_34 = local_t2p_l1294_54ab7f0ac5_22
                value_35 = value_34 == 38
                value_36 = value_35
                if value_35:
                    value_37 = local_t2p_l1293_d1227a5353_21
                    value_38 = "unknown"
                    value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
                    value_40 = _storage._equal_e18b50ad06c684(value_37, value_39)
                    value_36 = value_40
                if value_36:
                    def value_41():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 1
                    value_41()
                else:
                    pass
                value_42 = local_t2p_l1294_54ab7f0ac5_22
                value_43 = value_42 == 38
                value_44 = value_43
                if value_43:
                    value_45 = local_t2p_l1293_d1227a5353_21
                    value_46 = "undefined"
                    value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                    value_48 = _storage._equal_e18b50ad06c684(value_45, value_47)
                    value_44 = value_48
                if value_44:
                    def value_49():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 2
                    value_49()
                else:
                    pass
                value_50 = local_t2p_l1294_54ab7f0ac5_22
                value_51 = value_50 == 38
                value_52 = value_51
                if value_51:
                    value_53 = local_t2p_l1293_d1227a5353_21
                    value_54 = "void"
                    value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
                    value_56 = _storage._equal_e18b50ad06c684(value_53, value_55)
                    value_52 = value_56
                if value_52:
                    def value_57():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 3
                    value_57()
                else:
                    pass
                value_58 = local_t2p_l1294_54ab7f0ac5_22
                value_59 = value_58 == 38
                value_60 = value_59
                if value_59:
                    value_61 = local_t2p_l1293_d1227a5353_21
                    value_62 = "default"
                    value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
                    value_64 = _storage._equal_e18b50ad06c684(value_61, value_63)
                    value_60 = value_64
                if value_60:
                    def value_65():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 4
                    value_65()
                else:
                    pass
                value_66 = local_t2p_l1294_54ab7f0ac5_22
                value_67 = value_66 == 38
                value_68 = value_67
                if value_67:
                    value_69 = local_t2p_l1293_d1227a5353_21
                    value_70 = "prefault"
                    value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
                    value_72 = _storage._equal_e18b50ad06c684(value_69, value_71)
                    value_68 = value_72
                if value_68:
                    def value_73():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 5
                    value_73()
                else:
                    pass
                value_74 = local_t2p_l1294_54ab7f0ac5_22
                value_75 = value_74 == 38
                value_76 = value_75
                if value_75:
                    value_77 = local_t2p_l1293_d1227a5353_21
                    value_78 = "transform"
                    value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
                    value_80 = _storage._equal_e18b50ad06c684(value_77, value_79)
                    value_76 = value_80
                if value_76:
                    def value_81():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 6
                    value_81()
                else:
                    pass
                value_82 = local_t2p_l1294_54ab7f0ac5_22
                value_83 = value_82 == 38
                value_84 = value_83
                if value_83:
                    value_85 = local_t2p_l1293_d1227a5353_21
                    value_86 = "custom"
                    value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                    value_88 = _storage._equal_e18b50ad06c684(value_85, value_87)
                    value_84 = value_88
                if value_84:
                    def value_89():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 7
                    value_89()
                else:
                    pass
                value_90 = local_t2p_l1294_54ab7f0ac5_22
                value_91 = value_90 == 38
                value_92 = value_91
                if value_91:
                    value_93 = local_t2p_l1293_d1227a5353_21
                    value_94 = "lazy"
                    value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
                    value_96 = _storage._equal_e18b50ad06c684(value_93, value_95)
                    value_92 = value_96
                if value_92:
                    def value_97():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 8
                    value_97()
                else:
                    pass
                value_98 = local_t2p_l1294_54ab7f0ac5_22
                value_99 = value_98 == 38
                value_100 = value_99
                if value_99:
                    value_101 = local_t2p_l1293_d1227a5353_21
                    value_102 = "string"
                    value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
                    value_104 = _storage._equal_e18b50ad06c684(value_101, value_103)
                    value_100 = value_104
                if value_100:
                    def value_105():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 9
                    value_105()
                else:
                    pass
                value_106 = local_t2p_l1294_54ab7f0ac5_22
                value_107 = value_106 == 38
                value_108 = value_107
                if value_107:
                    value_109 = local_t2p_l1293_d1227a5353_21
                    value_110 = "number"
                    value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
                    value_112 = _storage._equal_e18b50ad06c684(value_109, value_111)
                    value_108 = value_112
                if value_108:
                    def value_113():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 10
                    value_113()
                else:
                    pass
                value_114 = local_t2p_l1294_54ab7f0ac5_22
                value_115 = value_114 == 38
                value_116 = value_115
                if value_115:
                    value_117 = local_t2p_l1293_d1227a5353_21
                    value_118 = "boolean"
                    value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
                    value_120 = _storage._equal_e18b50ad06c684(value_117, value_119)
                    value_116 = value_120
                if value_116:
                    def value_121():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 11
                    value_121()
                else:
                    pass
                value_122 = local_t2p_l1294_54ab7f0ac5_22
                value_123 = value_122 == 38
                value_124 = value_123
                if value_123:
                    value_125 = local_t2p_l1293_d1227a5353_21
                    value_126 = "bigint"
                    value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_126,))
                    value_128 = _storage._equal_e18b50ad06c684(value_125, value_127)
                    value_124 = value_128
                if value_124:
                    def value_129():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 12
                    value_129()
                else:
                    pass
                value_130 = local_t2p_l1294_54ab7f0ac5_22
                value_131 = value_130 == 38
                value_132 = value_131
                if value_131:
                    value_133 = local_t2p_l1293_d1227a5353_21
                    value_134 = "symbol"
                    value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_134,))
                    value_136 = _storage._equal_e18b50ad06c684(value_133, value_135)
                    value_132 = value_136
                if value_132:
                    def value_137():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 13
                    value_137()
                else:
                    pass
                value_138 = local_t2p_l1294_54ab7f0ac5_22
                value_139 = value_138 == 38
                value_140 = value_139
                if value_139:
                    value_141 = local_t2p_l1293_d1227a5353_21
                    value_142 = "null"
                    value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_142,))
                    value_144 = _storage._equal_e18b50ad06c684(value_141, value_143)
                    value_140 = value_144
                if value_140:
                    def value_145():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 14
                    value_145()
                else:
                    pass
                value_146 = local_t2p_l1294_54ab7f0ac5_22
                value_147 = value_146 == 38
                value_148 = value_147
                if value_147:
                    value_149 = local_t2p_l1293_d1227a5353_21
                    value_150 = "never"
                    value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_150,))
                    value_152 = _storage._equal_e18b50ad06c684(value_149, value_151)
                    value_148 = value_152
                if value_148:
                    def value_153():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 15
                    value_153()
                else:
                    pass
                value_154 = local_t2p_l1294_54ab7f0ac5_22
                value_155 = value_154 == 38
                value_156 = value_155
                if value_155:
                    value_157 = local_t2p_l1293_d1227a5353_21
                    value_158 = "nan"
                    value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_158,))
                    value_160 = _storage._equal_e18b50ad06c684(value_157, value_159)
                    value_156 = value_160
                if value_156:
                    def value_161():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 16
                    value_161()
                else:
                    pass
                value_162 = local_t2p_l1294_54ab7f0ac5_22
                value_163 = value_162 == 38
                value_164 = value_163
                if value_163:
                    value_165 = local_t2p_l1293_d1227a5353_21
                    value_166 = "date"
                    value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_166,))
                    value_168 = _storage._equal_e18b50ad06c684(value_165, value_167)
                    value_164 = value_168
                if value_164:
                    def value_169():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 17
                    value_169()
                else:
                    pass
                value_170 = local_t2p_l1294_54ab7f0ac5_22
                value_171 = value_170 == 38
                value_172 = value_171
                if value_171:
                    value_173 = local_t2p_l1293_d1227a5353_21
                    value_174 = "object"
                    value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
                    value_176 = _storage._equal_e18b50ad06c684(value_173, value_175)
                    value_172 = value_176
                if value_172:
                    def value_177():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 18
                    value_177()
                else:
                    pass
                value_178 = local_t2p_l1294_54ab7f0ac5_22
                value_179 = value_178 == 38
                value_180 = value_179
                if value_179:
                    value_181 = local_t2p_l1293_d1227a5353_21
                    value_182 = "array"
                    value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_182,))
                    value_184 = _storage._equal_e18b50ad06c684(value_181, value_183)
                    value_180 = value_184
                if value_180:
                    def value_185():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 19
                    value_185()
                else:
                    pass
                value_186 = local_t2p_l1294_54ab7f0ac5_22
                value_187 = value_186 == 38
                value_188 = value_187
                if value_187:
                    value_189 = local_t2p_l1293_d1227a5353_21
                    value_190 = "tuple"
                    value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_190,))
                    value_192 = _storage._equal_e18b50ad06c684(value_189, value_191)
                    value_188 = value_192
                if value_188:
                    def value_193():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 20
                    value_193()
                else:
                    pass
                value_194 = local_t2p_l1294_54ab7f0ac5_22
                value_195 = value_194 == 38
                value_196 = value_195
                if value_195:
                    value_197 = local_t2p_l1293_d1227a5353_21
                    value_198 = "record"
                    value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_198,))
                    value_200 = _storage._equal_e18b50ad06c684(value_197, value_199)
                    value_196 = value_200
                if value_196:
                    def value_201():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 21
                    value_201()
                else:
                    pass
                value_202 = local_t2p_l1294_54ab7f0ac5_22
                value_203 = value_202 == 38
                value_204 = value_203
                if value_203:
                    value_205 = local_t2p_l1293_d1227a5353_21
                    value_206 = "map"
                    value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_206,))
                    value_208 = _storage._equal_e18b50ad06c684(value_205, value_207)
                    value_204 = value_208
                if value_204:
                    def value_209():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 22
                    value_209()
                else:
                    pass
                value_210 = local_t2p_l1294_54ab7f0ac5_22
                value_211 = value_210 == 38
                value_212 = value_211
                if value_211:
                    value_213 = local_t2p_l1293_d1227a5353_21
                    value_214 = "set"
                    value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_214,))
                    value_216 = _storage._equal_e18b50ad06c684(value_213, value_215)
                    value_212 = value_216
                if value_212:
                    def value_217():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 23
                    value_217()
                else:
                    pass
                value_218 = local_t2p_l1294_54ab7f0ac5_22
                value_219 = value_218 == 38
                value_220 = value_219
                if value_219:
                    value_221 = local_t2p_l1293_d1227a5353_21
                    value_222 = "file"
                    value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_222,))
                    value_224 = _storage._equal_e18b50ad06c684(value_221, value_223)
                    value_220 = value_224
                if value_220:
                    def value_225():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 24
                    value_225()
                else:
                    pass
                value_226 = local_t2p_l1294_54ab7f0ac5_22
                value_227 = value_226 == 38
                value_228 = value_227
                if value_227:
                    value_229 = local_t2p_l1293_d1227a5353_21
                    value_230 = "template_literal"
                    value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_230,))
                    value_232 = _storage._equal_e18b50ad06c684(value_229, value_231)
                    value_228 = value_232
                if value_228:
                    def value_233():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 25
                    value_233()
                else:
                    pass
                value_234 = local_t2p_l1294_54ab7f0ac5_22
                value_235 = value_234 == 38
                value_236 = value_235
                if value_235:
                    value_237 = local_t2p_l1293_d1227a5353_21
                    value_238 = "nonoptional"
                    value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_238,))
                    value_240 = _storage._equal_e18b50ad06c684(value_237, value_239)
                    value_236 = value_240
                if value_236:
                    def value_241():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 26
                    value_241()
                else:
                    pass
                value_242 = local_t2p_l1294_54ab7f0ac5_22
                value_243 = value_242 == 38
                value_244 = value_243
                if value_243:
                    value_245 = local_t2p_l1293_d1227a5353_21
                    value_246 = "literal"
                    value_247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_246,))
                    value_248 = _storage._equal_e18b50ad06c684(value_245, value_247)
                    value_244 = value_248
                if value_244:
                    def value_249():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 27
                    value_249()
                else:
                    pass
                value_250 = local_t2p_l1294_54ab7f0ac5_22
                value_251 = value_250 == 38
                value_252 = value_251
                if value_251:
                    value_253 = local_t2p_l1293_d1227a5353_21
                    value_254 = "enum"
                    value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_254,))
                    value_256 = _storage._equal_e18b50ad06c684(value_253, value_255)
                    value_252 = value_256
                if value_252:
                    def value_257():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 28
                    value_257()
                else:
                    pass
                value_258 = local_t2p_l1294_54ab7f0ac5_22
                value_259 = value_258 == 38
                value_260 = value_259
                if value_259:
                    value_261 = local_t2p_l1293_d1227a5353_21
                    value_262 = "optional"
                    value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_262,))
                    value_264 = _storage._equal_e18b50ad06c684(value_261, value_263)
                    value_260 = value_264
                if value_260:
                    def value_265():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 29
                    value_265()
                else:
                    pass
                value_266 = local_t2p_l1294_54ab7f0ac5_22
                value_267 = value_266 == 38
                value_268 = value_267
                if value_267:
                    value_269 = local_t2p_l1293_d1227a5353_21
                    value_270 = "nullable"
                    value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_270,))
                    value_272 = _storage._equal_e18b50ad06c684(value_269, value_271)
                    value_268 = value_272
                if value_268:
                    def value_273():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 30
                    value_273()
                else:
                    pass
                value_274 = local_t2p_l1294_54ab7f0ac5_22
                value_275 = value_274 == 38
                value_276 = value_275
                if value_275:
                    value_277 = local_t2p_l1293_d1227a5353_21
                    value_278 = "readonly"
                    value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_278,))
                    value_280 = _storage._equal_e18b50ad06c684(value_277, value_279)
                    value_276 = value_280
                if value_276:
                    def value_281():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 31
                    value_281()
                else:
                    pass
                value_282 = local_t2p_l1294_54ab7f0ac5_22
                value_283 = value_282 == 38
                value_284 = value_283
                if value_283:
                    value_285 = local_t2p_l1293_d1227a5353_21
                    value_286 = "success"
                    value_287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_286,))
                    value_288 = _storage._equal_e18b50ad06c684(value_285, value_287)
                    value_284 = value_288
                if value_284:
                    def value_289():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 32
                    value_289()
                else:
                    pass
                value_290 = local_t2p_l1294_54ab7f0ac5_22
                value_291 = value_290 == 38
                value_292 = value_291
                if value_291:
                    value_293 = local_t2p_l1293_d1227a5353_21
                    value_294 = "catch"
                    value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_294,))
                    value_296 = _storage._equal_e18b50ad06c684(value_293, value_295)
                    value_292 = value_296
                if value_292:
                    def value_297():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 33
                    value_297()
                else:
                    pass
                value_298 = local_t2p_l1294_54ab7f0ac5_22
                value_299 = value_298 == 38
                value_300 = value_299
                if value_299:
                    value_301 = local_t2p_l1293_d1227a5353_21
                    value_302 = "union"
                    value_303 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_302,))
                    value_304 = _storage._equal_e18b50ad06c684(value_301, value_303)
                    value_300 = value_304
                if value_300:
                    def value_305():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 34
                    value_305()
                else:
                    pass
                value_306 = local_t2p_l1294_54ab7f0ac5_22
                value_307 = value_306 == 38
                value_308 = value_307
                if value_307:
                    value_309 = local_t2p_l1293_d1227a5353_21
                    value_310 = "intersection"
                    value_311 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_310,))
                    value_312 = _storage._equal_e18b50ad06c684(value_309, value_311)
                    value_308 = value_312
                if value_308:
                    def value_313():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 35
                    value_313()
                else:
                    pass
                value_314 = local_t2p_l1294_54ab7f0ac5_22
                value_315 = value_314 == 38
                value_316 = value_315
                if value_315:
                    value_317 = local_t2p_l1293_d1227a5353_21
                    value_318 = "pipe"
                    value_319 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_318,))
                    value_320 = _storage._equal_e18b50ad06c684(value_317, value_319)
                    value_316 = value_320
                if value_316:
                    def value_321():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 36
                    value_321()
                else:
                    pass
                value_322 = local_t2p_l1294_54ab7f0ac5_22
                value_323 = value_322 == 38
                if value_323:
                    def value_324():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        local_t2p_l1294_54ab7f0ac5_22 = 37
                    value_324()
                else:
                    pass
                value_325 = local_t2p_l1294_54ab7f0ac5_22
                value_326 = value_325 <= 0
                if value_326:
                    pass
                else:
                    pass
                value_327 = local_t2p_l1294_54ab7f0ac5_22
                value_328 = value_327 <= 1
                if value_328:
                    pass
                else:
                    pass
                value_329 = local_t2p_l1294_54ab7f0ac5_22
                value_330 = value_329 <= 2
                if value_330:
                    pass
                else:
                    pass
                value_331 = local_t2p_l1294_54ab7f0ac5_22
                value_332 = value_331 <= 3
                if value_332:
                    pass
                else:
                    pass
                value_333 = local_t2p_l1294_54ab7f0ac5_22
                value_334 = value_333 <= 4
                if value_334:
                    pass
                else:
                    pass
                value_335 = local_t2p_l1294_54ab7f0ac5_22
                value_336 = value_335 <= 5
                if value_336:
                    pass
                else:
                    pass
                value_337 = local_t2p_l1294_54ab7f0ac5_22
                value_338 = value_337 <= 6
                if value_338:
                    pass
                else:
                    pass
                value_339 = local_t2p_l1294_54ab7f0ac5_22
                value_340 = value_339 <= 7
                if value_340:
                    pass
                else:
                    pass
                value_341 = local_t2p_l1294_54ab7f0ac5_22
                value_342 = value_341 <= 8
                if value_342:
                    def value_343():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        value_344 = True
                        value_345 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_344,))
                        raise _Return(value_345)
                    value_343()
                else:
                    pass
                value_346 = local_t2p_l1294_54ab7f0ac5_22
                value_347 = value_346 <= 9
                if value_347:
                    pass
                else:
                    pass
                value_348 = local_t2p_l1294_54ab7f0ac5_22
                value_349 = value_348 <= 10
                if value_349:
                    pass
                else:
                    pass
                value_350 = local_t2p_l1294_54ab7f0ac5_22
                value_351 = value_350 <= 11
                if value_351:
                    pass
                else:
                    pass
                value_352 = local_t2p_l1294_54ab7f0ac5_22
                value_353 = value_352 <= 12
                if value_353:
                    pass
                else:
                    pass
                value_354 = local_t2p_l1294_54ab7f0ac5_22
                value_355 = value_354 <= 13
                if value_355:
                    pass
                else:
                    pass
                value_356 = local_t2p_l1294_54ab7f0ac5_22
                value_357 = value_356 <= 14
                if value_357:
                    pass
                else:
                    pass
                value_358 = local_t2p_l1294_54ab7f0ac5_22
                value_359 = value_358 <= 15
                if value_359:
                    pass
                else:
                    pass
                value_360 = local_t2p_l1294_54ab7f0ac5_22
                value_361 = value_360 <= 16
                if value_361:
                    pass
                else:
                    pass
                value_362 = local_t2p_l1294_54ab7f0ac5_22
                value_363 = value_362 <= 17
                if value_363:
                    pass
                else:
                    pass
                value_364 = local_t2p_l1294_54ab7f0ac5_22
                value_365 = value_364 <= 18
                if value_365:
                    pass
                else:
                    pass
                value_366 = local_t2p_l1294_54ab7f0ac5_22
                value_367 = value_366 <= 19
                if value_367:
                    pass
                else:
                    pass
                value_368 = local_t2p_l1294_54ab7f0ac5_22
                value_369 = value_368 <= 20
                if value_369:
                    pass
                else:
                    pass
                value_370 = local_t2p_l1294_54ab7f0ac5_22
                value_371 = value_370 <= 21
                if value_371:
                    pass
                else:
                    pass
                value_372 = local_t2p_l1294_54ab7f0ac5_22
                value_373 = value_372 <= 22
                if value_373:
                    pass
                else:
                    pass
                value_374 = local_t2p_l1294_54ab7f0ac5_22
                value_375 = value_374 <= 23
                if value_375:
                    pass
                else:
                    pass
                value_376 = local_t2p_l1294_54ab7f0ac5_22
                value_377 = value_376 <= 24
                if value_377:
                    pass
                else:
                    pass
                value_378 = local_t2p_l1294_54ab7f0ac5_22
                value_379 = value_378 <= 25
                if value_379:
                    def value_380():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        value_381 = False
                        value_382 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_381,))
                        raise _Return(value_382)
                    value_380()
                else:
                    pass
                value_383 = local_t2p_l1294_54ab7f0ac5_22
                value_384 = value_383 <= 26
                if value_384:
                    def value_385():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        value_386 = local_t2p_l1292_b7f473c893_5
                        value_387 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_386, True)
                        value_388 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_387, "innerType", True)
                        value_389 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_388, True)
                        if value_389:
                            def value_391():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_391()
                                return _Function(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0, invoke, clone, state._function_code(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0), (state, ))
                            value_392 = value_391()
                            value_393 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:52342", "fastPathAcceptsAbsence", 1.0, "function fastPathAcceptsAbsence(schema) {\n    // An island is handed `input[key]` and cannot tell absent from explicitly undefined, so report absence-accepting and let the object emit the presence guard (#6405).\n    if (schema._zod.def.coerce)\n        return true;\n    const def = schema._zod.def;\n    switch (def.type) {\n        case \"any\":\n        case \"unknown\":\n        case \"undefined\":\n        case \"void\":\n        case \"default\":\n        case \"prefault\":\n        case \"transform\":\n        case \"custom\":\n        case \"lazy\":\n            return true;\n        case \"string\":\n        case \"number\":\n        case \"boolean\":\n        case \"bigint\":\n        case \"symbol\":\n        case \"null\":\n        case \"never\":\n        case \"nan\":\n        case \"date\":\n        case \"object\":\n        case \"array\":\n        case \"tuple\":\n        case \"record\":\n        case \"map\":\n        case \"set\":\n        case \"file\":\n        case \"template_literal\":\n            return false;\n        case \"nonoptional\":\n            // Normally rejects an absent key, but not when something inside supplies a value for it: `.default(v).optional().nonoptional()` accepts absence and yields v. Defer to the inner — over-reporting here only costs a presence check, and a fast path that wrongly rejects still falls back to the runtime.\n            return def.innerType ? fastPathAcceptsAbsence(def.innerType) : false;\n        case \"literal\":\n            return !!def.values?.includes(undefined);\n        case \"enum\":\n            return !!schema._zod.values?.has(undefined);\n        case \"optional\":\n        case \"nullable\":\n        case \"readonly\":\n        case \"success\":\n            return def.innerType ? fastPathAcceptsAbsence(def.innerType) : true;\n        case \"catch\":\n            // catch always produces a value (inner may fail → catchValue substitutes), so it accepts an absent key regardless of inner.\n            return true;\n        case \"union\":\n            return def.options ? def.options.some(fastPathAcceptsAbsence) : true;\n        case \"intersection\":\n            if (!def.left || !def.right)\n                return true;\n            return fastPathAcceptsAbsence(def.left) && fastPathAcceptsAbsence(def.right);\n        case \"pipe\":\n            return def.in ? fastPathAcceptsAbsence(def.in) : true;\n        default:\n            return true;\n    }\n}", True, True, value_392, True)
                            value_394 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_395 = local_t2p_l1292_b7f473c893_5
                            value_396 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_395, True)
                            value_397 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_396, "innerType", True)
                            value_398 = _Cell(value_397)
                            value_399 = _Vector([value_398], 1)
                            local_t2p_l1295_bfe53dcffb_399 = _Cell(value_399)
                            value_401 = local_t2p_l1295_bfe53dcffb_399
                            value_402 = value_401
                            value_403 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_393, value_394, value_402, "fastPathAcceptsAbsence", True, True)
                            value_390 = value_403
                        else:
                            value_404 = False
                            value_405 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_404,))
                            value_390 = value_405
                        raise _Return(value_390)
                    value_385()
                else:
                    pass
                value_406 = local_t2p_l1294_54ab7f0ac5_22
                value_407 = value_406 <= 27
                if value_407:
                    def value_408():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        value_409 = local_t2p_l1292_b7f473c893_5
                        value_410 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_409, True)
                        value_411 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_410, "values", True)
                        local_t2p_l1296_9c730cf0af_411 = value_411
                        value_413 = local_t2p_l1296_9c730cf0af_411
                        value_414 = value_413.tag
                        value_415 = value_414 == 0
                        value_416 = value_415
                        if not value_415:
                            value_417 = local_t2p_l1296_9c730cf0af_411
                            value_418 = value_417.tag
                            value_419 = value_418 == 1
                            value_416 = value_419
                        if value_416:
                            value_421 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_420 = value_421
                        else:
                            value_422 = local_t2p_l1296_9c730cf0af_411
                            local_t2p_l1297_92a6578337_422 = value_422
                            value_424 = local_t2p_l1297_92a6578337_422
                            value_425 = "includes"
                            value_426 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_425,))
                            value_427 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_424, value_426, True)
                            local_t2p_l1298_908198bfe8_427 = value_427
                            value_429 = local_t2p_l1297_92a6578337_422
                            value_430 = local_t2p_l1298_908198bfe8_427
                            value_431 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_429, value_430, True)
                            local_t2p_l1299_edf5fcfe9a_431 = value_431
                            value_433 = local_t2p_l1299_edf5fcfe9a_431
                            value_434 = local_t2p_l1297_92a6578337_422
                            value_435 = local_t2p_l1298_908198bfe8_427
                            value_436 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
                            value_437 = _Cell(value_436)
                            value_438 = _Vector([value_437], 1)
                            local_t2p_l1300_e1827f414e_438 = _Cell(value_438)
                            value_440 = local_t2p_l1300_e1827f414e_438
                            value_441 = value_440
                            value_442 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_433, value_434, value_435, value_441, True)
                            value_443 = value_442
                            value_420 = value_443
                        value_444 = value_420
                        value_445 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_444, True)
                        value_446 = not (value_445)
                        value_447 = value_446
                        value_448 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_447,))
                        value_449 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_448, True)
                        value_450 = not (value_449)
                        value_451 = value_450
                        value_452 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_451,))
                        raise _Return(value_452)
                    value_408()
                else:
                    pass
                value_453 = local_t2p_l1294_54ab7f0ac5_22
                value_454 = value_453 <= 28
                if value_454:
                    def value_455():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        value_456 = local_t2p_l1291_6c83bfb5c3_3
                        value_457 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_456, "_zod", True)
                        value_458 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_457, "values", True)
                        local_t2p_l1301_92099740ff_458 = value_458
                        value_460 = local_t2p_l1301_92099740ff_458
                        value_461 = value_460.tag
                        value_462 = value_461 == 0
                        value_463 = value_462
                        if not value_462:
                            value_464 = local_t2p_l1301_92099740ff_458
                            value_465 = value_464.tag
                            value_466 = value_465 == 1
                            value_463 = value_466
                        if value_463:
                            value_468 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_467 = value_468
                        else:
                            value_469 = local_t2p_l1301_92099740ff_458
                            local_t2p_l1302_fa0bc6be84_469 = value_469
                            value_471 = local_t2p_l1302_fa0bc6be84_469
                            value_472 = "has"
                            value_473 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_472,))
                            value_474 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_471, value_473, True)
                            local_t2p_l1303_885e366366_474 = value_474
                            value_476 = local_t2p_l1302_fa0bc6be84_469
                            value_477 = local_t2p_l1303_885e366366_474
                            value_478 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_476, value_477, True)
                            local_t2p_l1304_72c49bd72d_478 = value_478
                            value_480 = local_t2p_l1304_72c49bd72d_478
                            value_481 = local_t2p_l1302_fa0bc6be84_469
                            value_482 = local_t2p_l1303_885e366366_474
                            value_483 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
                            value_484 = _Cell(value_483)
                            value_485 = _Vector([value_484], 1)
                            local_t2p_l1305_e2e8581b30_485 = _Cell(value_485)
                            value_487 = local_t2p_l1305_e2e8581b30_485
                            value_488 = value_487
                            value_489 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_480, value_481, value_482, value_488, True)
                            value_490 = value_489
                            value_467 = value_490
                        value_491 = value_467
                        value_492 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_491, True)
                        value_493 = not (value_492)
                        value_494 = value_493
                        value_495 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_494,))
                        value_496 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_495, True)
                        value_497 = not (value_496)
                        value_498 = value_497
                        value_499 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_498,))
                        raise _Return(value_499)
                    value_455()
                else:
                    pass
                value_500 = local_t2p_l1294_54ab7f0ac5_22
                value_501 = value_500 <= 29
                if value_501:
                    pass
                else:
                    pass
                value_502 = local_t2p_l1294_54ab7f0ac5_22
                value_503 = value_502 <= 30
                if value_503:
                    pass
                else:
                    pass
                value_504 = local_t2p_l1294_54ab7f0ac5_22
                value_505 = value_504 <= 31
                if value_505:
                    pass
                else:
                    pass
                value_506 = local_t2p_l1294_54ab7f0ac5_22
                value_507 = value_506 <= 32
                if value_507:
                    def value_508():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        value_509 = local_t2p_l1292_b7f473c893_5
                        value_510 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_509, True)
                        value_511 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_510, "innerType", True)
                        value_512 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_511, True)
                        if value_512:
                            def value_514():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_514()
                                return _Function(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0, invoke, clone, state._function_code(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0), (state, ))
                            value_515 = value_514()
                            value_516 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:52342", "fastPathAcceptsAbsence", 1.0, "function fastPathAcceptsAbsence(schema) {\n    // An island is handed `input[key]` and cannot tell absent from explicitly undefined, so report absence-accepting and let the object emit the presence guard (#6405).\n    if (schema._zod.def.coerce)\n        return true;\n    const def = schema._zod.def;\n    switch (def.type) {\n        case \"any\":\n        case \"unknown\":\n        case \"undefined\":\n        case \"void\":\n        case \"default\":\n        case \"prefault\":\n        case \"transform\":\n        case \"custom\":\n        case \"lazy\":\n            return true;\n        case \"string\":\n        case \"number\":\n        case \"boolean\":\n        case \"bigint\":\n        case \"symbol\":\n        case \"null\":\n        case \"never\":\n        case \"nan\":\n        case \"date\":\n        case \"object\":\n        case \"array\":\n        case \"tuple\":\n        case \"record\":\n        case \"map\":\n        case \"set\":\n        case \"file\":\n        case \"template_literal\":\n            return false;\n        case \"nonoptional\":\n            // Normally rejects an absent key, but not when something inside supplies a value for it: `.default(v).optional().nonoptional()` accepts absence and yields v. Defer to the inner — over-reporting here only costs a presence check, and a fast path that wrongly rejects still falls back to the runtime.\n            return def.innerType ? fastPathAcceptsAbsence(def.innerType) : false;\n        case \"literal\":\n            return !!def.values?.includes(undefined);\n        case \"enum\":\n            return !!schema._zod.values?.has(undefined);\n        case \"optional\":\n        case \"nullable\":\n        case \"readonly\":\n        case \"success\":\n            return def.innerType ? fastPathAcceptsAbsence(def.innerType) : true;\n        case \"catch\":\n            // catch always produces a value (inner may fail → catchValue substitutes), so it accepts an absent key regardless of inner.\n            return true;\n        case \"union\":\n            return def.options ? def.options.some(fastPathAcceptsAbsence) : true;\n        case \"intersection\":\n            if (!def.left || !def.right)\n                return true;\n            return fastPathAcceptsAbsence(def.left) && fastPathAcceptsAbsence(def.right);\n        case \"pipe\":\n            return def.in ? fastPathAcceptsAbsence(def.in) : true;\n        default:\n            return true;\n    }\n}", True, True, value_515, True)
                            value_517 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_518 = local_t2p_l1292_b7f473c893_5
                            value_519 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_518, True)
                            value_520 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_519, "innerType", True)
                            value_521 = _Cell(value_520)
                            value_522 = _Vector([value_521], 1)
                            local_t2p_l1306_3a991e7162_522 = _Cell(value_522)
                            value_524 = local_t2p_l1306_3a991e7162_522
                            value_525 = value_524
                            value_526 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_516, value_517, value_525, "fastPathAcceptsAbsence", True, True)
                            value_513 = value_526
                        else:
                            value_527 = True
                            value_528 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_527,))
                            value_513 = value_528
                        raise _Return(value_513)
                    value_508()
                else:
                    pass
                value_529 = local_t2p_l1294_54ab7f0ac5_22
                value_530 = value_529 <= 33
                if value_530:
                    def value_531():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        value_532 = True
                        value_533 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_532,))
                        raise _Return(value_533)
                    value_531()
                else:
                    pass
                value_534 = local_t2p_l1294_54ab7f0ac5_22
                value_535 = value_534 <= 34
                if value_535:
                    def value_536():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        value_537 = local_t2p_l1292_b7f473c893_5
                        value_538 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_537, True)
                        value_539 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_538, "options", True)
                        value_540 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_539, True)
                        if value_540:
                            value_542 = local_t2p_l1292_b7f473c893_5
                            value_543 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_542, True)
                            value_544 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_543, "options", True)
                            local_t2p_l1307_19d812566a_544 = value_544
                            value_546 = local_t2p_l1307_19d812566a_544
                            value_547 = "some"
                            value_548 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_547,))
                            value_549 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_546, value_548, True)
                            local_t2p_l1308_189a6aafe6_549 = value_549
                            value_551 = local_t2p_l1307_19d812566a_544
                            value_552 = local_t2p_l1308_189a6aafe6_549
                            value_553 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_551, value_552, True)
                            local_t2p_l1309_270e541cf8_553 = value_553
                            value_555 = local_t2p_l1309_270e541cf8_553
                            value_556 = local_t2p_l1307_19d812566a_544
                            value_557 = local_t2p_l1308_189a6aafe6_549
                            def value_558():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_558()
                                return _Function(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0, invoke, clone, state._function_code(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0), (state, ))
                            value_559 = value_558()
                            value_560 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:52342", "fastPathAcceptsAbsence", 1.0, "function fastPathAcceptsAbsence(schema) {\n    // An island is handed `input[key]` and cannot tell absent from explicitly undefined, so report absence-accepting and let the object emit the presence guard (#6405).\n    if (schema._zod.def.coerce)\n        return true;\n    const def = schema._zod.def;\n    switch (def.type) {\n        case \"any\":\n        case \"unknown\":\n        case \"undefined\":\n        case \"void\":\n        case \"default\":\n        case \"prefault\":\n        case \"transform\":\n        case \"custom\":\n        case \"lazy\":\n            return true;\n        case \"string\":\n        case \"number\":\n        case \"boolean\":\n        case \"bigint\":\n        case \"symbol\":\n        case \"null\":\n        case \"never\":\n        case \"nan\":\n        case \"date\":\n        case \"object\":\n        case \"array\":\n        case \"tuple\":\n        case \"record\":\n        case \"map\":\n        case \"set\":\n        case \"file\":\n        case \"template_literal\":\n            return false;\n        case \"nonoptional\":\n            // Normally rejects an absent key, but not when something inside supplies a value for it: `.default(v).optional().nonoptional()` accepts absence and yields v. Defer to the inner — over-reporting here only costs a presence check, and a fast path that wrongly rejects still falls back to the runtime.\n            return def.innerType ? fastPathAcceptsAbsence(def.innerType) : false;\n        case \"literal\":\n            return !!def.values?.includes(undefined);\n        case \"enum\":\n            return !!schema._zod.values?.has(undefined);\n        case \"optional\":\n        case \"nullable\":\n        case \"readonly\":\n        case \"success\":\n            return def.innerType ? fastPathAcceptsAbsence(def.innerType) : true;\n        case \"catch\":\n            // catch always produces a value (inner may fail → catchValue substitutes), so it accepts an absent key regardless of inner.\n            return true;\n        case \"union\":\n            return def.options ? def.options.some(fastPathAcceptsAbsence) : true;\n        case \"intersection\":\n            if (!def.left || !def.right)\n                return true;\n            return fastPathAcceptsAbsence(def.left) && fastPathAcceptsAbsence(def.right);\n        case \"pipe\":\n            return def.in ? fastPathAcceptsAbsence(def.in) : true;\n        default:\n            return true;\n    }\n}", True, True, value_559, True)
                            value_561 = _Cell(value_560)
                            value_562 = _Vector([value_561], 1)
                            local_t2p_l1310_3613d8cd44_562 = _Cell(value_562)
                            value_564 = local_t2p_l1310_3613d8cd44_562
                            value_565 = value_564
                            value_566 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_555, value_556, value_557, value_565, True)
                            value_567 = value_566
                            value_541 = value_567
                        else:
                            value_568 = True
                            value_569 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_568,))
                            value_541 = value_569
                        raise _Return(value_541)
                    value_536()
                else:
                    pass
                value_570 = local_t2p_l1294_54ab7f0ac5_22
                value_571 = value_570 <= 35
                if value_571:
                    def value_572():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        value_573 = local_t2p_l1292_b7f473c893_5
                        value_574 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_573, True)
                        value_575 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_574, "left", True)
                        value_576 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_575, True)
                        value_577 = not (value_576)
                        value_578 = value_577
                        value_579 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_578,))
                        local_t2p_l1311_97e8d11cca_579 = value_579
                        value_581 = local_t2p_l1311_97e8d11cca_579
                        value_582 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_581, True)
                        if value_582:
                            value_584 = local_t2p_l1311_97e8d11cca_579
                            value_583 = value_584
                        else:
                            value_585 = local_t2p_l1292_b7f473c893_5
                            value_586 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_585, True)
                            value_587 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_586, "right", True)
                            value_588 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_587, True)
                            value_589 = not (value_588)
                            value_590 = value_589
                            value_591 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_590,))
                            value_583 = value_591
                        value_592 = value_583
                        value_593 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_592, True)
                        if value_593:
                            value_594 = True
                            value_595 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_594,))
                            raise _Return(value_595)
                        else:
                            pass
                        def value_596():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_596()
                            return _Function(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0, invoke, clone, state._function_code(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0), (state, ))
                        value_597 = value_596()
                        value_598 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:52342", "fastPathAcceptsAbsence", 1.0, "function fastPathAcceptsAbsence(schema) {\n    // An island is handed `input[key]` and cannot tell absent from explicitly undefined, so report absence-accepting and let the object emit the presence guard (#6405).\n    if (schema._zod.def.coerce)\n        return true;\n    const def = schema._zod.def;\n    switch (def.type) {\n        case \"any\":\n        case \"unknown\":\n        case \"undefined\":\n        case \"void\":\n        case \"default\":\n        case \"prefault\":\n        case \"transform\":\n        case \"custom\":\n        case \"lazy\":\n            return true;\n        case \"string\":\n        case \"number\":\n        case \"boolean\":\n        case \"bigint\":\n        case \"symbol\":\n        case \"null\":\n        case \"never\":\n        case \"nan\":\n        case \"date\":\n        case \"object\":\n        case \"array\":\n        case \"tuple\":\n        case \"record\":\n        case \"map\":\n        case \"set\":\n        case \"file\":\n        case \"template_literal\":\n            return false;\n        case \"nonoptional\":\n            // Normally rejects an absent key, but not when something inside supplies a value for it: `.default(v).optional().nonoptional()` accepts absence and yields v. Defer to the inner — over-reporting here only costs a presence check, and a fast path that wrongly rejects still falls back to the runtime.\n            return def.innerType ? fastPathAcceptsAbsence(def.innerType) : false;\n        case \"literal\":\n            return !!def.values?.includes(undefined);\n        case \"enum\":\n            return !!schema._zod.values?.has(undefined);\n        case \"optional\":\n        case \"nullable\":\n        case \"readonly\":\n        case \"success\":\n            return def.innerType ? fastPathAcceptsAbsence(def.innerType) : true;\n        case \"catch\":\n            // catch always produces a value (inner may fail → catchValue substitutes), so it accepts an absent key regardless of inner.\n            return true;\n        case \"union\":\n            return def.options ? def.options.some(fastPathAcceptsAbsence) : true;\n        case \"intersection\":\n            if (!def.left || !def.right)\n                return true;\n            return fastPathAcceptsAbsence(def.left) && fastPathAcceptsAbsence(def.right);\n        case \"pipe\":\n            return def.in ? fastPathAcceptsAbsence(def.in) : true;\n        default:\n            return true;\n    }\n}", True, True, value_597, True)
                        value_599 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_600 = local_t2p_l1292_b7f473c893_5
                        value_601 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_600, True)
                        value_602 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_601, "left", True)
                        value_603 = _Cell(value_602)
                        value_604 = _Vector([value_603], 1)
                        local_t2p_l1312_27ee713011_604 = _Cell(value_604)
                        value_606 = local_t2p_l1312_27ee713011_604
                        value_607 = value_606
                        value_608 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_598, value_599, value_607, "fastPathAcceptsAbsence", True, True)
                        local_t2p_l1313_2e9ecc8816_608 = value_608
                        value_610 = local_t2p_l1313_2e9ecc8816_608
                        value_611 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_610, True)
                        if value_611:
                            def value_613():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_613()
                                return _Function(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0, invoke, clone, state._function_code(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0), (state, ))
                            value_614 = value_613()
                            value_615 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:52342", "fastPathAcceptsAbsence", 1.0, "function fastPathAcceptsAbsence(schema) {\n    // An island is handed `input[key]` and cannot tell absent from explicitly undefined, so report absence-accepting and let the object emit the presence guard (#6405).\n    if (schema._zod.def.coerce)\n        return true;\n    const def = schema._zod.def;\n    switch (def.type) {\n        case \"any\":\n        case \"unknown\":\n        case \"undefined\":\n        case \"void\":\n        case \"default\":\n        case \"prefault\":\n        case \"transform\":\n        case \"custom\":\n        case \"lazy\":\n            return true;\n        case \"string\":\n        case \"number\":\n        case \"boolean\":\n        case \"bigint\":\n        case \"symbol\":\n        case \"null\":\n        case \"never\":\n        case \"nan\":\n        case \"date\":\n        case \"object\":\n        case \"array\":\n        case \"tuple\":\n        case \"record\":\n        case \"map\":\n        case \"set\":\n        case \"file\":\n        case \"template_literal\":\n            return false;\n        case \"nonoptional\":\n            // Normally rejects an absent key, but not when something inside supplies a value for it: `.default(v).optional().nonoptional()` accepts absence and yields v. Defer to the inner — over-reporting here only costs a presence check, and a fast path that wrongly rejects still falls back to the runtime.\n            return def.innerType ? fastPathAcceptsAbsence(def.innerType) : false;\n        case \"literal\":\n            return !!def.values?.includes(undefined);\n        case \"enum\":\n            return !!schema._zod.values?.has(undefined);\n        case \"optional\":\n        case \"nullable\":\n        case \"readonly\":\n        case \"success\":\n            return def.innerType ? fastPathAcceptsAbsence(def.innerType) : true;\n        case \"catch\":\n            // catch always produces a value (inner may fail → catchValue substitutes), so it accepts an absent key regardless of inner.\n            return true;\n        case \"union\":\n            return def.options ? def.options.some(fastPathAcceptsAbsence) : true;\n        case \"intersection\":\n            if (!def.left || !def.right)\n                return true;\n            return fastPathAcceptsAbsence(def.left) && fastPathAcceptsAbsence(def.right);\n        case \"pipe\":\n            return def.in ? fastPathAcceptsAbsence(def.in) : true;\n        default:\n            return true;\n    }\n}", True, True, value_614, True)
                            value_616 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_617 = local_t2p_l1292_b7f473c893_5
                            value_618 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_617, True)
                            value_619 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_618, "right", True)
                            value_620 = _Cell(value_619)
                            value_621 = _Vector([value_620], 1)
                            local_t2p_l1314_037bf3f312_621 = _Cell(value_621)
                            value_623 = local_t2p_l1314_037bf3f312_621
                            value_624 = value_623
                            value_625 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_615, value_616, value_624, "fastPathAcceptsAbsence", True, True)
                            value_612 = value_625
                        else:
                            value_626 = local_t2p_l1313_2e9ecc8816_608
                            value_612 = value_626
                        value_627 = value_612
                        raise _Return(value_627)
                    value_572()
                else:
                    pass
                value_628 = local_t2p_l1294_54ab7f0ac5_22
                value_629 = value_628 <= 36
                if value_629:
                    def value_630():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        value_631 = local_t2p_l1292_b7f473c893_5
                        value_632 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_631, True)
                        value_633 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_632, "in", True)
                        value_634 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_633, True)
                        if value_634:
                            def value_636():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_636()
                                return _Function(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0, invoke, clone, state._function_code(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0), (state, ))
                            value_637 = value_636()
                            value_638 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:52342", "fastPathAcceptsAbsence", 1.0, "function fastPathAcceptsAbsence(schema) {\n    // An island is handed `input[key]` and cannot tell absent from explicitly undefined, so report absence-accepting and let the object emit the presence guard (#6405).\n    if (schema._zod.def.coerce)\n        return true;\n    const def = schema._zod.def;\n    switch (def.type) {\n        case \"any\":\n        case \"unknown\":\n        case \"undefined\":\n        case \"void\":\n        case \"default\":\n        case \"prefault\":\n        case \"transform\":\n        case \"custom\":\n        case \"lazy\":\n            return true;\n        case \"string\":\n        case \"number\":\n        case \"boolean\":\n        case \"bigint\":\n        case \"symbol\":\n        case \"null\":\n        case \"never\":\n        case \"nan\":\n        case \"date\":\n        case \"object\":\n        case \"array\":\n        case \"tuple\":\n        case \"record\":\n        case \"map\":\n        case \"set\":\n        case \"file\":\n        case \"template_literal\":\n            return false;\n        case \"nonoptional\":\n            // Normally rejects an absent key, but not when something inside supplies a value for it: `.default(v).optional().nonoptional()` accepts absence and yields v. Defer to the inner — over-reporting here only costs a presence check, and a fast path that wrongly rejects still falls back to the runtime.\n            return def.innerType ? fastPathAcceptsAbsence(def.innerType) : false;\n        case \"literal\":\n            return !!def.values?.includes(undefined);\n        case \"enum\":\n            return !!schema._zod.values?.has(undefined);\n        case \"optional\":\n        case \"nullable\":\n        case \"readonly\":\n        case \"success\":\n            return def.innerType ? fastPathAcceptsAbsence(def.innerType) : true;\n        case \"catch\":\n            // catch always produces a value (inner may fail → catchValue substitutes), so it accepts an absent key regardless of inner.\n            return true;\n        case \"union\":\n            return def.options ? def.options.some(fastPathAcceptsAbsence) : true;\n        case \"intersection\":\n            if (!def.left || !def.right)\n                return true;\n            return fastPathAcceptsAbsence(def.left) && fastPathAcceptsAbsence(def.right);\n        case \"pipe\":\n            return def.in ? fastPathAcceptsAbsence(def.in) : true;\n        default:\n            return true;\n    }\n}", True, True, value_637, True)
                            value_639 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_640 = local_t2p_l1292_b7f473c893_5
                            value_641 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_640, True)
                            value_642 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_641, "in", True)
                            value_643 = _Cell(value_642)
                            value_644 = _Vector([value_643], 1)
                            local_t2p_l1315_6d85839cc5_644 = _Cell(value_644)
                            value_646 = local_t2p_l1315_6d85839cc5_644
                            value_647 = value_646
                            value_648 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_638, value_639, value_647, "fastPathAcceptsAbsence", True, True)
                            value_635 = value_648
                        else:
                            value_649 = True
                            value_650 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_649,))
                            value_635 = value_650
                        raise _Return(value_635)
                    value_630()
                else:
                    pass
                value_651 = local_t2p_l1294_54ab7f0ac5_22
                value_652 = value_651 <= 37
                if value_652:
                    def value_653():
                        nonlocal local_t2p_l1291_6c83bfb5c3_3, local_t2p_l1294_54ab7f0ac5_22
                        value_654 = True
                        value_655 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_654,))
                        raise _Return(value_655)
                    value_653()
                else:
                    pass
            except _Thrown as value_25:
                if value_25.type_key == "_exception_8a62ca4c7905e4":
                    local_t2p_l1316_94b83c0777_655 = _Cell(value_25.value)
                else:
                    raise
        except BaseException as value_25:
            value_24 = value_25
        if not isinstance(value_24, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_24):
                    pass
            except BaseException as value_25:
                value_24 = value_25
        if value_24 is not None:
            raise value_24
        value_657 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_657)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_040d3bfc81 = False
def fn____npm_cache_packages_e149b34141797f1bdf_040d3bfc81(state, local_t2p_l1607_c66fa577de_0, local_t2p_l1608_e83a8139ff_1, local_t2p_l1609_1393d963e2_2, local_t2p_l1610_c5bb484954_3, local_t2p_l1611_a7bad2e2da_4, local_t2p_l1612_1332455529_5, local_t2p_l1613_74a1aac59d_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_040d3bfc81"
    if not _by_value:
        local_t2p_l1610_c5bb484954_3 = local_t2p_l1610_c5bb484954_3._value if not local_t2p_l1610_c5bb484954_3._state else local_t2p_l1610_c5bb484954_3.get()
        local_t2p_l1611_a7bad2e2da_4 = local_t2p_l1611_a7bad2e2da_4._value if not local_t2p_l1611_a7bad2e2da_4._state else local_t2p_l1611_a7bad2e2da_4.get()
        local_t2p_l1612_1332455529_5 = local_t2p_l1612_1332455529_5._value if not local_t2p_l1612_1332455529_5._state else local_t2p_l1612_1332455529_5.get()
        local_t2p_l1613_74a1aac59d_6 = local_t2p_l1613_74a1aac59d_6._value if not local_t2p_l1613_74a1aac59d_6._state else local_t2p_l1613_74a1aac59d_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_040d3bfc81, unit_51fda80c043a, unit_67ea2f6cc884, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b33c606c9e38, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_040d3bfc81:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_040d3bfc81 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l1614_dc3e676bc8_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "innerOutput", False, True)
        local_t2p_l1615_5019fb7d16_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "outputVar", False, True)
        local_t2p_l1616_53e1bde191_12 = value_12
        value_14 = local_t2p_l1614_dc3e676bc8_8
        value_15 = local_t2p_l1612_1332455529_5
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "_zod", True)
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "def", True)
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_17, True)
        value_19 = local_t2p_l1615_5019fb7d16_10
        def value_20():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_20()
            return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d), (state, ))
        value_21 = value_20()
        value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:34243", "generateCheck", 4.0, "function generateCheck(doc, ctx, schema, accessor, needsValue = true) {\n    const def = schema._zod.def;\n    const type = def.type;\n    // A coercing schema would compile to the bare type test and reject what it should convert; inside a union that reads as a rejected branch, so refuse at codegen.\n    if (def.coerce) {\n        throw new ZodCompileUnsupportedError(`coercion (z.coerce.${type}())`);\n    }\n    // A node builds its output when its caller reads one, or when it carries checks of its own, since a check reads what was built. One polarity for the whole walk: this is what the node does, and it is what its children are told they need.\n    const buildsValue = needsValue || !!def.checks?.length;\n    let typeAccessor;\n    switch (type) {\n        case \"string\":\n            typeAccessor = generateStringCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"number\":\n            typeAccessor = generateNumberCheck(doc, schema, accessor);\n            break;\n        case \"boolean\":\n            typeAccessor = generateBooleanCheck(doc, accessor);\n            break;\n        case \"bigint\":\n            typeAccessor = generateBigIntCheck(doc, schema, accessor);\n            break;\n        case \"symbol\":\n            typeAccessor = generateSymbolCheck(doc, accessor);\n            break;\n        case \"undefined\":\n            typeAccessor = generateUndefinedCheck(doc, accessor);\n            break;\n        case \"null\":\n            typeAccessor = generateNullCheck(doc, accessor);\n            break;\n        case \"any\":\n        case \"unknown\":\n            // No check needed - pass through\n            typeAccessor = accessor;\n            break;\n        case \"never\":\n            doc.write(\"return INVALID;\");\n            typeAccessor = accessor;\n            break;\n        case \"void\":\n            typeAccessor = generateVoidCheck(doc, accessor);\n            break;\n        case \"nan\":\n            typeAccessor = generateNaNCheck(doc, accessor);\n            break;\n        case \"date\":\n            typeAccessor = generateDateCheck(doc, accessor);\n            break;\n        case \"object\":\n            typeAccessor = generateObjectCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"optional\":\n            typeAccessor = generateOptionalCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"nullable\":\n            typeAccessor = generateNullableCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"array\":\n            typeAccessor = generateArrayCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"literal\":\n            typeAccessor = generateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"enum\":\n            typeAccessor = generateEnumCheck(doc, ctx, schema, accessor);\n            break;\n        case \"readonly\": {\n            const innerOut = generateWrapperCheck(doc, ctx, schema, accessor);\n            // Runtime freezes the parsed value (schemas.ts handleReadonlyResult).\n            const frozenVar = newVar(ctx);\n            doc.write(`const ${frozenVar} = Object.freeze(${innerOut});`);\n            typeAccessor = frozenVar;\n            break;\n        }\n        case \"success\":\n            // Runtime output is `issues.length === 0`. The fast path only reaches\n            // here when the inner check passed (failure returns INVALID and the\n            // runtime fallback reproduces the inner issues), so the output is\n            // always `true`.\n            generateWrapperCheck(doc, ctx, schema, accessor);\n            typeAccessor = \"true\";\n            break;\n        case \"default\":\n        case \"prefault\":\n            typeAccessor = generateDefaultCheck(doc, ctx, schema, accessor);\n            break;\n        case \"nonoptional\":\n            typeAccessor = generateNonOptionalCheck(doc, ctx, schema, accessor);\n            break;\n        case \"tuple\":\n            typeAccessor = generateTupleCheck(doc, ctx, schema, accessor);\n            break;\n        case \"union\":\n            typeAccessor = generateUnionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"intersection\":\n            typeAccessor = generateIntersectionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"record\":\n            typeAccessor = generateRecordCheck(doc, ctx, schema, accessor);\n            break;\n        case \"map\":\n            typeAccessor = generateMapCheck(doc, ctx, schema, accessor);\n            break;\n        case \"set\":\n            typeAccessor = generateSetCheck(doc, ctx, schema, accessor);\n            break;\n        case \"file\":\n            typeAccessor = generateFileCheck(doc, accessor);\n            break;\n        case \"template_literal\":\n            typeAccessor = generateTemplateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"lazy\":\n            typeAccessor = generateLazyCheck(doc, ctx, schema, accessor);\n            break;\n        case \"pipe\":\n            typeAccessor = generatePipeCheck(doc, ctx, schema, accessor);\n            break;\n        case \"custom\":\n            typeAccessor = generateCustomCheck(doc, ctx, schema, accessor);\n            break;\n        case \"transform\":\n            typeAccessor = generateTransformCheck(doc, ctx, schema, accessor);\n            break;\n        case \"catch\":\n            typeAccessor = generateCatchCheck(doc, ctx, schema, accessor);\n            break;\n        default: {\n            void type;\n            throw new ZodCompileUnsupportedError(`schema type ${type}`);\n        }\n    }\n    // a node that built nothing has no checks to run: not building requires an empty check list\n    if (typeAccessor === null)\n        return null;\n    // Generate checks after the type-specific validation (may transform value)\n    return generateChecks(doc, ctx, schema, typeAccessor);\n}", True, True, value_21, True)
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_24 = local_t2p_l1610_c5bb484954_3
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l1611_a7bad2e2da_4
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l1614_dc3e676bc8_8
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_28, True)
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "innerType", True)
        value_31 = _Cell(value_30)
        value_32 = local_t2p_l1613_74a1aac59d_6
        value_33 = _Cell(value_32)
        value_34 = _Vector([value_25, value_27, value_31, value_33], 4)
        local_t2p_l1617_f1611a09e7_34 = _Cell(value_34)
        value_36 = local_t2p_l1617_f1611a09e7_34
        value_37 = value_36
        value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_22, value_23, value_37, "generateCheck", True, True)
        value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_38, True)
        value_40 = local_t2p_l1616_53e1bde191_12
        def value_41():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_41()
            return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
        value_42 = value_41()
        value_43 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_42, True)
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_45 = local_t2p_l1611_a7bad2e2da_4
        value_46 = _Cell(value_45)
        value_47 = _Vector([value_46], 1)
        local_t2p_l1618_0b7ee226e5_47 = _Cell(value_47)
        value_49 = local_t2p_l1618_0b7ee226e5_47
        value_50 = value_49
        value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_43, value_44, value_50, "newVar", True, True)
        value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_40, value_51, True)
        value_53 = local_t2p_l1610_c5bb484954_3
        local_t2p_l1619_815cffc3c1_53 = value_53
        value_55 = local_t2p_l1619_815cffc3c1_53
        value_56 = "write"
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
        value_58 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_55, value_57, True)
        local_t2p_l1620_77574b5ffb_58 = value_58
        value_60 = local_t2p_l1619_815cffc3c1_53
        value_61 = local_t2p_l1620_77574b5ffb_58
        value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_60, value_61, True)
        local_t2p_l1621_5eca5aa561_62 = value_62
        value_64 = local_t2p_l1621_5eca5aa561_62
        value_65 = local_t2p_l1619_815cffc3c1_53
        value_66 = local_t2p_l1620_77574b5ffb_58
        value_67 = "const "
        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
        value_69 = local_t2p_l1616_53e1bde191_12
        value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69, True)
        value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_70, True)
        value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_68, value_71, True)
        value_73 = " = "
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
        value_75 = local_t2p_l1615_5019fb7d16_10
        value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_75, True)
        value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_76, True)
        value_78 = ";"
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
        value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_77, value_79, True)
        value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_74, value_80, True)
        value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_72, value_81, True)
        value_83 = _Cell(value_82)
        value_84 = _Vector([value_83], 1)
        local_t2p_l1622_fa4d1e5576_84 = _Cell(value_84)
        value_86 = local_t2p_l1622_fa4d1e5576_84
        value_87 = value_86
        value_88 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_64, value_65, value_66, value_87, True)
        value_89 = value_88
        value_90 = local_t2p_l1610_c5bb484954_3
        local_t2p_l1623_8aa01d5e3c_90 = value_90
        value_92 = local_t2p_l1623_8aa01d5e3c_90
        value_93 = "write"
        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
        value_95 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_92, value_94, True)
        local_t2p_l1624_6b6b94acf3_95 = value_95
        value_97 = local_t2p_l1623_8aa01d5e3c_90
        value_98 = local_t2p_l1624_6b6b94acf3_95
        value_99 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_97, value_98, True)
        local_t2p_l1625_475a7b3033_99 = value_99
        value_101 = local_t2p_l1625_475a7b3033_99
        value_102 = local_t2p_l1623_8aa01d5e3c_90
        value_103 = local_t2p_l1624_6b6b94acf3_95
        value_104 = "if ("
        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
        value_106 = local_t2p_l1616_53e1bde191_12
        value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_106, True)
        value_108 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_107, True)
        value_109 = " === undefined) return INVALID;"
        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_109,))
        value_111 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_108, value_110, True)
        value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_105, value_111, True)
        value_113 = _Cell(value_112)
        value_114 = _Vector([value_113], 1)
        local_t2p_l1626_4b7331ba58_114 = _Cell(value_114)
        value_116 = local_t2p_l1626_4b7331ba58_114
        value_117 = value_116
        value_118 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_101, value_102, value_103, value_117, True)
        value_119 = value_118
        value_120 = local_t2p_l1616_53e1bde191_12
        value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_120, True)
        return value_121
        value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_122
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_39d50c8421 = False
def fn____npm_cache_packages_e149b34141797f1bdf_39d50c8421(state, local_t2p_l2135_a8c0a85d66_0, local_t2p_l2136_a5b7911545_1, local_t2p_l2137_bb41b57ae8_2, local_t2p_l2138_70ba8f31e4_3, local_t2p_l2139_af7692fc3a_4, local_t2p_l2140_a332380b36_5, local_t2p_l2141_f343ed8047_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_39d50c8421"
    if not _by_value:
        local_t2p_l2138_70ba8f31e4_3 = local_t2p_l2138_70ba8f31e4_3._value if not local_t2p_l2138_70ba8f31e4_3._state else local_t2p_l2138_70ba8f31e4_3.get()
        local_t2p_l2139_af7692fc3a_4 = local_t2p_l2139_af7692fc3a_4._value if not local_t2p_l2139_af7692fc3a_4._state else local_t2p_l2139_af7692fc3a_4.get()
        local_t2p_l2140_a332380b36_5 = local_t2p_l2140_a332380b36_5._value if not local_t2p_l2140_a332380b36_5._state else local_t2p_l2140_a332380b36_5.get()
        local_t2p_l2141_f343ed8047_6 = local_t2p_l2141_f343ed8047_6._value if not local_t2p_l2141_f343ed8047_6._state else local_t2p_l2141_f343ed8047_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_39d50c8421, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_932fa0dc201b, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_39d50c8421:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_39d50c8421 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "pattern", False, True)
        local_t2p_l2142_9ddc4df635_8 = value_8
        value_10 = local_t2p_l2138_70ba8f31e4_3
        local_t2p_l2143_af3c324277_10 = value_10
        value_12 = local_t2p_l2143_af3c324277_10
        value_13 = "write"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l2144_a848b50348_15 = value_15
        value_17 = local_t2p_l2143_af3c324277_10
        value_18 = local_t2p_l2144_a848b50348_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l2145_586903718d_19 = value_19
        value_21 = local_t2p_l2145_586903718d_19
        value_22 = local_t2p_l2143_af3c324277_10
        value_23 = local_t2p_l2144_a848b50348_15
        value_24 = "if (typeof "
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = local_t2p_l2141_f343ed8047_6
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_26, True)
        value_28 = " !== \"string\") return INVALID;"
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
        value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_27, value_29, True)
        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_25, value_30, True)
        value_32 = _Cell(value_31)
        value_33 = _Vector([value_32], 1)
        local_t2p_l2146_336636d9f4_33 = _Cell(value_33)
        value_35 = local_t2p_l2146_336636d9f4_33
        value_36 = value_35
        value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_36, True)
        value_38 = value_37
        value_39 = local_t2p_l2142_9ddc4df635_8
        value_40 = local_t2p_l2140_a332380b36_5
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_40, "_zod", True)
        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_41, "pattern", True)
        value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_39, value_42, True)
        value_44 = local_t2p_l2142_9ddc4df635_8
        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44, True)
        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_45, True)
        if value_46:
            value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "patternConst", False, True)
            local_t2p_l2147_f4b405b5bc_47 = value_47
            value_49 = local_t2p_l2147_f4b405b5bc_47
            def value_50():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_50()
                return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
            value_51 = value_50()
            value_52 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185", "addConstant", 2.0, "function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}", True, True, value_51, True)
            value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_54 = local_t2p_l2139_af7692fc3a_4
            value_55 = _Cell(value_54)
            value_56 = local_t2p_l2142_9ddc4df635_8
            value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56, True)
            value_58 = _Cell(value_57)
            value_59 = _Vector([value_55, value_58], 2)
            local_t2p_l2148_b0c31e9121_59 = _Cell(value_59)
            value_61 = local_t2p_l2148_b0c31e9121_59
            value_62 = value_61
            value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_52, value_53, value_62, "addConstant", True, True)
            value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_49, value_63, True)
            value_65 = local_t2p_l2138_70ba8f31e4_3
            local_t2p_l2149_7e8e6a5ec7_65 = value_65
            value_67 = local_t2p_l2149_7e8e6a5ec7_65
            value_68 = "write"
            value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
            value_70 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_67, value_69, True)
            local_t2p_l2150_67249b4711_70 = value_70
            value_72 = local_t2p_l2149_7e8e6a5ec7_65
            value_73 = local_t2p_l2150_67249b4711_70
            value_74 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_72, value_73, True)
            local_t2p_l2151_c22b369a8e_74 = value_74
            value_76 = local_t2p_l2151_c22b369a8e_74
            value_77 = local_t2p_l2149_7e8e6a5ec7_65
            value_78 = local_t2p_l2150_67249b4711_70
            value_79 = ""
            value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
            value_81 = local_t2p_l2147_f4b405b5bc_47
            value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_81, True)
            value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_82, True)
            value_84 = ".lastIndex = 0;"
            value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
            value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_83, value_85, True)
            value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_80, value_86, True)
            value_88 = _Cell(value_87)
            value_89 = _Vector([value_88], 1)
            local_t2p_l2152_c7ee8a98fe_89 = _Cell(value_89)
            value_91 = local_t2p_l2152_c7ee8a98fe_89
            value_92 = value_91
            value_93 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_76, value_77, value_78, value_92, True)
            value_94 = value_93
            value_95 = local_t2p_l2138_70ba8f31e4_3
            local_t2p_l2153_4c8d611b52_95 = value_95
            value_97 = local_t2p_l2153_4c8d611b52_95
            value_98 = "write"
            value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_98,))
            value_100 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_97, value_99, True)
            local_t2p_l2154_e34bf3a406_100 = value_100
            value_102 = local_t2p_l2153_4c8d611b52_95
            value_103 = local_t2p_l2154_e34bf3a406_100
            value_104 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_102, value_103, True)
            local_t2p_l2155_4d58ccb075_104 = value_104
            value_106 = local_t2p_l2155_4d58ccb075_104
            value_107 = local_t2p_l2153_4c8d611b52_95
            value_108 = local_t2p_l2154_e34bf3a406_100
            value_109 = "if (!"
            value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_109,))
            value_111 = local_t2p_l2147_f4b405b5bc_47
            value_112 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_111, True)
            value_113 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_112, True)
            value_114 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_110, value_113, True)
            value_115 = ".test("
            value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
            value_117 = local_t2p_l2141_f343ed8047_6
            value_118 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_117, True)
            value_119 = ")) return INVALID;"
            value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_119,))
            value_121 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_118, value_120, True)
            value_122 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_116, value_121, True)
            value_123 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_114, value_122, True)
            value_124 = _Cell(value_123)
            value_125 = _Vector([value_124], 1)
            local_t2p_l2156_3417de69d5_125 = _Cell(value_125)
            value_127 = local_t2p_l2156_3417de69d5_125
            value_128 = value_127
            value_129 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_106, value_107, value_108, value_128, True)
            value_130 = value_129
        else:
            pass
        value_131 = local_t2p_l2141_f343ed8047_6
        return value_131
        value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_132
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1c3a724c7c = False
def fn____npm_cache_packages_e149b34141797f1bdf_1c3a724c7c(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1c3a724c7c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c3a724c7c, unit_2fd2b32da27f, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c3a724c7c:
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c3a724c7c = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e940a98acd
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_e940a98acd
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_e940a98acd
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_aadba17e03 = False
def fn____npm_cache_packages_e149b34141797f1bdf_aadba17e03(state, local_t2p_l2640_114ba95d4a_0, local_t2p_l2641_2af6a898cf_1, local_t2p_l2642_8807389f7f_2, local_t2p_l2643_b630276fe1_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aadba17e03"
    if not _by_value:
        local_t2p_l2640_114ba95d4a_0 = local_t2p_l2640_114ba95d4a_0._value if not local_t2p_l2640_114ba95d4a_0._state else local_t2p_l2640_114ba95d4a_0.get()
        local_t2p_l2641_2af6a898cf_1 = local_t2p_l2641_2af6a898cf_1._value if not local_t2p_l2641_2af6a898cf_1._state else local_t2p_l2641_2af6a898cf_1.get()
        local_t2p_l2643_b630276fe1_3 = local_t2p_l2643_b630276fe1_3._value if not local_t2p_l2643_b630276fe1_3._state else local_t2p_l2643_b630276fe1_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aadba17e03, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aadba17e03:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aadba17e03 = True
    try:
        value_5 = local_t2p_l2641_2af6a898cf_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2643_b630276fe1_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2640_114ba95d4a_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2643_b630276fe1_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2643_b630276fe1_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2643_b630276fe1_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l2643_b630276fe1_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = fn____npm_cache_packages_e149b34141797f1bdf_040d3bfc81(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bd16192313 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bd16192313(state, local_t2p_l2644_0ead6f4b59_0, local_t2p_l2645_da16324bab_1, local_t2p_l2646_8ecc23b773_2, local_t2p_l2647_a934dd05c8_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bd16192313"
    if not _by_value:
        local_t2p_l2644_0ead6f4b59_0 = local_t2p_l2644_0ead6f4b59_0._value if not local_t2p_l2644_0ead6f4b59_0._state else local_t2p_l2644_0ead6f4b59_0.get()
        local_t2p_l2645_da16324bab_1 = local_t2p_l2645_da16324bab_1._value if not local_t2p_l2645_da16324bab_1._state else local_t2p_l2645_da16324bab_1.get()
        local_t2p_l2647_a934dd05c8_3 = local_t2p_l2647_a934dd05c8_3._value if not local_t2p_l2647_a934dd05c8_3._state else local_t2p_l2647_a934dd05c8_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bd16192313, unit_51fda80c043a, unit_b33c606c9e38
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bd16192313:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bd16192313 = True
    try:
        value_5 = local_t2p_l2645_da16324bab_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2647_a934dd05c8_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2644_0ead6f4b59_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2647_a934dd05c8_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2647_a934dd05c8_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2647_a934dd05c8_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l2647_a934dd05c8_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_f5fe81bc1b(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6d31d188a1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6d31d188a1(state, local_t2p_l2984_cbe4bb373e_0, local_t2p_l2985_684f23c99a_1, local_t2p_l2986_928f54bfa2_2, local_t2p_l2987_500d4e8520_3, local_t2p_l2988_e06f566516_4, local_t2p_l2989_ac45644fe9_5, local_t2p_l2990_f665050296_6, local_t2p_l2991_8388de3926_7, local_t2p_l2992_3109e5909f_8, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6d31d188a1"
    if not _by_value:
        local_t2p_l2984_cbe4bb373e_0 = local_t2p_l2984_cbe4bb373e_0._value if not local_t2p_l2984_cbe4bb373e_0._state else local_t2p_l2984_cbe4bb373e_0.get()
        local_t2p_l2985_684f23c99a_1 = local_t2p_l2985_684f23c99a_1._value if not local_t2p_l2985_684f23c99a_1._state else local_t2p_l2985_684f23c99a_1.get()
        local_t2p_l2986_928f54bfa2_2 = local_t2p_l2986_928f54bfa2_2._value if not local_t2p_l2986_928f54bfa2_2._state else local_t2p_l2986_928f54bfa2_2.get()
        local_t2p_l2987_500d4e8520_3 = local_t2p_l2987_500d4e8520_3._value if not local_t2p_l2987_500d4e8520_3._state else local_t2p_l2987_500d4e8520_3.get()
        local_t2p_l2988_e06f566516_4 = local_t2p_l2988_e06f566516_4._value if not local_t2p_l2988_e06f566516_4._state else local_t2p_l2988_e06f566516_4.get()
        local_t2p_l2989_ac45644fe9_5 = local_t2p_l2989_ac45644fe9_5._value if not local_t2p_l2989_ac45644fe9_5._state else local_t2p_l2989_ac45644fe9_5.get()
        local_t2p_l2990_f665050296_6 = local_t2p_l2990_f665050296_6._value if not local_t2p_l2990_f665050296_6._state else local_t2p_l2990_f665050296_6.get()
        local_t2p_l2992_3109e5909f_8 = local_t2p_l2992_3109e5909f_8._value if not local_t2p_l2992_3109e5909f_8._state else local_t2p_l2992_3109e5909f_8.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d31d188a1, unit_51fda80c043a, unit_932fa0dc201b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d31d188a1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d31d188a1 = True
    try:
        value_10 = local_t2p_l2984_cbe4bb373e_0
        value_11 = local_t2p_l2985_684f23c99a_1
        value_12 = local_t2p_l2986_928f54bfa2_2
        value_13 = local_t2p_l2987_500d4e8520_3
        value_14 = local_t2p_l2988_e06f566516_4
        value_15 = local_t2p_l2992_3109e5909f_8
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l2989_ac45644fe9_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l2990_f665050296_6
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l2992_3109e5909f_8
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 0.0, True)
        value_23 = unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_e43607672b(state, value_10, value_11, value_12, value_13, value_14, value_16, value_18, value_20, value_22, True)
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f7a2977084 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f7a2977084(state, local_t2p_l3667_cfeaf7a61b_0, local_t2p_l3668_17c4249efd_1, local_t2p_l3669_28d9a25999_2, local_t2p_l3670_662bef432c_3, local_t2p_l3671_de64281709_4, local_t2p_l3672_feb43a1c7b_5, local_t2p_l3673_2db817e351_6, local_t2p_l3674_1a2dc82137_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f7a2977084"
    if not _by_value:
        local_t2p_l3667_cfeaf7a61b_0 = local_t2p_l3667_cfeaf7a61b_0._value if not local_t2p_l3667_cfeaf7a61b_0._state else local_t2p_l3667_cfeaf7a61b_0.get()
        local_t2p_l3668_17c4249efd_1 = local_t2p_l3668_17c4249efd_1._value if not local_t2p_l3668_17c4249efd_1._state else local_t2p_l3668_17c4249efd_1.get()
        local_t2p_l3669_28d9a25999_2 = local_t2p_l3669_28d9a25999_2._value if not local_t2p_l3669_28d9a25999_2._state else local_t2p_l3669_28d9a25999_2.get()
        local_t2p_l3670_662bef432c_3 = local_t2p_l3670_662bef432c_3._value if not local_t2p_l3670_662bef432c_3._state else local_t2p_l3670_662bef432c_3.get()
        local_t2p_l3671_de64281709_4 = local_t2p_l3671_de64281709_4._value if not local_t2p_l3671_de64281709_4._state else local_t2p_l3671_de64281709_4.get()
        local_t2p_l3672_feb43a1c7b_5 = local_t2p_l3672_feb43a1c7b_5._value if not local_t2p_l3672_feb43a1c7b_5._state else local_t2p_l3672_feb43a1c7b_5.get()
        local_t2p_l3674_1a2dc82137_7 = local_t2p_l3674_1a2dc82137_7._value if not local_t2p_l3674_1a2dc82137_7._state else local_t2p_l3674_1a2dc82137_7.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f7a2977084, unit_51fda80c043a, unit_71e806ae5b9b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f7a2977084:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_4 as unit_71e806ae5b9b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f7a2977084 = True
    try:
        value_9 = local_t2p_l3667_cfeaf7a61b_0
        value_10 = local_t2p_l3668_17c4249efd_1
        value_11 = local_t2p_l3669_28d9a25999_2
        value_12 = local_t2p_l3670_662bef432c_3
        value_13 = local_t2p_l3674_1a2dc82137_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l3671_de64281709_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l3672_feb43a1c7b_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l3674_1a2dc82137_7
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_5ba7ea80ec(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f71a020b06 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f71a020b06(state, local_t2p_l3691_9acec7227e_0, local_t2p_l3692_0d13699563_1, local_t2p_l3693_7a49d0b60d_2, local_t2p_l3694_e27f55dbb3_3, local_t2p_l3695_f68f722cfb_4, local_t2p_l3696_7c69511e53_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f71a020b06"
    if not _by_value:
        local_t2p_l3691_9acec7227e_0 = local_t2p_l3691_9acec7227e_0._value if not local_t2p_l3691_9acec7227e_0._state else local_t2p_l3691_9acec7227e_0.get()
        local_t2p_l3692_0d13699563_1 = local_t2p_l3692_0d13699563_1._value if not local_t2p_l3692_0d13699563_1._state else local_t2p_l3692_0d13699563_1.get()
        local_t2p_l3696_7c69511e53_5 = local_t2p_l3696_7c69511e53_5._value if not local_t2p_l3696_7c69511e53_5._state else local_t2p_l3696_7c69511e53_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f71a020b06, unit_20d5a04e0279, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f71a020b06:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_e as unit_20d5a04e0279
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f71a020b06 = True
    try:
        value_7 = local_t2p_l3696_7c69511e53_5
        local_t2p_l3697_0ed6e7213b_7 = value_7
        value_9 = local_t2p_l3697_0ed6e7213b_7
        value_10 = "write"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l3698_33bfa3e7a8_12 = value_12
        value_14 = local_t2p_l3697_0ed6e7213b_7
        value_15 = local_t2p_l3698_33bfa3e7a8_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l3699_4656f2df03_16 = value_16
        value_18 = local_t2p_l3699_4656f2df03_16
        value_19 = local_t2p_l3697_0ed6e7213b_7
        value_20 = local_t2p_l3698_33bfa3e7a8_12
        value_21 = "const inner = "
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
        value_23 = local_t2p_l3691_9acec7227e_0
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23, True)
        value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_24, True)
        value_26 = "();"
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_25, value_27, True)
        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_22, value_28, True)
        value_30 = _Cell(value_29)
        value_31 = _Vector([value_30], 1)
        local_t2p_l3700_01e24e11b6_31 = _Cell(value_31)
        value_33 = local_t2p_l3700_01e24e11b6_31
        value_34 = value_33
        value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_34, True)
        value_36 = value_35
        value_37 = local_t2p_l3696_7c69511e53_5
        local_t2p_l3701_cec40bec24_37 = value_37
        value_39 = local_t2p_l3701_cec40bec24_37
        value_40 = "write"
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
        value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_39, value_41, True)
        local_t2p_l3702_87766ec3db_42 = value_42
        value_44 = local_t2p_l3701_cec40bec24_37
        value_45 = local_t2p_l3702_87766ec3db_42
        value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_44, value_45, True)
        local_t2p_l3703_e8ba2872d7_46 = value_46
        value_48 = local_t2p_l3703_e8ba2872d7_46
        value_49 = local_t2p_l3701_cec40bec24_37
        value_50 = local_t2p_l3702_87766ec3db_42
        value_51 = ""
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        value_53 = local_t2p_l3692_0d13699563_1
        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53, True)
        value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_54, True)
        value_56 = ".parser = function(input) {"
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
        value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_55, value_57, True)
        value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_52, value_58, True)
        value_60 = _Cell(value_59)
        value_61 = _Vector([value_60], 1)
        local_t2p_l3704_39d18b219f_61 = _Cell(value_61)
        value_63 = local_t2p_l3704_39d18b219f_61
        value_64 = value_63
        value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_48, value_49, value_50, value_64, True)
        value_66 = value_65
        value_67 = local_t2p_l3696_7c69511e53_5
        local_t2p_l3705_091cac394d_67 = value_67
        value_69 = local_t2p_l3705_091cac394d_67
        value_70 = "indented"
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
        value_72 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_69, value_71, True)
        local_t2p_l3706_1a7809a3b3_72 = value_72
        value_74 = local_t2p_l3705_091cac394d_67
        value_75 = local_t2p_l3706_1a7809a3b3_72
        value_76 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_74, value_75, True)
        local_t2p_l3707_8e6f85028d_76 = value_76
        value_78 = local_t2p_l3707_8e6f85028d_76
        value_79 = local_t2p_l3705_091cac394d_67
        value_80 = local_t2p_l3706_1a7809a3b3_72
        def value_81():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_97a5f2acab(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_81()
            return _Function(unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_97a5f2acab, invoke, clone, state._function_code(unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_97a5f2acab), (state, ))
        value_82 = value_81()
        value_83 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(d2) => {\n            // Use runtime Zod parsing - this correctly handles recursive schemas Pass an empty ctx like runtimeRun does — runtime parsers read ctx.skipChecks/ctx.direction unconditionally and crash on undefined.\n            d2.write(`const result = inner._zod.run({ value: input, issues: [] }, {});`);\n            d2.write(`return result.issues.length === 0 ? result.value : INVALID;`);\n        }", False, True, value_82, True)
        value_84 = _Cell(value_83)
        value_85 = _Vector([value_84], 1)
        local_t2p_l3708_46c61a7bf1_85 = _Cell(value_85)
        value_87 = local_t2p_l3708_46c61a7bf1_85
        value_88 = value_87
        value_89 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_78, value_79, value_80, value_88, True)
        value_90 = value_89
        value_91 = local_t2p_l3696_7c69511e53_5
        local_t2p_l3709_2d377a3025_91 = value_91
        value_93 = local_t2p_l3709_2d377a3025_91
        value_94 = "write"
        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
        value_96 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_93, value_95, True)
        local_t2p_l3710_0ba0b3652c_96 = value_96
        value_98 = local_t2p_l3709_2d377a3025_91
        value_99 = local_t2p_l3710_0ba0b3652c_96
        value_100 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_98, value_99, True)
        local_t2p_l3711_16f2f53b3b_100 = value_100
        value_102 = local_t2p_l3711_16f2f53b3b_100
        value_103 = local_t2p_l3709_2d377a3025_91
        value_104 = local_t2p_l3710_0ba0b3652c_96
        value_105 = "};"
        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
        value_107 = _Cell(value_106)
        value_108 = _Vector([value_107], 1)
        local_t2p_l3712_0de46df8c1_108 = _Cell(value_108)
        value_110 = local_t2p_l3712_0de46df8c1_108
        value_111 = value_110
        value_112 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_102, value_103, value_104, value_111, True)
        value_113 = value_112
        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_114
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fd2f9a1e64 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fd2f9a1e64(state, local_t2p_l3719_cfd931711f_0, local_t2p_l3720_1b1450e5c8_1, local_t2p_l3721_142ef24494_2, local_t2p_l3722_5c14e8ee6e_3, local_t2p_l3723_a1300b7e6f_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fd2f9a1e64"
    if not _by_value:
        local_t2p_l3719_cfd931711f_0 = local_t2p_l3719_cfd931711f_0._value if not local_t2p_l3719_cfd931711f_0._state else local_t2p_l3719_cfd931711f_0.get()
        local_t2p_l3723_a1300b7e6f_4 = local_t2p_l3723_a1300b7e6f_4._value if not local_t2p_l3723_a1300b7e6f_4._state else local_t2p_l3723_a1300b7e6f_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd2f9a1e64, unit_116b1926e7a0, unit_232313f05355, unit_2fd2b32da27f, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd2f9a1e64:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_6 as unit_116b1926e7a0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd2f9a1e64 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fakePayload", False, True)
        local_t2p_l3724_aeb2fec6c3_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
        local_t2p_l3725_272d9ce349_8 = value_8
        value_10 = local_t2p_l3724_aeb2fec6c3_6
        value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l3726_9d3c5b6680_11 = value_11
        value_13 = local_t2p_l3726_9d3c5b6680_11
        value_14 = local_t2p_l3723_a1300b7e6f_4
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "value", value_14, True)
        value_16 = local_t2p_l3726_9d3c5b6680_11
        value_17 = _Vector([], 0)
        local_t2p_l3727_18fc6cadb8_17 = _Cell(value_17)
        value_19 = local_t2p_l3727_18fc6cadb8_17
        value_20 = value_19
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_20, True)
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_16, "issues", value_21, True)
        value_23 = local_t2p_l3726_9d3c5b6680_11
        def value_24():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_a95f8f6912(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_24()
            return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_a95f8f6912, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_a95f8f6912), (state, ))
        value_25 = value_24()
        value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:25132", "pushIssue", 1.0, "function pushIssue(issue) {\n    this.issues.push(issue);\n}", True, True, value_25, True)
        value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_23, "addIssue", value_26, True)
        value_28 = local_t2p_l3726_9d3c5b6680_11
        value_29 = value_28
        value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_29, True)
        value_31 = local_t2p_l3725_272d9ce349_8
        value_32 = local_t2p_l3719_cfd931711f_0
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32, True)
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_35 = local_t2p_l3723_a1300b7e6f_4
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l3724_aeb2fec6c3_6
        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37, True)
        value_39 = _Cell(value_38)
        value_40 = _Vector([value_36, value_39], 2)
        local_t2p_l3728_b228c706fa_40 = _Cell(value_40)
        value_42 = local_t2p_l3728_b228c706fa_40
        value_43 = value_42
        value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_33, value_34, value_43, "transformFn", True, True)
        value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_31, value_44, True)
        value_46 = local_t2p_l3725_272d9ce349_8
        value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46, True)
        value_48 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
        value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_47, value_48, True)
        value_50 = value_49
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_51, True)
        if value_52:
            value_53 = state.global____npm_cache_packages_e149b34141797f1bdf_0f80d51e97
            value_53 = value_53._value if not value_53._state else value_53.get()
            value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_53, "INVALID", True)
            return value_54
        else:
            pass
        value_55 = local_t2p_l3724_aeb2fec6c3_6
        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55, True)
        value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_56, "issues", True)
        value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_57, "length", True)
        value_59 = 0.0
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_59,))
        value_61 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_58, value_60, True)
        value_62 = value_61
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_62,))
        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_63, True)
        if value_64:
            value_66 = local_t2p_l3725_272d9ce349_8
            value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66, True)
            value_65 = value_67
        else:
            value_68 = state.global____npm_cache_packages_e149b34141797f1bdf_0f80d51e97
            value_68 = value_68._value if not value_68._state else value_68.get()
            value_69 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_68, "INVALID", True)
            value_65 = value_69
        return value_65
        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_70
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f0e64d67d6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f0e64d67d6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f0e64d67d6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f0e64d67d6, unit_2fd2b32da27f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f0e64d67d6:
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f0e64d67d6 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_0f80d51e97
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4148383b61 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4148383b61(state, local_t2p_l3799_11c504223d_0, local_t2p_l3800_3cfd08c112_1, local_t2p_l3801_67aa01617e_2, local_t2p_l3802_9a035e759e_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4148383b61"
    if not _by_value:
        local_t2p_l3799_11c504223d_0 = local_t2p_l3799_11c504223d_0._value if not local_t2p_l3799_11c504223d_0._state else local_t2p_l3799_11c504223d_0.get()
        local_t2p_l3800_3cfd08c112_1 = local_t2p_l3800_3cfd08c112_1._value if not local_t2p_l3800_3cfd08c112_1._state else local_t2p_l3800_3cfd08c112_1.get()
        local_t2p_l3802_9a035e759e_3 = local_t2p_l3802_9a035e759e_3._value if not local_t2p_l3802_9a035e759e_3._state else local_t2p_l3802_9a035e759e_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4148383b61, unit_444b26dc5b65, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4148383b61:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_b as unit_444b26dc5b65
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4148383b61 = True
    try:
        value_5 = local_t2p_l3800_3cfd08c112_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l3802_9a035e759e_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3799_11c504223d_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l3802_9a035e759e_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l3802_9a035e759e_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_8df311c3e3(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f9e77e3fbe = False
def fn____npm_cache_packages_e149b34141797f1bdf_f9e77e3fbe(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f9e77e3fbe"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9e77e3fbe, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9e77e3fbe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9e77e3fbe = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_4148383b61(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_4148383b61, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_4148383b61), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:2747", "compile", 2.0, "function compile(schema, options) {\n    try {\n        const parser = compileFn(schema);\n        const clone = withParser(schema, parser);\n        // withParser leaves the parser as its own validator; the generated assert-only variant is better when we have one\n        clone._zod.bag.validator = compileValidator(schema, parser);\n        return clone;\n    }\n    catch (err) {\n        if (options?.strict)\n            throw err;\n        // a schema we can't compile still has to work, so hand it back untouched on the runtime parser — the same silent fallback global mode already does\n        return schema;\n    }\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_94dee4a443 = False
def fn____npm_cache_packages_e149b34141797f1bdf_94dee4a443(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_94dee4a443"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_94dee4a443, unit_73e301235121, unit_b0a1f694f5e0
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_94dee4a443:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_1 as unit_b0a1f694f5e0
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_94dee4a443 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_4586195d40(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_4586195d40, invoke, clone, state._function_code(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_4586195d40), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:3950", "withParser", 2.0, "function withParser(schema, parser) {\n    // generated code never receives the parse context, so only the runtime can close a reference cycle; compileFn refuses these too\n    if (isRecursiveSchema(schema)) {\n        throw new ZodCompileUnsupportedError(\"a schema whose subtree contains a reference cycle\");\n    }\n    const clone = util.clone(schema);\n    // Capture the source-of-truth runtime eagerly. If schema._zod.run is itself a shim installed by global-mode (`__originalRun` set), unwrap past it. Otherwise capturing the live property lazily would let a later self- replacement of schema._zod.run feed our wrapper back into itself.\n    const liveRun = schema._zod.run;\n    const originalRun = liveRun.__originalRun ?? liveRun;\n    // Delegate to the *original* schema's run on bypass/fallback, not the clone's. The original closed over its own `inst` at construction time, and issue payloads use that reference to derive things like the class name for `z.instanceof(Test)`; calling the clone's freshly-initialized run would push issues with `inst === clone` and diverge from the original schema's error messages.\n    const wrapped = (payload, ctx) => {\n        if (ctx?.async ||\n            ctx?.direction === \"backward\" ||\n            ctx?.skipChecks ||\n            ctx?.[FALLBACK_FLAG]) {\n            return originalRun(payload, ctx);\n        }\n        // A memoized back-edge: only the runtime can close a reference cycle, and a transform on one must raise $ZodCyclicError from its own parse.\n        if (ctx && isBackEdge(ctx, payload.value)) {\n            return originalRun(payload, ctx);\n        }\n        const out = parser(payload.value);\n        if (out !== INVALID) {\n            payload.value = out;\n            return payload;\n        }\n        // Mark this parse as runtime-driven: under global mode every nested schema carries its own compiled wrapper, and without the flag the parent's runtime fallback re-enters each child's fast path, running user callbacks a third time on invalid input.\n        if (ctx)\n            ctx[FALLBACK_FLAG] = true;\n        return originalRun(payload, ctx);\n    };\n    // Let later compiles of (or through) this run unwrap to the true runtime — both the global shim and repeated z.compile calls rely on this. The bag also carries the parser and the validator, so the standalone validate can skip the payload and wrapper on the happy path.\n    wrapped.__originalRun = originalRun;\n    clone._zod.bag.fallbackRun = originalRun;\n    // a supplied parser answers `validate` too: one implementation means parse and validate cannot disagree, and its undefined `definite` keeps the runtime re-parse on every rejection\n    clone._zod.bag.validator = parser;\n    clone._zod.run = wrapped;\n    // The fast parse/safeParse closures fall back through the source schema's methods. If the source is shim- or wrapper-managed, those methods route into a compiled run and would execute user callbacks a third time on invalid input — the plain method → wrapper path is exactly 2x, so skip.\n    if (!liveRun.__originalRun)\n        installCompiledUserMethods(clone, schema, parser);\n    return clone;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8d00fa4e3c = False
def fn____npm_cache_packages_e149b34141797f1bdf_8d00fa4e3c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8d00fa4e3c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8d00fa4e3c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8d00fa4e3c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8d00fa4e3c = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "FALLBACK_FLAG", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
