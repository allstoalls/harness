# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_719833f874 = False
def fn____npm_cache_packages_e149b34141797f1bdf_719833f874(state, local_t2p_l192_b4c235048b_0, local_t2p_l193_447a231ebb_1, local_t2p_l194_cfeac37c04_2, local_t2p_l195_c327a541d6_3, local_t2p_l196_c7afb23433_4, local_t2p_l197_205f8a75d2_5, local_t2p_l198_da5bf2b888_6, local_t2p_l199_7c77063e68_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_719833f874"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_719833f874, unit_232313f05355, unit_2fd2b32da27f, unit_444b26dc5b65, unit_51fda80c043a, unit_67ea2f6cc884, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_719833f874:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_b as unit_444b26dc5b65
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_719833f874 = True
    with state._heap.frame(state, (local_t2p_l192_b4c235048b_0, local_t2p_l193_447a231ebb_1, local_t2p_l194_cfeac37c04_2, local_t2p_l195_c327a541d6_3, local_t2p_l196_c7afb23433_4, local_t2p_l197_205f8a75d2_5, local_t2p_l198_da5bf2b888_6, local_t2p_l199_7c77063e68_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_9 = local_t2p_l199_7c77063e68_7.get()
                        local_t2p_l200_41909c15b8_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l200_41909c15b8_9)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l200_41909c15b8_9
                    value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_12)
                    value_13 = _storage._equal_e18b50ad06c684(value_11, value_12)
                    if value_13:
                        value_15 = True
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_14 = value_16
                    else:
                        value_17 = local_t2p_l200_41909c15b8_9
                        value_14 = value_17
                    value_18 = _roots.keep(value_14)
                local_t2p_l201_6cec617665_18 = value_18
                _roots.scopes[-1].append(local_t2p_l201_6cec617665_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = _Cell("contentLen")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l202_29620d5fd4_22 = _roots.bind(_Cell(value_22))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = _Cell("constantCount")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l203_4e0e49947a_26 = _roots.bind(_Cell(value_26))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = _Cell("constantCounter")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(False)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l204_5d2babe075_30 = _roots.bind(_Cell(value_30))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = _Cell("varCounter")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(False)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                local_t2p_l205_1523613f66_34 = _roots.bind(_Cell(value_34))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l202_29620d5fd4_22.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l195_c327a541d6_3.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("content")
                _stmt_stack[-1].append(value_40)
                value_41 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("length")
                _stmt_stack[-1].append(value_43)
                value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_37, value_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l203_4e0e49947a_26.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l196_c7afb23433_4.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("constants")
                _stmt_stack[-1].append(value_51)
                value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_50, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("size")
                _stmt_stack[-1].append(value_54)
                value_55 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_53, value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_48, value_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = local_t2p_l204_5d2babe075_30.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l196_c7afb23433_4.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell("constantCounter")
                _stmt_stack[-1].append(value_62)
                value_63 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_61, value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_59, value_64)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_66 = local_t2p_l205_1523613f66_34.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l196_c7afb23433_4.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell("varCounter")
                _stmt_stack[-1].append(value_70)
                value_71 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_69, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_67, value_72)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_74 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_76 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:34243")
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell("generateCheck")
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(4.0)
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell("function generateCheck(doc, ctx, schema, accessor, needsValue = true) {\n    const def = schema._zod.def;\n    const type = def.type;\n    // A coercing schema would compile to the bare type test and reject what it should convert; inside a union that reads as a rejected branch, so refuse at codegen.\n    if (def.coerce) {\n        throw new ZodCompileUnsupportedError(`coercion (z.coerce.${type}())`);\n    }\n    // A node builds its output when its caller reads one, or when it carries checks of its own, since a check reads what was built. One polarity for the whole walk: this is what the node does, and it is what its children are told they need.\n    const buildsValue = needsValue || !!def.checks?.length;\n    let typeAccessor;\n    switch (type) {\n        case \"string\":\n            typeAccessor = generateStringCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"number\":\n            typeAccessor = generateNumberCheck(doc, schema, accessor);\n            break;\n        case \"boolean\":\n            typeAccessor = generateBooleanCheck(doc, accessor);\n            break;\n        case \"bigint\":\n            typeAccessor = generateBigIntCheck(doc, schema, accessor);\n            break;\n        case \"symbol\":\n            typeAccessor = generateSymbolCheck(doc, accessor);\n            break;\n        case \"undefined\":\n            typeAccessor = generateUndefinedCheck(doc, accessor);\n            break;\n        case \"null\":\n            typeAccessor = generateNullCheck(doc, accessor);\n            break;\n        case \"any\":\n        case \"unknown\":\n            // No check needed - pass through\n            typeAccessor = accessor;\n            break;\n        case \"never\":\n            doc.write(\"return INVALID;\");\n            typeAccessor = accessor;\n            break;\n        case \"void\":\n            typeAccessor = generateVoidCheck(doc, accessor);\n            break;\n        case \"nan\":\n            typeAccessor = generateNaNCheck(doc, accessor);\n            break;\n        case \"date\":\n            typeAccessor = generateDateCheck(doc, accessor);\n            break;\n        case \"object\":\n            typeAccessor = generateObjectCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"optional\":\n            typeAccessor = generateOptionalCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"nullable\":\n            typeAccessor = generateNullableCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"array\":\n            typeAccessor = generateArrayCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"literal\":\n            typeAccessor = generateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"enum\":\n            typeAccessor = generateEnumCheck(doc, ctx, schema, accessor);\n            break;\n        case \"readonly\": {\n            const innerOut = generateWrapperCheck(doc, ctx, schema, accessor);\n            // Runtime freezes the parsed value (schemas.ts handleReadonlyResult).\n            const frozenVar = newVar(ctx);\n            doc.write(`const ${frozenVar} = Object.freeze(${innerOut});`);\n            typeAccessor = frozenVar;\n            break;\n        }\n        case \"success\":\n            // Runtime output is `issues.length === 0`. The fast path only reaches\n            // here when the inner check passed (failure returns INVALID and the\n            // runtime fallback reproduces the inner issues), so the output is\n            // always `true`.\n            generateWrapperCheck(doc, ctx, schema, accessor);\n            typeAccessor = \"true\";\n            break;\n        case \"default\":\n        case \"prefault\":\n            typeAccessor = generateDefaultCheck(doc, ctx, schema, accessor);\n            break;\n        case \"nonoptional\":\n            typeAccessor = generateNonOptionalCheck(doc, ctx, schema, accessor);\n            break;\n        case \"tuple\":\n            typeAccessor = generateTupleCheck(doc, ctx, schema, accessor);\n            break;\n        case \"union\":\n            typeAccessor = generateUnionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"intersection\":\n            typeAccessor = generateIntersectionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"record\":\n            typeAccessor = generateRecordCheck(doc, ctx, schema, accessor);\n            break;\n        case \"map\":\n            typeAccessor = generateMapCheck(doc, ctx, schema, accessor);\n            break;\n        case \"set\":\n            typeAccessor = generateSetCheck(doc, ctx, schema, accessor);\n            break;\n        case \"file\":\n            typeAccessor = generateFileCheck(doc, accessor);\n            break;\n        case \"template_literal\":\n            typeAccessor = generateTemplateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"lazy\":\n            typeAccessor = generateLazyCheck(doc, ctx, schema, accessor);\n            break;\n        case \"pipe\":\n            typeAccessor = generatePipeCheck(doc, ctx, schema, accessor);\n            break;\n        case \"custom\":\n            typeAccessor = generateCustomCheck(doc, ctx, schema, accessor);\n            break;\n        case \"transform\":\n            typeAccessor = generateTransformCheck(doc, ctx, schema, accessor);\n            break;\n        case \"catch\":\n            typeAccessor = generateCatchCheck(doc, ctx, schema, accessor);\n            break;\n        default: {\n            void type;\n            throw new ZodCompileUnsupportedError(`schema type ${type}`);\n        }\n    }\n    // a node that built nothing has no checks to run: not building requires an empty check list\n    if (typeAccessor === null)\n        return null;\n    // Generate checks after the type-specific validation (may transform value)\n    return generateChecks(doc, ctx, schema, typeAccessor);\n}")
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(True)
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(True)
                            _stmt_stack[-1].append(value_81)
                            def value_82():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_82()
                                return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d), (state, ))
                            value_83 = _roots.keep(value_82())
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_76, value_77, value_78, value_79, value_80, value_81, value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            with _roots.heap.scope_context:
                                try:
                                    value_89 = local_t2p_l195_c327a541d6_3.get()
                                    value_90 = _Cell(value_89)
                                    value_91 = local_t2p_l196_c7afb23433_4.get()
                                    value_92 = _Cell(value_91)
                                    value_93 = local_t2p_l197_205f8a75d2_5.get()
                                    value_94 = _Cell(value_93)
                                    value_95 = local_t2p_l198_da5bf2b888_6.get()
                                    value_96 = _Cell(value_95)
                                    value_97 = local_t2p_l201_6cec617665_18
                                    value_98 = _Cell(value_97)
                                    value_99 = _Vector([value_90, value_92, value_94, value_96, value_98], 5)
                                    local_t2p_l206_5d7f623191_99 = _roots.bind(_Cell(value_99))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_101 = _roots.keep(local_t2p_l206_5d7f623191_99)
                                value_102 = value_101
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell("generateCheck")
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell(True)
                            _stmt_stack[-1].append(value_105)
                            value_106 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_86, value_88, value_103, value_104, value_105)
                            _stmt_stack[-1].append(value_106)
                            raise _Return(value_106)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_75:
                        if value_75.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l207_f203ca8f52_106 = _roots.bind(_Cell(value_75.value))
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_108 = local_t2p_l207_f203ca8f52_106.get()
                                            _stmt_stack[-1].append(value_108)
                                            value_109 = _Cell(value_108)
                                            _stmt_stack[-1].append(value_109)
                                            value_110 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb.get()
                                            _stmt_stack[-1].append(value_110)
                                            value_111 = _Cell(value_110)
                                            _stmt_stack[-1].append(value_111)
                                            value_112 = _Cell("ZodCompileUnsupportedError")
                                            _stmt_stack[-1].append(value_112)
                                            value_113 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_111, value_112)
                                            _stmt_stack[-1].append(value_113)
                                            value_114 = _Cell(value_113)
                                            _stmt_stack[-1].append(value_114)
                                            value_115 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_109, value_114)
                                            value_116 = value_115
                                            value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_116,))
                                            _stmt_stack[-1].append(value_117)
                                            value_118 = _Cell(value_117)
                                            _stmt_stack[-1].append(value_118)
                                            value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_118)
                                            value_120 = not (value_119)
                                            value_121 = value_120
                                            value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_121,))
                                            _stmt_stack[-1].append(value_122)
                                            local_t2p_l208_22c452a454_122 = value_122
                                            _roots.scopes[-1].append(local_t2p_l208_22c452a454_122)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_124 = local_t2p_l208_22c452a454_122
                                        value_125 = _Cell(value_124)
                                        _stmt_stack[-1].append(value_125)
                                        value_126 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_125)
                                        if value_126:
                                            value_128 = local_t2p_l208_22c452a454_122
                                            value_127 = value_128
                                        else:
                                            value_129 = local_t2p_l207_f203ca8f52_106.get()
                                            _stmt_stack[-1].append(value_129)
                                            value_130 = _Cell(value_129)
                                            _stmt_stack[-1].append(value_130)
                                            value_131 = _Cell("islandable")
                                            _stmt_stack[-1].append(value_131)
                                            value_132 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_130, value_131)
                                            _stmt_stack[-1].append(value_132)
                                            value_133 = _Cell(value_132)
                                            _stmt_stack[-1].append(value_133)
                                            value_134 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_133)
                                            value_135 = not (value_134)
                                            value_136 = value_135
                                            value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_136,))
                                            _stmt_stack[-1].append(value_137)
                                            value_127 = value_137
                                        value_138 = _roots.keep(value_127)
                                    value_139 = _Cell(value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_139)
                                    if value_140:
                                        def value_141():
                                            _stmt_stack.append([])
                                            try:
                                                value_142 = local_t2p_l207_f203ca8f52_106.get()
                                                _stmt_stack[-1].append(value_142)
                                                raise _Thrown("_exception_e18b50ad06c684", value_142, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_141()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_143 = local_t2p_l195_c327a541d6_3.get()
                                            _stmt_stack[-1].append(value_143)
                                            value_144 = _Cell(value_143)
                                            _stmt_stack[-1].append(value_144)
                                            value_145 = _Cell("content")
                                            _stmt_stack[-1].append(value_145)
                                            value_146 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_144, value_145)
                                            _stmt_stack[-1].append(value_146)
                                            local_t2p_l209_724b6680cc_146 = _roots.bind(_Cell(value_146))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_148 = "length"
                                            value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_148,))
                                            local_t2p_l210_0f00f135c2_149 = _roots.bind(_Cell(value_149))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_151():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_152 = local_t2p_l202_29620d5fd4_22.get()
                                                    _stmt_stack[-1].append(value_152)
                                                    value_153 = _Cell(value_152)
                                                    _stmt_stack[-1].append(value_153)
                                                    value_154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_153)
                                                    _stmt_stack[-1].append(value_154)
                                                    local_t2p_l211_804722c2e7_154 = value_154
                                                    _roots.scopes[-1].append(local_t2p_l211_804722c2e7_154)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_156 = local_t2p_l209_724b6680cc_146.get()
                                                    _stmt_stack[-1].append(value_156)
                                                    value_157 = _Cell(value_156)
                                                    _stmt_stack[-1].append(value_157)
                                                    value_158 = local_t2p_l210_0f00f135c2_149.get()
                                                    _stmt_stack[-1].append(value_158)
                                                    value_159 = _Cell(value_158)
                                                    _stmt_stack[-1].append(value_159)
                                                    value_160 = local_t2p_l211_804722c2e7_154
                                                    value_161 = _Cell(value_160)
                                                    _stmt_stack[-1].append(value_161)
                                                    value_162 = _Cell(True)
                                                    _stmt_stack[-1].append(value_162)
                                                    value_163 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_157, value_159, value_161, value_162)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_164 = local_t2p_l211_804722c2e7_154
                                                value_165 = value_164
                                            return value_165
                                        value_166 = _roots.keep(value_151())
                                        value_167 = value_166
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_168 = local_t2p_l196_c7afb23433_4.get()
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = _Cell(value_168)
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = _Cell("constants")
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_169, value_170)
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = _Cell(value_171)
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = _Cell("size")
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_172, value_173)
                                    _stmt_stack[-1].append(value_174)
                                    value_175 = _Cell(value_174)
                                    _stmt_stack[-1].append(value_175)
                                    value_176 = local_t2p_l203_4e0e49947a_26.get()
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = _Cell(value_176)
                                    _stmt_stack[-1].append(value_177)
                                    value_178 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_177)
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = _Cell(value_178)
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = _Cell("Gt")
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_175, value_179, value_180)
                                    value_182 = value_181
                                    value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_182,))
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = _Cell(value_183)
                                    _stmt_stack[-1].append(value_184)
                                    value_185 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_184)
                                    if value_185:
                                        def value_186():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_187 = _Cell("trailing")
                                                    _stmt_stack[-1].append(value_187)
                                                    value_188 = _Cell(False)
                                                    _stmt_stack[-1].append(value_188)
                                                    value_189 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_187, value_188)
                                                    _stmt_stack[-1].append(value_189)
                                                    local_t2p_l212_c44a312e45_189 = value_189
                                                    _roots.scopes[-1].append(local_t2p_l212_c44a312e45_189)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_191 = local_t2p_l212_c44a312e45_189
                                                    value_192 = _Cell(value_191)
                                                    _stmt_stack[-1].append(value_192)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_193 = _Cell("Array")
                                                                    _stmt_stack[-1].append(value_193)
                                                                    value_194 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_194)
                                                                    value_195 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_193, value_194)
                                                                    _stmt_stack[-1].append(value_195)
                                                                    local_t2p_l213_82c75efeee_195 = value_195
                                                                    _roots.scopes[-1].append(local_t2p_l213_82c75efeee_195)
                                                                with _roots.heap.statement_context:
                                                                    value_197 = local_t2p_l213_82c75efeee_195
                                                                    value_198 = _Cell(value_197)
                                                                    _stmt_stack[-1].append(value_198)
                                                                    value_199 = "from"
                                                                    value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_199,))
                                                                    _stmt_stack[-1].append(value_200)
                                                                    value_201 = _Cell(value_200)
                                                                    _stmt_stack[-1].append(value_201)
                                                                    value_202 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_198, value_201)
                                                                    _stmt_stack[-1].append(value_202)
                                                                    local_t2p_l214_0cab2ba1c0_202 = value_202
                                                                    _roots.scopes[-1].append(local_t2p_l214_0cab2ba1c0_202)
                                                                with _roots.heap.statement_context:
                                                                    value_204 = local_t2p_l213_82c75efeee_195
                                                                    value_205 = _Cell(value_204)
                                                                    _stmt_stack[-1].append(value_205)
                                                                    value_206 = local_t2p_l214_0cab2ba1c0_202
                                                                    value_207 = _Cell(value_206)
                                                                    _stmt_stack[-1].append(value_207)
                                                                    value_208 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_205, value_207)
                                                                    _stmt_stack[-1].append(value_208)
                                                                    local_t2p_l215_d22d0faa12_208 = value_208
                                                                    _roots.scopes[-1].append(local_t2p_l215_d22d0faa12_208)
                                                                value_210 = local_t2p_l215_d22d0faa12_208
                                                                value_211 = _Cell(value_210)
                                                                _stmt_stack[-1].append(value_211)
                                                                value_212 = local_t2p_l213_82c75efeee_195
                                                                value_213 = _Cell(value_212)
                                                                _stmt_stack[-1].append(value_213)
                                                                value_214 = local_t2p_l214_0cab2ba1c0_202
                                                                value_215 = _Cell(value_214)
                                                                _stmt_stack[-1].append(value_215)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_216 = local_t2p_l196_c7afb23433_4.get()
                                                                                _stmt_stack[-1].append(value_216)
                                                                                value_217 = _Cell(value_216)
                                                                                _stmt_stack[-1].append(value_217)
                                                                                value_218 = _Cell("constants")
                                                                                _stmt_stack[-1].append(value_218)
                                                                                value_219 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_217, value_218)
                                                                                _stmt_stack[-1].append(value_219)
                                                                                local_t2p_l216_8c17a7d239_219 = value_219
                                                                                _roots.scopes[-1].append(local_t2p_l216_8c17a7d239_219)
                                                                            with _roots.heap.statement_context:
                                                                                value_221 = local_t2p_l216_8c17a7d239_219
                                                                                value_222 = _Cell(value_221)
                                                                                _stmt_stack[-1].append(value_222)
                                                                                value_223 = "keys"
                                                                                value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_223,))
                                                                                _stmt_stack[-1].append(value_224)
                                                                                value_225 = _Cell(value_224)
                                                                                _stmt_stack[-1].append(value_225)
                                                                                value_226 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_222, value_225)
                                                                                _stmt_stack[-1].append(value_226)
                                                                                local_t2p_l217_b4ca42f6f8_226 = value_226
                                                                                _roots.scopes[-1].append(local_t2p_l217_b4ca42f6f8_226)
                                                                            with _roots.heap.statement_context:
                                                                                value_228 = local_t2p_l216_8c17a7d239_219
                                                                                value_229 = _Cell(value_228)
                                                                                _stmt_stack[-1].append(value_229)
                                                                                value_230 = local_t2p_l217_b4ca42f6f8_226
                                                                                value_231 = _Cell(value_230)
                                                                                _stmt_stack[-1].append(value_231)
                                                                                value_232 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_229, value_231)
                                                                                _stmt_stack[-1].append(value_232)
                                                                                local_t2p_l218_d0778f7314_232 = value_232
                                                                                _roots.scopes[-1].append(local_t2p_l218_d0778f7314_232)
                                                                            value_234 = local_t2p_l218_d0778f7314_232
                                                                            value_235 = _Cell(value_234)
                                                                            _stmt_stack[-1].append(value_235)
                                                                            value_236 = local_t2p_l216_8c17a7d239_219
                                                                            value_237 = _Cell(value_236)
                                                                            _stmt_stack[-1].append(value_237)
                                                                            value_238 = local_t2p_l217_b4ca42f6f8_226
                                                                            value_239 = _Cell(value_238)
                                                                            _stmt_stack[-1].append(value_239)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_240 = _Vector([], 0)
                                                                                    local_t2p_l219_02df5149c4_240 = _roots.bind(_Cell(value_240))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_242 = _roots.keep(local_t2p_l219_02df5149c4_240)
                                                                                value_243 = value_242
                                                                            value_244 = _Cell(value_243)
                                                                            _stmt_stack[-1].append(value_244)
                                                                            value_245 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_235, value_237, value_239, value_244)
                                                                            _stmt_stack[-1].append(value_245)
                                                                            value_246 = value_245
                                                                        value_247 = _Cell(value_246)
                                                                        _stmt_stack[-1].append(value_247)
                                                                        value_248 = _roots.keep(_Vector([value_247], 1))
                                                                        local_t2p_l220_e44eb8cb0e_248 = _roots.bind(_Cell(value_248))
                                                                    value_250 = _roots.keep(local_t2p_l220_e44eb8cb0e_248)
                                                                    value_251 = value_250
                                                                value_252 = _Cell(value_251)
                                                                _stmt_stack[-1].append(value_252)
                                                                value_253 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_211, value_213, value_215, value_252)
                                                                _stmt_stack[-1].append(value_253)
                                                                value_254 = value_253
                                                            local_t2p_l221_d6c300ab65_254 = value_254
                                                            _roots.scopes[-1].append(local_t2p_l221_d6c300ab65_254)
                                                        with _roots.heap.statement_context:
                                                            value_256 = local_t2p_l221_d6c300ab65_254
                                                            value_257 = _Cell(value_256)
                                                            _stmt_stack[-1].append(value_257)
                                                            value_258 = "slice"
                                                            value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_258,))
                                                            _stmt_stack[-1].append(value_259)
                                                            value_260 = _Cell(value_259)
                                                            _stmt_stack[-1].append(value_260)
                                                            value_261 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_257, value_260)
                                                            _stmt_stack[-1].append(value_261)
                                                            local_t2p_l222_6f0d581dde_261 = value_261
                                                            _roots.scopes[-1].append(local_t2p_l222_6f0d581dde_261)
                                                        with _roots.heap.statement_context:
                                                            value_263 = local_t2p_l221_d6c300ab65_254
                                                            value_264 = _Cell(value_263)
                                                            _stmt_stack[-1].append(value_264)
                                                            value_265 = local_t2p_l222_6f0d581dde_261
                                                            value_266 = _Cell(value_265)
                                                            _stmt_stack[-1].append(value_266)
                                                            value_267 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_264, value_266)
                                                            _stmt_stack[-1].append(value_267)
                                                            local_t2p_l223_5ab93ccfa9_267 = value_267
                                                            _roots.scopes[-1].append(local_t2p_l223_5ab93ccfa9_267)
                                                        value_269 = local_t2p_l223_5ab93ccfa9_267
                                                        value_270 = _Cell(value_269)
                                                        _stmt_stack[-1].append(value_270)
                                                        value_271 = local_t2p_l221_d6c300ab65_254
                                                        value_272 = _Cell(value_271)
                                                        _stmt_stack[-1].append(value_272)
                                                        value_273 = local_t2p_l222_6f0d581dde_261
                                                        value_274 = _Cell(value_273)
                                                        _stmt_stack[-1].append(value_274)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_275 = local_t2p_l203_4e0e49947a_26.get()
                                                                _stmt_stack[-1].append(value_275)
                                                                value_276 = _Cell(value_275)
                                                                _stmt_stack[-1].append(value_276)
                                                                value_277 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_276)
                                                                _stmt_stack[-1].append(value_277)
                                                                value_278 = _Cell(value_277)
                                                                _stmt_stack[-1].append(value_278)
                                                                value_279 = _roots.keep(_Vector([value_278], 1))
                                                                local_t2p_l224_cf6aece5de_279 = _roots.bind(_Cell(value_279))
                                                            value_281 = _roots.keep(local_t2p_l224_cf6aece5de_279)
                                                            value_282 = value_281
                                                        value_283 = _Cell(value_282)
                                                        _stmt_stack[-1].append(value_283)
                                                        value_284 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_270, value_272, value_274, value_283)
                                                        _stmt_stack[-1].append(value_284)
                                                        value_285 = value_284
                                                    value_286 = _Cell(value_285)
                                                    _stmt_stack[-1].append(value_286)
                                                    value_287 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_192, value_286)
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_288 = local_t2p_l212_c44a312e45_189
                                                            value_289 = _Cell(value_288)
                                                            _stmt_stack[-1].append(value_289)
                                                            value_290 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_289)
                                                            _stmt_stack[-1].append(value_290)
                                                            value_291 = _Cell(value_290)
                                                            _stmt_stack[-1].append(value_291)
                                                            value_292 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_291)
                                                            _stmt_stack[-1].append(value_292)
                                                            local_t2p_l225_a8efe57cb0_292 = _roots.bind(_Cell(value_292))
                                                        with _roots.heap.statement_context:
                                                            value_294 = local_t2p_l225_a8efe57cb0_292.get()
                                                            _stmt_stack[-1].append(value_294)
                                                            value_295 = _Cell(value_294)
                                                            _stmt_stack[-1].append(value_295)
                                                            value_296 = _Cell(0.0)
                                                            _stmt_stack[-1].append(value_296)
                                                            value_297 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_295, value_296)
                                                            local_t2p_l226_6c9e9c148d_297 = value_297
                                                        with _roots.heap.statement_context:
                                                            value_299 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        while True:
                                                                            try:
                                                                                value_301 = local_t2p_l226_6c9e9c148d_297
                                                                                value_302 = value_301 >= 0.0
                                                                                value_303 = value_302
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            if not value_303:
                                                                                break
                                                                            try:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_304 = local_t2p_l225_a8efe57cb0_292.get()
                                                                                        _stmt_stack[-1].append(value_304)
                                                                                        value_305 = _Cell(value_304)
                                                                                        _stmt_stack[-1].append(value_305)
                                                                                        value_306 = local_t2p_l226_6c9e9c148d_297
                                                                                        value_307 = _Cell(value_306)
                                                                                        _stmt_stack[-1].append(value_307)
                                                                                        value_308 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_305, value_307)
                                                                                        _stmt_stack[-1].append(value_308)
                                                                                        local_t2p_l227_2d4d13c241_308 = _roots.bind(_Cell(value_308))
                                                                                    with _roots.heap.statement_context:
                                                                                        def value_310():
                                                                                            nonlocal local_t2p_l226_6c9e9c148d_297
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_311 = local_t2p_l196_c7afb23433_4.get()
                                                                                                    _stmt_stack[-1].append(value_311)
                                                                                                    value_312 = _Cell(value_311)
                                                                                                    _stmt_stack[-1].append(value_312)
                                                                                                    value_313 = _Cell("constants")
                                                                                                    _stmt_stack[-1].append(value_313)
                                                                                                    value_314 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_312, value_313)
                                                                                                    _stmt_stack[-1].append(value_314)
                                                                                                    local_t2p_l228_6a7fb1bc94_314 = value_314
                                                                                                    _roots.scopes[-1].append(local_t2p_l228_6a7fb1bc94_314)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_316 = local_t2p_l228_6a7fb1bc94_314
                                                                                                    value_317 = _Cell(value_316)
                                                                                                    _stmt_stack[-1].append(value_317)
                                                                                                    value_318 = "delete"
                                                                                                    value_319 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_318,))
                                                                                                    _stmt_stack[-1].append(value_319)
                                                                                                    value_320 = _Cell(value_319)
                                                                                                    _stmt_stack[-1].append(value_320)
                                                                                                    value_321 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_317, value_320)
                                                                                                    _stmt_stack[-1].append(value_321)
                                                                                                    local_t2p_l229_5aaa784563_321 = value_321
                                                                                                    _roots.scopes[-1].append(local_t2p_l229_5aaa784563_321)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_323 = local_t2p_l228_6a7fb1bc94_314
                                                                                                    value_324 = _Cell(value_323)
                                                                                                    _stmt_stack[-1].append(value_324)
                                                                                                    value_325 = local_t2p_l229_5aaa784563_321
                                                                                                    value_326 = _Cell(value_325)
                                                                                                    _stmt_stack[-1].append(value_326)
                                                                                                    value_327 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_324, value_326)
                                                                                                    _stmt_stack[-1].append(value_327)
                                                                                                    local_t2p_l230_8e22a7c75d_327 = value_327
                                                                                                    _roots.scopes[-1].append(local_t2p_l230_8e22a7c75d_327)
                                                                                                value_329 = local_t2p_l230_8e22a7c75d_327
                                                                                                value_330 = _Cell(value_329)
                                                                                                _stmt_stack[-1].append(value_330)
                                                                                                value_331 = local_t2p_l228_6a7fb1bc94_314
                                                                                                value_332 = _Cell(value_331)
                                                                                                _stmt_stack[-1].append(value_332)
                                                                                                value_333 = local_t2p_l229_5aaa784563_321
                                                                                                value_334 = _Cell(value_333)
                                                                                                _stmt_stack[-1].append(value_334)
                                                                                                with _roots.heap.scope_context:
                                                                                                    try:
                                                                                                        value_335 = local_t2p_l227_2d4d13c241_308.get()
                                                                                                        value_336 = _Cell(value_335)
                                                                                                        value_337 = _Vector([value_336], 1)
                                                                                                        local_t2p_l231_a364d5672e_337 = _roots.bind(_Cell(value_337))
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    value_339 = _roots.keep(local_t2p_l231_a364d5672e_337)
                                                                                                    value_340 = value_339
                                                                                                value_341 = _Cell(value_340)
                                                                                                _stmt_stack[-1].append(value_341)
                                                                                                value_342 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_330, value_332, value_334, value_341)
                                                                                                _stmt_stack[-1].append(value_342)
                                                                                                value_343 = value_342
                                                                                            return value_343
                                                                                        value_344 = _roots.keep(value_310())
                                                                            except _Continue:
                                                                                pass
                                                                            except _Break:
                                                                                break
                                                                            try:
                                                                                with _roots.heap.statement_context:
                                                                                    value_345 = local_t2p_l225_a8efe57cb0_292.get()
                                                                                    _stmt_stack[-1].append(value_345)
                                                                                    value_346 = _Cell(value_345)
                                                                                    _stmt_stack[-1].append(value_346)
                                                                                    value_347 = local_t2p_l226_6c9e9c148d_297
                                                                                    value_348 = value_347 + 1.0
                                                                                    value_349 = _Cell(value_348)
                                                                                    _stmt_stack[-1].append(value_349)
                                                                                    value_350 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_346, value_349)
                                                                                    local_t2p_l226_6c9e9c148d_297 = value_350
                                                                            except _Continue:
                                                                                continue
                                                                            except _Break:
                                                                                break
                                                                except _Thrown as value_300:
                                                                    if value_300.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l232_30d45adcf1_350 = _roots.bind(_Cell(value_300.value))
                                                                            with _roots.heap.statement_context:
                                                                                value_352 = None
                                                                                try:
                                                                                    try:
                                                                                        def value_354():
                                                                                            nonlocal local_t2p_l226_6c9e9c148d_297
                                                                                            with _roots.heap.statement_context:
                                                                                                value_355 = local_t2p_l225_a8efe57cb0_292.get()
                                                                                                _stmt_stack[-1].append(value_355)
                                                                                                value_356 = _Cell(value_355)
                                                                                                _stmt_stack[-1].append(value_356)
                                                                                                value_357 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_356)
                                                                                        value_354()
                                                                                    except _Thrown as value_353:
                                                                                        if value_353.type_key == "_exception_e18b50ad06c684":
                                                                                            with _roots.heap.scope_context:
                                                                                                local_t2p_l233_e0ea624ee3_357 = _roots.bind(_Cell(value_353.value))
                                                                                        else:
                                                                                            raise
                                                                                except BaseException as value_353:
                                                                                    value_352 = value_353
                                                                                if not isinstance(value_352, (_Exit, _Abort)):
                                                                                    try:
                                                                                        with _Unwinding(state, value_352):
                                                                                            pass
                                                                                    except BaseException as value_353:
                                                                                        value_352 = value_353
                                                                                if value_352 is not None:
                                                                                    raise value_352
                                                                            with _roots.heap.statement_context:
                                                                                value_359 = local_t2p_l232_30d45adcf1_350.get()
                                                                                _stmt_stack[-1].append(value_359)
                                                                                raise _Thrown("_exception_e18b50ad06c684", value_359, True)
                                                                    else:
                                                                        raise
                                                            except BaseException as value_300:
                                                                value_299 = value_300
                                                            if not isinstance(value_299, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_299):
                                                                        with _roots.heap.statement_context:
                                                                            value_360 = local_t2p_l225_a8efe57cb0_292.get()
                                                                            _stmt_stack[-1].append(value_360)
                                                                            value_361 = _Cell(value_360)
                                                                            _stmt_stack[-1].append(value_361)
                                                                            value_362 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_361)
                                                                except BaseException as value_300:
                                                                    value_299 = value_300
                                                            if value_299 is not None:
                                                                raise value_299
                                        value_186()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_363 = local_t2p_l196_c7afb23433_4.get()
                                            local_t2p_l234_99f8724dff_363 = _roots.bind(_Cell(value_363))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_365 = "constantCounter"
                                            value_366 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_365,))
                                            local_t2p_l235_26c22d455c_366 = _roots.bind(_Cell(value_366))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_368():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_369 = local_t2p_l204_5d2babe075_30.get()
                                                    _stmt_stack[-1].append(value_369)
                                                    value_370 = _Cell(value_369)
                                                    _stmt_stack[-1].append(value_370)
                                                    value_371 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_370)
                                                    _stmt_stack[-1].append(value_371)
                                                    local_t2p_l236_fe30b3e5b5_371 = value_371
                                                    _roots.scopes[-1].append(local_t2p_l236_fe30b3e5b5_371)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_373 = local_t2p_l234_99f8724dff_363.get()
                                                    _stmt_stack[-1].append(value_373)
                                                    value_374 = _Cell(value_373)
                                                    _stmt_stack[-1].append(value_374)
                                                    value_375 = local_t2p_l235_26c22d455c_366.get()
                                                    _stmt_stack[-1].append(value_375)
                                                    value_376 = _Cell(value_375)
                                                    _stmt_stack[-1].append(value_376)
                                                    value_377 = local_t2p_l236_fe30b3e5b5_371
                                                    value_378 = _Cell(value_377)
                                                    _stmt_stack[-1].append(value_378)
                                                    value_379 = _Cell(True)
                                                    _stmt_stack[-1].append(value_379)
                                                    value_380 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_374, value_376, value_378, value_379)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_381 = local_t2p_l236_fe30b3e5b5_371
                                                value_382 = value_381
                                            return value_382
                                        value_383 = _roots.keep(value_368())
                                        value_384 = value_383
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_385 = local_t2p_l196_c7afb23433_4.get()
                                            local_t2p_l237_c486ecb3d7_385 = _roots.bind(_Cell(value_385))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_387 = "varCounter"
                                            value_388 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_387,))
                                            local_t2p_l238_82cc8a8f4f_388 = _roots.bind(_Cell(value_388))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_390():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_391 = local_t2p_l205_1523613f66_34.get()
                                                    _stmt_stack[-1].append(value_391)
                                                    value_392 = _Cell(value_391)
                                                    _stmt_stack[-1].append(value_392)
                                                    value_393 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_392)
                                                    _stmt_stack[-1].append(value_393)
                                                    local_t2p_l239_4a1fc9c484_393 = value_393
                                                    _roots.scopes[-1].append(local_t2p_l239_4a1fc9c484_393)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_395 = local_t2p_l237_c486ecb3d7_385.get()
                                                    _stmt_stack[-1].append(value_395)
                                                    value_396 = _Cell(value_395)
                                                    _stmt_stack[-1].append(value_396)
                                                    value_397 = local_t2p_l238_82cc8a8f4f_388.get()
                                                    _stmt_stack[-1].append(value_397)
                                                    value_398 = _Cell(value_397)
                                                    _stmt_stack[-1].append(value_398)
                                                    value_399 = local_t2p_l239_4a1fc9c484_393
                                                    value_400 = _Cell(value_399)
                                                    _stmt_stack[-1].append(value_400)
                                                    value_401 = _Cell(True)
                                                    _stmt_stack[-1].append(value_401)
                                                    value_402 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_396, value_398, value_400, value_401)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_403 = local_t2p_l239_4a1fc9c484_393
                                                value_404 = value_403
                                            return value_404
                                        value_405 = _roots.keep(value_390())
                                        value_406 = value_405
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_407 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:12326")
                                    _stmt_stack[-1].append(value_407)
                                    value_408 = _Cell("emitRuntimeIsland")
                                    _stmt_stack[-1].append(value_408)
                                    value_409 = _Cell(4.0)
                                    _stmt_stack[-1].append(value_409)
                                    value_410 = _Cell("function emitRuntimeIsland(doc, ctx, schema, accessor) {\n    // an islanded child answers INVALID for an async run too, which the interpreter throws for\n    ctx.definite = false;\n    const schemaConst = addConstant(ctx, schema);\n    const runConst = addConstant(ctx, runtimeRun);\n    const outVar = newVar(ctx);\n    doc.write(`const ${outVar} = ${runConst}(${schemaConst}, ${accessor});`);\n    doc.write(`if (${outVar} === INVALID) return INVALID;`);\n    return outVar;\n}")
                                    _stmt_stack[-1].append(value_410)
                                    value_411 = _Cell(True)
                                    _stmt_stack[-1].append(value_411)
                                    value_412 = _Cell(True)
                                    _stmt_stack[-1].append(value_412)
                                    def value_413():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_f04bd33750(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_413()
                                        return _Function(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_f04bd33750, invoke, clone, state._function_code(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_f04bd33750), (state, ))
                                    value_414 = _roots.keep(value_413())
                                    value_415 = _Cell(value_414)
                                    _stmt_stack[-1].append(value_415)
                                    value_416 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_407, value_408, value_409, value_410, value_411, value_412, value_415)
                                    _stmt_stack[-1].append(value_416)
                                    value_417 = _Cell(value_416)
                                    _stmt_stack[-1].append(value_417)
                                    value_418 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_418)
                                    value_419 = _Cell(value_418)
                                    _stmt_stack[-1].append(value_419)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_420 = local_t2p_l195_c327a541d6_3.get()
                                            value_421 = _Cell(value_420)
                                            value_422 = local_t2p_l196_c7afb23433_4.get()
                                            value_423 = _Cell(value_422)
                                            value_424 = local_t2p_l197_205f8a75d2_5.get()
                                            value_425 = _Cell(value_424)
                                            value_426 = local_t2p_l198_da5bf2b888_6.get()
                                            value_427 = _Cell(value_426)
                                            value_428 = _Vector([value_421, value_423, value_425, value_427], 4)
                                            local_t2p_l240_b2de68daa3_428 = _roots.bind(_Cell(value_428))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_430 = _roots.keep(local_t2p_l240_b2de68daa3_428)
                                        value_431 = value_430
                                    value_432 = _Cell(value_431)
                                    _stmt_stack[-1].append(value_432)
                                    value_433 = _Cell("emitRuntimeIsland")
                                    _stmt_stack[-1].append(value_433)
                                    value_434 = _Cell(True)
                                    _stmt_stack[-1].append(value_434)
                                    value_435 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_417, value_419, value_432, value_433, value_434)
                                    _stmt_stack[-1].append(value_435)
                                    raise _Return(value_435)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                        else:
                            raise
                except BaseException as value_75:
                    value_74 = value_75
                if not isinstance(value_74, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_74):
                            pass
                    except BaseException as value_75:
                        value_74 = value_75
                if value_74 is not None:
                    raise value_74
            _stmt_stack.append([])
            try:
                value_436 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_436)
                raise _Return(value_436)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6d7d63488e = False
def fn____npm_cache_packages_e149b34141797f1bdf_6d7d63488e(state, local_t2p_l575_47f4bb310b_0, local_t2p_l576_40d0b7954d_1, local_t2p_l577_ad277bd12b_2, local_t2p_l578_3cf192e1e4_3, local_t2p_l579_5663c96628_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6d7d63488e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d7d63488e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d7d63488e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d7d63488e = True
    with state._heap.frame(state, (local_t2p_l575_47f4bb310b_0, local_t2p_l576_40d0b7954d_1, local_t2p_l577_ad277bd12b_2, local_t2p_l578_3cf192e1e4_3, local_t2p_l579_5663c96628_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l575_47f4bb310b_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("issues")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l580_2e3b90f1e5_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l580_2e3b90f1e5_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l580_2e3b90f1e5_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "push"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l581_a21ccbd132_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l581_a21ccbd132_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l580_2e3b90f1e5_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l581_a21ccbd132_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l582_9d7e92cd4c_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l582_9d7e92cd4c_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l582_9d7e92cd4c_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l580_2e3b90f1e5_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l581_a21ccbd132_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l579_5663c96628_4.get()
                            value_31 = _Cell(value_30)
                            value_32 = _Vector([value_31], 1)
                            local_t2p_l583_86a49d153c_32 = _roots.bind(_Cell(value_32))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l583_86a49d153c_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = value_37
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_39)
                return value_39
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_044e12bc71 = False
def fn____npm_cache_packages_e149b34141797f1bdf_044e12bc71(state, local_t2p_l892_9fa616feda_0, local_t2p_l893_e4f1de5e53_1, local_t2p_l894_2801a66eb1_2, local_t2p_l895_a5e669fba9_3, local_t2p_l896_cb333022e9_4, local_t2p_l897_3dd52b6d85_5, local_t2p_l898_3a443874b5_6, local_t2p_l899_4fde799f57_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_044e12bc71"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_044e12bc71, unit_232313f05355, unit_444b26dc5b65, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_044e12bc71:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_b as unit_444b26dc5b65
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_044e12bc71 = True
    with state._heap.frame(state, (local_t2p_l892_9fa616feda_0, local_t2p_l893_e4f1de5e53_1, local_t2p_l894_2801a66eb1_2, local_t2p_l895_a5e669fba9_3, local_t2p_l896_cb333022e9_4, local_t2p_l897_3dd52b6d85_5, local_t2p_l898_3a443874b5_6, local_t2p_l899_4fde799f57_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_9 = local_t2p_l899_4fde799f57_7.get()
                        local_t2p_l900_89fe1ccc52_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l900_89fe1ccc52_9)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l900_89fe1ccc52_9
                    value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_12)
                    value_13 = _storage._equal_e18b50ad06c684(value_11, value_12)
                    if value_13:
                        value_15 = True
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_14 = value_16
                    else:
                        value_17 = local_t2p_l900_89fe1ccc52_9
                        value_14 = value_17
                    value_18 = _roots.keep(value_14)
                local_t2p_l901_5009d65922_18 = value_18
                _roots.scopes[-1].append(local_t2p_l901_5009d65922_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = _Cell("def")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l902_a41dcfb6d4_22 = value_22
                _roots.scopes[-1].append(local_t2p_l902_a41dcfb6d4_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_24 = local_t2p_l895_a5e669fba9_3.get()
                        local_t2p_l903_d57d2019b6_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l903_d57d2019b6_24)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l903_d57d2019b6_24
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = "write"
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_27, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l904_e7b9d7ae21_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l904_e7b9d7ae21_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l903_d57d2019b6_24
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l904_e7b9d7ae21_31
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_34, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l905_9650a0a178_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l905_9650a0a178_37)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_39 = local_t2p_l905_9650a0a178_37
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l903_d57d2019b6_24
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l904_e7b9d7ae21_31
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_45 = "if (typeof "
                            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = local_t2p_l898_3a443874b5_6.get()
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = " !== \"string\") return INVALID;"
                            value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_51, value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_47, value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _roots.keep(_Vector([value_58], 1))
                            local_t2p_l906_90092b2cc7_59 = _roots.bind(_Cell(value_59))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_61 = _roots.keep(local_t2p_l906_90092b2cc7_59)
                        value_62 = value_61
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_40, value_42, value_44, value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = value_64
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_66 = local_t2p_l902_a41dcfb6d4_22
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l897_3dd52b6d85_5.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell("_zod")
                _stmt_stack[-1].append(value_70)
                value_71 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_69, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("def")
                _stmt_stack[-1].append(value_73)
                value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_72, value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_67, value_75)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_77 = local_t2p_l902_a41dcfb6d4_22
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell("format")
                _stmt_stack[-1].append(value_81)
                value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_80, value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell("undefined")
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(True)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_84, value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_83, value_87)
                value_89 = value_88
                value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_89,))
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_91)
                if value_92:
                    try:
                        value_93 = local_t2p_l898_3a443874b5_6.get()
                        _roots.operands[0].append(value_93)
                        return value_93
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_94 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:28545")
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell("generateStringFormatCheck")
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(4.0)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell("function generateStringFormatCheck(doc, ctx, def, accessor, needsValue = true) {\n    // Some string formats do runtime validation beyond their advertised pattern. For cheap pure utility checks, hoist the runtime function and call it so the fast path stays correct without cloning the utility logic into codegen.\n    const fmt = def.format;\n    if (fmt === \"base64\") {\n        const validator = addConstant(ctx, isValidBase64);\n        doc.write(`if (!${validator}(${accessor})) return INVALID;`);\n        return accessor;\n    }\n    if (fmt === \"base64url\") {\n        const validator = addConstant(ctx, isValidBase64URL);\n        doc.write(`if (!${validator}(${accessor})) return INVALID;`);\n        return accessor;\n    }\n    if (fmt === \"jwt\") {\n        const validator = addConstant(ctx, isValidJWT);\n        const alg = addConstant(ctx, def.alg ?? null);\n        doc.write(`if (!${validator}(${accessor}, ${alg})) return INVALID;`);\n        return accessor;\n    }\n    if (fmt === \"ipv6\") {\n        const validator = addConstant(ctx, isValidIPv6);\n        doc.write(`if (!${validator}(${accessor})) return INVALID;`);\n        return accessor;\n    }\n    if (fmt === \"cidrv6\") {\n        const validator = addConstant(ctx, isValidCIDRv6);\n        doc.write(`if (!${validator}(${accessor})) return INVALID;`);\n        return accessor;\n    }\n    if (fmt === \"credit_card\") {\n        const validator = addConstant(ctx, isValidCreditCard);\n        doc.write(`if (!${validator}(${accessor})) return INVALID;`);\n        return accessor;\n    }\n    if (fmt === \"iban\") {\n        const validator = addConstant(ctx, isValidIBAN);\n        doc.write(`if (!${validator}(${accessor})) return INVALID;`);\n        return accessor;\n    }\n    const formatDef = def;\n    if (fmt === \"url\" ||\n        fmt === \"httpurl\" ||\n        formatDef.normalize ||\n        formatDef.hostname !== undefined ||\n        formatDef.protocol !== undefined) {\n        // Same three predicates the runtime calls, in the same order, so there is no second URL implementation to drift. Which options exist is known now, so the calls the runtime makes conditionally are emitted conditionally instead.\n        const parseConst = addConstant(ctx, validateURL);\n        const defConst = addConstant(ctx, def);\n        const trimVar = newVar(ctx);\n        const urlVar = newVar(ctx);\n        doc.write(`const ${trimVar} = ${accessor}.trim();`);\n        doc.write(`const ${urlVar} = ${parseConst}(${trimVar}, ${defConst});`);\n        doc.write(`if (typeof ${urlVar} === \"number\") return INVALID;`);\n        if (formatDef.hostname !== undefined) {\n            const hostnameConst = addConstant(ctx, urlHostnameOk);\n            doc.write(`if (!${hostnameConst}(${urlVar}, ${defConst}.hostname)) return INVALID;`);\n        }\n        if (formatDef.protocol !== undefined) {\n            const protocolConst = addConstant(ctx, urlProtocolOk);\n            doc.write(`if (!${protocolConst}(${urlVar}, ${defConst}.protocol)) return INVALID;`);\n        }\n        if (!needsValue)\n            return null;\n        const outputVar = newVar(ctx);\n        const outputExpr = formatDef.normalize ? `${urlVar}.href` : `${addConstant(ctx, stripTabAndNewline)}(${trimVar})`;\n        doc.write(`const ${outputVar} = ${outputExpr};`);\n        return outputVar;\n    }\n    // A custom string format carries the predicate the runtime actually calls. Hoist and call it instead of testing `def.pattern`: the two only coincide when the format was built from a RegExp, and relying on that coupling is how supplemental validation gets dropped.\n    const customFn = def.fn;\n    if (customFn) {\n        if (isAsyncFunction(customFn))\n            throw new ZodCompileUnsupportedError(`async string format ${fmt}`);\n        const fnConst = addConstant(ctx, customFn);\n        doc.write(`if (!${fnConst}(${accessor})) return INVALID;`);\n        return accessor;\n    }\n    // Formats whose `pattern` IS the whole check. An allowlist rather than `if (def.pattern)`, because credit_card, base64 and ipv6 carry a shape-only pattern and validate the rest separately.\n    if (PATTERN_IS_COMPLETE.has(fmt) && def.pattern) {\n        const patternConst = addConstant(ctx, def.pattern);\n        doc.write(`${patternConst}.lastIndex = 0;`);\n        doc.write(`if (!${patternConst}.test(${accessor})) return INVALID;`);\n        return accessor;\n    }\n    const format = def.format;\n    switch (format) {\n        case \"regex\":\n            // A regex check with a pattern returned above. Reaching here means there is no pattern to test, and accepting unconditionally would pass every input, so hand the schema back to the runtime.\n            throw new ZodCompileUnsupportedError(\"regex format without a pattern\");\n        case \"lowercase\":\n            doc.write(`if (${accessor} !== ${accessor}.toLowerCase()) return INVALID;`);\n            break;\n        case \"uppercase\":\n            doc.write(`if (${accessor} !== ${accessor}.toUpperCase()) return INVALID;`);\n            break;\n        case \"includes\":\n            doc.write(`if (!${accessor}.includes(${util.esc(def.includes)})) return INVALID;`);\n            break;\n        case \"starts_with\": {\n            const prefix = def.prefix;\n            doc.write(`if (${accessor}.slice(0, ${prefix.length}) !== ${util.esc(prefix)}) return INVALID;`);\n            break;\n        }\n        case \"ends_with\": {\n            const suffix = def.suffix;\n            doc.write(`if (${accessor}.slice(-${suffix.length}) !== ${util.esc(suffix)}) return INVALID;`);\n            break;\n        }\n        default: {\n            void format;\n            throw new ZodCompileUnsupportedError(`string format ${format}`);\n        }\n    }\n    return accessor;\n}")
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(True)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(True)
                _stmt_stack[-1].append(value_99)
                def value_100():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_7089797e74(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_100()
                    return _Function(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_7089797e74, invoke, clone, state._function_code(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_7089797e74), (state, ))
                value_101 = _roots.keep(value_100())
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_94, value_95, value_96, value_97, value_98, value_99, value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_107 = local_t2p_l895_a5e669fba9_3.get()
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = local_t2p_l896_cb333022e9_4.get()
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = local_t2p_l902_a41dcfb6d4_22
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = local_t2p_l898_3a443874b5_6.get()
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = local_t2p_l901_5009d65922_18
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = _roots.keep(_Vector([value_108, value_110, value_114, value_116, value_118], 5))
                        local_t2p_l907_a3437a993c_119 = _roots.bind(_Cell(value_119))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_121 = _roots.keep(local_t2p_l907_a3437a993c_119)
                    value_122 = value_121
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell("generateStringFormatCheck")
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(True)
                _stmt_stack[-1].append(value_125)
                value_126 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_104, value_106, value_123, value_124, value_125)
                _stmt_stack[-1].append(value_126)
                _roots.operands[0].append(value_126)
                return value_126
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_127)
                return value_127
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2a94e47f3a = False
def fn____npm_cache_packages_e149b34141797f1bdf_2a94e47f3a(state, local_t2p_l1288_bb17b16ab2_0, local_t2p_l1289_4acf7b4858_1, local_t2p_l1290_1f4f246d68_2, local_t2p_l1291_6c83bfb5c3_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2a94e47f3a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2a94e47f3a, unit_232313f05355, unit_3096248fcb8f, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2a94e47f3a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_5 as unit_3096248fcb8f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2a94e47f3a = True
    with state._heap.frame(state, (local_t2p_l1288_bb17b16ab2_0, local_t2p_l1289_4acf7b4858_1, local_t2p_l1290_1f4f246d68_2, local_t2p_l1291_6c83bfb5c3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("def")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1292_b7f473c893_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1291_6c83bfb5c3_3.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("_zod")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("def")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("coerce")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_19)
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = True
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_21,))
                        _stmt_stack[-1].append(value_22)
                        raise _Return(value_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l1292_b7f473c893_7.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l1291_6c83bfb5c3_3.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("_zod")
                _stmt_stack[-1].append(value_27)
                value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("def")
                _stmt_stack[-1].append(value_30)
                value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_32)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l1292_b7f473c893_7.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell("type")
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l1293_d1227a5353_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l1293_d1227a5353_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        local_t2p_l1294_54ab7f0ac5_40 = 38
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_42 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_44 = local_t2p_l1294_54ab7f0ac5_40
                                    value_45 = value_44 == 38
                                    value_46 = value_45
                                    if value_45:
                                        value_47 = local_t2p_l1293_d1227a5353_39
                                        value_48 = "any"
                                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = _storage._equal_e18b50ad06c684(value_47, value_49)
                                        value_46 = value_50
                                    if value_46:
                                        def value_51():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_51()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_52 = local_t2p_l1294_54ab7f0ac5_40
                                    value_53 = value_52 == 38
                                    value_54 = value_53
                                    if value_53:
                                        value_55 = local_t2p_l1293_d1227a5353_39
                                        value_56 = "unknown"
                                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = _storage._equal_e18b50ad06c684(value_55, value_57)
                                        value_54 = value_58
                                    if value_54:
                                        def value_59():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 1
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_59()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_60 = local_t2p_l1294_54ab7f0ac5_40
                                    value_61 = value_60 == 38
                                    value_62 = value_61
                                    if value_61:
                                        value_63 = local_t2p_l1293_d1227a5353_39
                                        value_64 = "undefined"
                                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = _storage._equal_e18b50ad06c684(value_63, value_65)
                                        value_62 = value_66
                                    if value_62:
                                        def value_67():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 2
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_67()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_68 = local_t2p_l1294_54ab7f0ac5_40
                                    value_69 = value_68 == 38
                                    value_70 = value_69
                                    if value_69:
                                        value_71 = local_t2p_l1293_d1227a5353_39
                                        value_72 = "void"
                                        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = _storage._equal_e18b50ad06c684(value_71, value_73)
                                        value_70 = value_74
                                    if value_70:
                                        def value_75():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 3
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_75()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_76 = local_t2p_l1294_54ab7f0ac5_40
                                    value_77 = value_76 == 38
                                    value_78 = value_77
                                    if value_77:
                                        value_79 = local_t2p_l1293_d1227a5353_39
                                        value_80 = "default"
                                        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = _storage._equal_e18b50ad06c684(value_79, value_81)
                                        value_78 = value_82
                                    if value_78:
                                        def value_83():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 4
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_83()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_84 = local_t2p_l1294_54ab7f0ac5_40
                                    value_85 = value_84 == 38
                                    value_86 = value_85
                                    if value_85:
                                        value_87 = local_t2p_l1293_d1227a5353_39
                                        value_88 = "prefault"
                                        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_88,))
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = _storage._equal_e18b50ad06c684(value_87, value_89)
                                        value_86 = value_90
                                    if value_86:
                                        def value_91():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 5
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_91()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_92 = local_t2p_l1294_54ab7f0ac5_40
                                    value_93 = value_92 == 38
                                    value_94 = value_93
                                    if value_93:
                                        value_95 = local_t2p_l1293_d1227a5353_39
                                        value_96 = "transform"
                                        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
                                        _stmt_stack[-1].append(value_97)
                                        value_98 = _storage._equal_e18b50ad06c684(value_95, value_97)
                                        value_94 = value_98
                                    if value_94:
                                        def value_99():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 6
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_99()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_100 = local_t2p_l1294_54ab7f0ac5_40
                                    value_101 = value_100 == 38
                                    value_102 = value_101
                                    if value_101:
                                        value_103 = local_t2p_l1293_d1227a5353_39
                                        value_104 = "custom"
                                        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                                        _stmt_stack[-1].append(value_105)
                                        value_106 = _storage._equal_e18b50ad06c684(value_103, value_105)
                                        value_102 = value_106
                                    if value_102:
                                        def value_107():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 7
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_107()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_108 = local_t2p_l1294_54ab7f0ac5_40
                                    value_109 = value_108 == 38
                                    value_110 = value_109
                                    if value_109:
                                        value_111 = local_t2p_l1293_d1227a5353_39
                                        value_112 = "lazy"
                                        value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
                                        _stmt_stack[-1].append(value_113)
                                        value_114 = _storage._equal_e18b50ad06c684(value_111, value_113)
                                        value_110 = value_114
                                    if value_110:
                                        def value_115():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 8
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_115()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_116 = local_t2p_l1294_54ab7f0ac5_40
                                    value_117 = value_116 == 38
                                    value_118 = value_117
                                    if value_117:
                                        value_119 = local_t2p_l1293_d1227a5353_39
                                        value_120 = "string"
                                        value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = _storage._equal_e18b50ad06c684(value_119, value_121)
                                        value_118 = value_122
                                    if value_118:
                                        def value_123():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 9
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_123()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_124 = local_t2p_l1294_54ab7f0ac5_40
                                    value_125 = value_124 == 38
                                    value_126 = value_125
                                    if value_125:
                                        value_127 = local_t2p_l1293_d1227a5353_39
                                        value_128 = "number"
                                        value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_128,))
                                        _stmt_stack[-1].append(value_129)
                                        value_130 = _storage._equal_e18b50ad06c684(value_127, value_129)
                                        value_126 = value_130
                                    if value_126:
                                        def value_131():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 10
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_131()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_132 = local_t2p_l1294_54ab7f0ac5_40
                                    value_133 = value_132 == 38
                                    value_134 = value_133
                                    if value_133:
                                        value_135 = local_t2p_l1293_d1227a5353_39
                                        value_136 = "boolean"
                                        value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_136,))
                                        _stmt_stack[-1].append(value_137)
                                        value_138 = _storage._equal_e18b50ad06c684(value_135, value_137)
                                        value_134 = value_138
                                    if value_134:
                                        def value_139():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 11
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_139()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_140 = local_t2p_l1294_54ab7f0ac5_40
                                    value_141 = value_140 == 38
                                    value_142 = value_141
                                    if value_141:
                                        value_143 = local_t2p_l1293_d1227a5353_39
                                        value_144 = "bigint"
                                        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_144,))
                                        _stmt_stack[-1].append(value_145)
                                        value_146 = _storage._equal_e18b50ad06c684(value_143, value_145)
                                        value_142 = value_146
                                    if value_142:
                                        def value_147():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 12
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_147()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_148 = local_t2p_l1294_54ab7f0ac5_40
                                    value_149 = value_148 == 38
                                    value_150 = value_149
                                    if value_149:
                                        value_151 = local_t2p_l1293_d1227a5353_39
                                        value_152 = "symbol"
                                        value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_152,))
                                        _stmt_stack[-1].append(value_153)
                                        value_154 = _storage._equal_e18b50ad06c684(value_151, value_153)
                                        value_150 = value_154
                                    if value_150:
                                        def value_155():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 13
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_155()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_156 = local_t2p_l1294_54ab7f0ac5_40
                                    value_157 = value_156 == 38
                                    value_158 = value_157
                                    if value_157:
                                        value_159 = local_t2p_l1293_d1227a5353_39
                                        value_160 = "null"
                                        value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_160,))
                                        _stmt_stack[-1].append(value_161)
                                        value_162 = _storage._equal_e18b50ad06c684(value_159, value_161)
                                        value_158 = value_162
                                    if value_158:
                                        def value_163():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 14
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_163()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_164 = local_t2p_l1294_54ab7f0ac5_40
                                    value_165 = value_164 == 38
                                    value_166 = value_165
                                    if value_165:
                                        value_167 = local_t2p_l1293_d1227a5353_39
                                        value_168 = "never"
                                        value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_168,))
                                        _stmt_stack[-1].append(value_169)
                                        value_170 = _storage._equal_e18b50ad06c684(value_167, value_169)
                                        value_166 = value_170
                                    if value_166:
                                        def value_171():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 15
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_171()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_172 = local_t2p_l1294_54ab7f0ac5_40
                                    value_173 = value_172 == 38
                                    value_174 = value_173
                                    if value_173:
                                        value_175 = local_t2p_l1293_d1227a5353_39
                                        value_176 = "nan"
                                        value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_176,))
                                        _stmt_stack[-1].append(value_177)
                                        value_178 = _storage._equal_e18b50ad06c684(value_175, value_177)
                                        value_174 = value_178
                                    if value_174:
                                        def value_179():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 16
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_179()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_180 = local_t2p_l1294_54ab7f0ac5_40
                                    value_181 = value_180 == 38
                                    value_182 = value_181
                                    if value_181:
                                        value_183 = local_t2p_l1293_d1227a5353_39
                                        value_184 = "date"
                                        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_184,))
                                        _stmt_stack[-1].append(value_185)
                                        value_186 = _storage._equal_e18b50ad06c684(value_183, value_185)
                                        value_182 = value_186
                                    if value_182:
                                        def value_187():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 17
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_187()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_188 = local_t2p_l1294_54ab7f0ac5_40
                                    value_189 = value_188 == 38
                                    value_190 = value_189
                                    if value_189:
                                        value_191 = local_t2p_l1293_d1227a5353_39
                                        value_192 = "object"
                                        value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_192,))
                                        _stmt_stack[-1].append(value_193)
                                        value_194 = _storage._equal_e18b50ad06c684(value_191, value_193)
                                        value_190 = value_194
                                    if value_190:
                                        def value_195():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 18
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_195()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_196 = local_t2p_l1294_54ab7f0ac5_40
                                    value_197 = value_196 == 38
                                    value_198 = value_197
                                    if value_197:
                                        value_199 = local_t2p_l1293_d1227a5353_39
                                        value_200 = "array"
                                        value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_200,))
                                        _stmt_stack[-1].append(value_201)
                                        value_202 = _storage._equal_e18b50ad06c684(value_199, value_201)
                                        value_198 = value_202
                                    if value_198:
                                        def value_203():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 19
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_203()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_204 = local_t2p_l1294_54ab7f0ac5_40
                                    value_205 = value_204 == 38
                                    value_206 = value_205
                                    if value_205:
                                        value_207 = local_t2p_l1293_d1227a5353_39
                                        value_208 = "tuple"
                                        value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_208,))
                                        _stmt_stack[-1].append(value_209)
                                        value_210 = _storage._equal_e18b50ad06c684(value_207, value_209)
                                        value_206 = value_210
                                    if value_206:
                                        def value_211():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 20
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_211()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_212 = local_t2p_l1294_54ab7f0ac5_40
                                    value_213 = value_212 == 38
                                    value_214 = value_213
                                    if value_213:
                                        value_215 = local_t2p_l1293_d1227a5353_39
                                        value_216 = "record"
                                        value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_216,))
                                        _stmt_stack[-1].append(value_217)
                                        value_218 = _storage._equal_e18b50ad06c684(value_215, value_217)
                                        value_214 = value_218
                                    if value_214:
                                        def value_219():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 21
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_219()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_220 = local_t2p_l1294_54ab7f0ac5_40
                                    value_221 = value_220 == 38
                                    value_222 = value_221
                                    if value_221:
                                        value_223 = local_t2p_l1293_d1227a5353_39
                                        value_224 = "map"
                                        value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_224,))
                                        _stmt_stack[-1].append(value_225)
                                        value_226 = _storage._equal_e18b50ad06c684(value_223, value_225)
                                        value_222 = value_226
                                    if value_222:
                                        def value_227():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 22
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_227()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_228 = local_t2p_l1294_54ab7f0ac5_40
                                    value_229 = value_228 == 38
                                    value_230 = value_229
                                    if value_229:
                                        value_231 = local_t2p_l1293_d1227a5353_39
                                        value_232 = "set"
                                        value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_232,))
                                        _stmt_stack[-1].append(value_233)
                                        value_234 = _storage._equal_e18b50ad06c684(value_231, value_233)
                                        value_230 = value_234
                                    if value_230:
                                        def value_235():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 23
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_235()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_236 = local_t2p_l1294_54ab7f0ac5_40
                                    value_237 = value_236 == 38
                                    value_238 = value_237
                                    if value_237:
                                        value_239 = local_t2p_l1293_d1227a5353_39
                                        value_240 = "file"
                                        value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_240,))
                                        _stmt_stack[-1].append(value_241)
                                        value_242 = _storage._equal_e18b50ad06c684(value_239, value_241)
                                        value_238 = value_242
                                    if value_238:
                                        def value_243():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 24
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_243()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_244 = local_t2p_l1294_54ab7f0ac5_40
                                    value_245 = value_244 == 38
                                    value_246 = value_245
                                    if value_245:
                                        value_247 = local_t2p_l1293_d1227a5353_39
                                        value_248 = "template_literal"
                                        value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_248,))
                                        _stmt_stack[-1].append(value_249)
                                        value_250 = _storage._equal_e18b50ad06c684(value_247, value_249)
                                        value_246 = value_250
                                    if value_246:
                                        def value_251():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 25
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_251()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_252 = local_t2p_l1294_54ab7f0ac5_40
                                    value_253 = value_252 == 38
                                    value_254 = value_253
                                    if value_253:
                                        value_255 = local_t2p_l1293_d1227a5353_39
                                        value_256 = "nonoptional"
                                        value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_256,))
                                        _stmt_stack[-1].append(value_257)
                                        value_258 = _storage._equal_e18b50ad06c684(value_255, value_257)
                                        value_254 = value_258
                                    if value_254:
                                        def value_259():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 26
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_259()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_260 = local_t2p_l1294_54ab7f0ac5_40
                                    value_261 = value_260 == 38
                                    value_262 = value_261
                                    if value_261:
                                        value_263 = local_t2p_l1293_d1227a5353_39
                                        value_264 = "literal"
                                        value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_264,))
                                        _stmt_stack[-1].append(value_265)
                                        value_266 = _storage._equal_e18b50ad06c684(value_263, value_265)
                                        value_262 = value_266
                                    if value_262:
                                        def value_267():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 27
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_267()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_268 = local_t2p_l1294_54ab7f0ac5_40
                                    value_269 = value_268 == 38
                                    value_270 = value_269
                                    if value_269:
                                        value_271 = local_t2p_l1293_d1227a5353_39
                                        value_272 = "enum"
                                        value_273 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_272,))
                                        _stmt_stack[-1].append(value_273)
                                        value_274 = _storage._equal_e18b50ad06c684(value_271, value_273)
                                        value_270 = value_274
                                    if value_270:
                                        def value_275():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 28
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_275()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_276 = local_t2p_l1294_54ab7f0ac5_40
                                    value_277 = value_276 == 38
                                    value_278 = value_277
                                    if value_277:
                                        value_279 = local_t2p_l1293_d1227a5353_39
                                        value_280 = "optional"
                                        value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_280,))
                                        _stmt_stack[-1].append(value_281)
                                        value_282 = _storage._equal_e18b50ad06c684(value_279, value_281)
                                        value_278 = value_282
                                    if value_278:
                                        def value_283():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 29
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_283()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_284 = local_t2p_l1294_54ab7f0ac5_40
                                    value_285 = value_284 == 38
                                    value_286 = value_285
                                    if value_285:
                                        value_287 = local_t2p_l1293_d1227a5353_39
                                        value_288 = "nullable"
                                        value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_288,))
                                        _stmt_stack[-1].append(value_289)
                                        value_290 = _storage._equal_e18b50ad06c684(value_287, value_289)
                                        value_286 = value_290
                                    if value_286:
                                        def value_291():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 30
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_291()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_292 = local_t2p_l1294_54ab7f0ac5_40
                                    value_293 = value_292 == 38
                                    value_294 = value_293
                                    if value_293:
                                        value_295 = local_t2p_l1293_d1227a5353_39
                                        value_296 = "readonly"
                                        value_297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_296,))
                                        _stmt_stack[-1].append(value_297)
                                        value_298 = _storage._equal_e18b50ad06c684(value_295, value_297)
                                        value_294 = value_298
                                    if value_294:
                                        def value_299():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 31
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_299()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_300 = local_t2p_l1294_54ab7f0ac5_40
                                    value_301 = value_300 == 38
                                    value_302 = value_301
                                    if value_301:
                                        value_303 = local_t2p_l1293_d1227a5353_39
                                        value_304 = "success"
                                        value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_304,))
                                        _stmt_stack[-1].append(value_305)
                                        value_306 = _storage._equal_e18b50ad06c684(value_303, value_305)
                                        value_302 = value_306
                                    if value_302:
                                        def value_307():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 32
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_307()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_308 = local_t2p_l1294_54ab7f0ac5_40
                                    value_309 = value_308 == 38
                                    value_310 = value_309
                                    if value_309:
                                        value_311 = local_t2p_l1293_d1227a5353_39
                                        value_312 = "catch"
                                        value_313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_312,))
                                        _stmt_stack[-1].append(value_313)
                                        value_314 = _storage._equal_e18b50ad06c684(value_311, value_313)
                                        value_310 = value_314
                                    if value_310:
                                        def value_315():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 33
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_315()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_316 = local_t2p_l1294_54ab7f0ac5_40
                                    value_317 = value_316 == 38
                                    value_318 = value_317
                                    if value_317:
                                        value_319 = local_t2p_l1293_d1227a5353_39
                                        value_320 = "union"
                                        value_321 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_320,))
                                        _stmt_stack[-1].append(value_321)
                                        value_322 = _storage._equal_e18b50ad06c684(value_319, value_321)
                                        value_318 = value_322
                                    if value_318:
                                        def value_323():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 34
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_323()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_324 = local_t2p_l1294_54ab7f0ac5_40
                                    value_325 = value_324 == 38
                                    value_326 = value_325
                                    if value_325:
                                        value_327 = local_t2p_l1293_d1227a5353_39
                                        value_328 = "intersection"
                                        value_329 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_328,))
                                        _stmt_stack[-1].append(value_329)
                                        value_330 = _storage._equal_e18b50ad06c684(value_327, value_329)
                                        value_326 = value_330
                                    if value_326:
                                        def value_331():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 35
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_331()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_332 = local_t2p_l1294_54ab7f0ac5_40
                                    value_333 = value_332 == 38
                                    value_334 = value_333
                                    if value_333:
                                        value_335 = local_t2p_l1293_d1227a5353_39
                                        value_336 = "pipe"
                                        value_337 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_336,))
                                        _stmt_stack[-1].append(value_337)
                                        value_338 = _storage._equal_e18b50ad06c684(value_335, value_337)
                                        value_334 = value_338
                                    if value_334:
                                        def value_339():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 36
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_339()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_340 = local_t2p_l1294_54ab7f0ac5_40
                                    value_341 = value_340 == 38
                                    if value_341:
                                        def value_342():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            try:
                                                local_t2p_l1294_54ab7f0ac5_40 = 37
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_342()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_343 = local_t2p_l1294_54ab7f0ac5_40
                                    value_344 = value_343 <= 0
                                    if value_344:
                                        pass
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_345 = local_t2p_l1294_54ab7f0ac5_40
                                    value_346 = value_345 <= 1
                                    if value_346:
                                        pass
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_347 = local_t2p_l1294_54ab7f0ac5_40
                                    value_348 = value_347 <= 2
                                    if value_348:
                                        pass
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_349 = local_t2p_l1294_54ab7f0ac5_40
                                    value_350 = value_349 <= 3
                                    if value_350:
                                        pass
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_351 = local_t2p_l1294_54ab7f0ac5_40
                                    value_352 = value_351 <= 4
                                    if value_352:
                                        pass
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_353 = local_t2p_l1294_54ab7f0ac5_40
                                    value_354 = value_353 <= 5
                                    if value_354:
                                        pass
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_355 = local_t2p_l1294_54ab7f0ac5_40
                                    value_356 = value_355 <= 6
                                    if value_356:
                                        pass
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_357 = local_t2p_l1294_54ab7f0ac5_40
                                    value_358 = value_357 <= 7
                                    if value_358:
                                        pass
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_359 = local_t2p_l1294_54ab7f0ac5_40
                                    value_360 = value_359 <= 8
                                    if value_360:
                                        def value_361():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            _stmt_stack.append([])
                                            try:
                                                value_362 = True
                                                value_363 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_362,))
                                                _stmt_stack[-1].append(value_363)
                                                raise _Return(value_363)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_361()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_364 = local_t2p_l1294_54ab7f0ac5_40
                                    value_365 = value_364 <= 9
                                    if value_365:
                                        pass
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_366 = local_t2p_l1294_54ab7f0ac5_40
                                    value_367 = value_366 <= 10
                                    if value_367:
                                        pass
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_368 = local_t2p_l1294_54ab7f0ac5_40
                                    value_369 = value_368 <= 11
                                    if value_369:
                                        pass
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_370 = local_t2p_l1294_54ab7f0ac5_40
                                    value_371 = value_370 <= 12
                                    if value_371:
                                        pass
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_372 = local_t2p_l1294_54ab7f0ac5_40
                                    value_373 = value_372 <= 13
                                    if value_373:
                                        pass
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_374 = local_t2p_l1294_54ab7f0ac5_40
                                    value_375 = value_374 <= 14
                                    if value_375:
                                        pass
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_376 = local_t2p_l1294_54ab7f0ac5_40
                                    value_377 = value_376 <= 15
                                    if value_377:
                                        pass
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_378 = local_t2p_l1294_54ab7f0ac5_40
                                    value_379 = value_378 <= 16
                                    if value_379:
                                        pass
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_380 = local_t2p_l1294_54ab7f0ac5_40
                                    value_381 = value_380 <= 17
                                    if value_381:
                                        pass
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_382 = local_t2p_l1294_54ab7f0ac5_40
                                    value_383 = value_382 <= 18
                                    if value_383:
                                        pass
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_384 = local_t2p_l1294_54ab7f0ac5_40
                                    value_385 = value_384 <= 19
                                    if value_385:
                                        pass
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_386 = local_t2p_l1294_54ab7f0ac5_40
                                    value_387 = value_386 <= 20
                                    if value_387:
                                        pass
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_388 = local_t2p_l1294_54ab7f0ac5_40
                                    value_389 = value_388 <= 21
                                    if value_389:
                                        pass
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_390 = local_t2p_l1294_54ab7f0ac5_40
                                    value_391 = value_390 <= 22
                                    if value_391:
                                        pass
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_392 = local_t2p_l1294_54ab7f0ac5_40
                                    value_393 = value_392 <= 23
                                    if value_393:
                                        pass
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_394 = local_t2p_l1294_54ab7f0ac5_40
                                    value_395 = value_394 <= 24
                                    if value_395:
                                        pass
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_396 = local_t2p_l1294_54ab7f0ac5_40
                                    value_397 = value_396 <= 25
                                    if value_397:
                                        def value_398():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            _stmt_stack.append([])
                                            try:
                                                value_399 = False
                                                value_400 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_399,))
                                                _stmt_stack[-1].append(value_400)
                                                raise _Return(value_400)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_398()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_401 = local_t2p_l1294_54ab7f0ac5_40
                                    value_402 = value_401 <= 26
                                    if value_402:
                                        def value_403():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            with _roots.heap.statement_context:
                                                value_404 = local_t2p_l1292_b7f473c893_7.get()
                                                _stmt_stack[-1].append(value_404)
                                                value_405 = _Cell(value_404)
                                                _stmt_stack[-1].append(value_405)
                                                value_406 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_405)
                                                _stmt_stack[-1].append(value_406)
                                                value_407 = _Cell(value_406)
                                                _stmt_stack[-1].append(value_407)
                                                value_408 = _Cell("innerType")
                                                _stmt_stack[-1].append(value_408)
                                                value_409 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_407, value_408)
                                                _stmt_stack[-1].append(value_409)
                                                value_410 = _Cell(value_409)
                                                _stmt_stack[-1].append(value_410)
                                                value_411 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_410)
                                                if value_411:
                                                    value_413 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:52342")
                                                    _stmt_stack[-1].append(value_413)
                                                    value_414 = _Cell("fastPathAcceptsAbsence")
                                                    _stmt_stack[-1].append(value_414)
                                                    value_415 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_415)
                                                    value_416 = _Cell("function fastPathAcceptsAbsence(schema) {\n    // An island is handed `input[key]` and cannot tell absent from explicitly undefined, so report absence-accepting and let the object emit the presence guard (#6405).\n    if (schema._zod.def.coerce)\n        return true;\n    const def = schema._zod.def;\n    switch (def.type) {\n        case \"any\":\n        case \"unknown\":\n        case \"undefined\":\n        case \"void\":\n        case \"default\":\n        case \"prefault\":\n        case \"transform\":\n        case \"custom\":\n        case \"lazy\":\n            return true;\n        case \"string\":\n        case \"number\":\n        case \"boolean\":\n        case \"bigint\":\n        case \"symbol\":\n        case \"null\":\n        case \"never\":\n        case \"nan\":\n        case \"date\":\n        case \"object\":\n        case \"array\":\n        case \"tuple\":\n        case \"record\":\n        case \"map\":\n        case \"set\":\n        case \"file\":\n        case \"template_literal\":\n            return false;\n        case \"nonoptional\":\n            // Normally rejects an absent key, but not when something inside supplies a value for it: `.default(v).optional().nonoptional()` accepts absence and yields v. Defer to the inner — over-reporting here only costs a presence check, and a fast path that wrongly rejects still falls back to the runtime.\n            return def.innerType ? fastPathAcceptsAbsence(def.innerType) : false;\n        case \"literal\":\n            return !!def.values?.includes(undefined);\n        case \"enum\":\n            return !!schema._zod.values?.has(undefined);\n        case \"optional\":\n        case \"nullable\":\n        case \"readonly\":\n        case \"success\":\n            return def.innerType ? fastPathAcceptsAbsence(def.innerType) : true;\n        case \"catch\":\n            // catch always produces a value (inner may fail → catchValue substitutes), so it accepts an absent key regardless of inner.\n            return true;\n        case \"union\":\n            return def.options ? def.options.some(fastPathAcceptsAbsence) : true;\n        case \"intersection\":\n            if (!def.left || !def.right)\n                return true;\n            return fastPathAcceptsAbsence(def.left) && fastPathAcceptsAbsence(def.right);\n        case \"pipe\":\n            return def.in ? fastPathAcceptsAbsence(def.in) : true;\n        default:\n            return true;\n    }\n}")
                                                    _stmt_stack[-1].append(value_416)
                                                    value_417 = _Cell(True)
                                                    _stmt_stack[-1].append(value_417)
                                                    value_418 = _Cell(True)
                                                    _stmt_stack[-1].append(value_418)
                                                    def value_419():
                                                        def invoke(argument0, argument1, argument2, argument3):
                                                            return unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                        def clone():
                                                            return value_419()
                                                        return _Function(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0, invoke, clone, state._function_code(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0), (state, ))
                                                    value_420 = _roots.keep(value_419())
                                                    value_421 = _Cell(value_420)
                                                    _stmt_stack[-1].append(value_421)
                                                    value_422 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_413, value_414, value_415, value_416, value_417, value_418, value_421)
                                                    _stmt_stack[-1].append(value_422)
                                                    value_423 = _Cell(value_422)
                                                    _stmt_stack[-1].append(value_423)
                                                    value_424 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_424)
                                                    value_425 = _Cell(value_424)
                                                    _stmt_stack[-1].append(value_425)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_426 = local_t2p_l1292_b7f473c893_7.get()
                                                            _stmt_stack[-1].append(value_426)
                                                            value_427 = _Cell(value_426)
                                                            _stmt_stack[-1].append(value_427)
                                                            value_428 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_427)
                                                            _stmt_stack[-1].append(value_428)
                                                            value_429 = _Cell(value_428)
                                                            _stmt_stack[-1].append(value_429)
                                                            value_430 = _Cell("innerType")
                                                            _stmt_stack[-1].append(value_430)
                                                            value_431 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_429, value_430)
                                                            _stmt_stack[-1].append(value_431)
                                                            value_432 = _Cell(value_431)
                                                            _stmt_stack[-1].append(value_432)
                                                            value_433 = _roots.keep(_Vector([value_432], 1))
                                                            local_t2p_l1295_bfe53dcffb_433 = _roots.bind(_Cell(value_433))
                                                        value_435 = _roots.keep(local_t2p_l1295_bfe53dcffb_433)
                                                        value_436 = value_435
                                                    value_437 = _Cell(value_436)
                                                    _stmt_stack[-1].append(value_437)
                                                    value_438 = _Cell("fastPathAcceptsAbsence")
                                                    _stmt_stack[-1].append(value_438)
                                                    value_439 = _Cell(True)
                                                    _stmt_stack[-1].append(value_439)
                                                    value_440 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_423, value_425, value_437, value_438, value_439)
                                                    _stmt_stack[-1].append(value_440)
                                                    value_412 = value_440
                                                else:
                                                    value_441 = False
                                                    value_442 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_441,))
                                                    _stmt_stack[-1].append(value_442)
                                                    value_412 = value_442
                                                raise _Return(value_412)
                                        value_403()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_443 = local_t2p_l1294_54ab7f0ac5_40
                                    value_444 = value_443 <= 27
                                    if value_444:
                                        def value_445():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_446 = local_t2p_l1292_b7f473c893_7.get()
                                                        _stmt_stack[-1].append(value_446)
                                                        value_447 = _Cell(value_446)
                                                        _stmt_stack[-1].append(value_447)
                                                        value_448 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_447)
                                                        _stmt_stack[-1].append(value_448)
                                                        value_449 = _Cell(value_448)
                                                        _stmt_stack[-1].append(value_449)
                                                        value_450 = _Cell("values")
                                                        _stmt_stack[-1].append(value_450)
                                                        value_451 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_449, value_450)
                                                        _stmt_stack[-1].append(value_451)
                                                        local_t2p_l1296_9c730cf0af_451 = value_451
                                                        _roots.scopes[-1].append(local_t2p_l1296_9c730cf0af_451)
                                                    value_453 = local_t2p_l1296_9c730cf0af_451
                                                    value_454 = value_453.tag
                                                    value_455 = value_454 == 0
                                                    value_456 = value_455
                                                    if not value_455:
                                                        value_457 = local_t2p_l1296_9c730cf0af_451
                                                        value_458 = value_457.tag
                                                        value_459 = value_458 == 1
                                                        value_456 = value_459
                                                    if value_456:
                                                        value_461 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_461)
                                                        value_460 = value_461
                                                    else:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_462 = local_t2p_l1296_9c730cf0af_451
                                                                local_t2p_l1297_92a6578337_462 = value_462
                                                                _roots.scopes[-1].append(local_t2p_l1297_92a6578337_462)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_464 = local_t2p_l1297_92a6578337_462
                                                                value_465 = _Cell(value_464)
                                                                _stmt_stack[-1].append(value_465)
                                                                value_466 = "includes"
                                                                value_467 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_466,))
                                                                _stmt_stack[-1].append(value_467)
                                                                value_468 = _Cell(value_467)
                                                                _stmt_stack[-1].append(value_468)
                                                                value_469 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_465, value_468)
                                                                _stmt_stack[-1].append(value_469)
                                                                local_t2p_l1298_908198bfe8_469 = value_469
                                                                _roots.scopes[-1].append(local_t2p_l1298_908198bfe8_469)
                                                            with _roots.heap.statement_context:
                                                                value_471 = local_t2p_l1297_92a6578337_462
                                                                value_472 = _Cell(value_471)
                                                                _stmt_stack[-1].append(value_472)
                                                                value_473 = local_t2p_l1298_908198bfe8_469
                                                                value_474 = _Cell(value_473)
                                                                _stmt_stack[-1].append(value_474)
                                                                value_475 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_472, value_474)
                                                                _stmt_stack[-1].append(value_475)
                                                                local_t2p_l1299_edf5fcfe9a_475 = value_475
                                                                _roots.scopes[-1].append(local_t2p_l1299_edf5fcfe9a_475)
                                                            value_477 = local_t2p_l1299_edf5fcfe9a_475
                                                            value_478 = _Cell(value_477)
                                                            _stmt_stack[-1].append(value_478)
                                                            value_479 = local_t2p_l1297_92a6578337_462
                                                            value_480 = _Cell(value_479)
                                                            _stmt_stack[-1].append(value_480)
                                                            value_481 = local_t2p_l1298_908198bfe8_469
                                                            value_482 = _Cell(value_481)
                                                            _stmt_stack[-1].append(value_482)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_483 = _Cell("undefined")
                                                                    _stmt_stack[-1].append(value_483)
                                                                    value_484 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_484)
                                                                    value_485 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_483, value_484)
                                                                    _stmt_stack[-1].append(value_485)
                                                                    value_486 = _Cell(value_485)
                                                                    _stmt_stack[-1].append(value_486)
                                                                    value_487 = _roots.keep(_Vector([value_486], 1))
                                                                    local_t2p_l1300_e1827f414e_487 = _roots.bind(_Cell(value_487))
                                                                value_489 = _roots.keep(local_t2p_l1300_e1827f414e_487)
                                                                value_490 = value_489
                                                            value_491 = _Cell(value_490)
                                                            _stmt_stack[-1].append(value_491)
                                                            value_492 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_478, value_480, value_482, value_491)
                                                            _stmt_stack[-1].append(value_492)
                                                            value_493 = value_492
                                                        value_460 = value_493
                                                    value_494 = _roots.keep(value_460)
                                                value_495 = _Cell(value_494)
                                                _stmt_stack[-1].append(value_495)
                                                value_496 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_495)
                                                value_497 = not (value_496)
                                                value_498 = value_497
                                                value_499 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_498,))
                                                _stmt_stack[-1].append(value_499)
                                                value_500 = _Cell(value_499)
                                                _stmt_stack[-1].append(value_500)
                                                value_501 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_500)
                                                value_502 = not (value_501)
                                                value_503 = value_502
                                                value_504 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_503,))
                                                _stmt_stack[-1].append(value_504)
                                                raise _Return(value_504)
                                        value_445()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_505 = local_t2p_l1294_54ab7f0ac5_40
                                    value_506 = value_505 <= 28
                                    if value_506:
                                        def value_507():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_508 = local_t2p_l1291_6c83bfb5c3_3.get()
                                                        _stmt_stack[-1].append(value_508)
                                                        value_509 = _Cell(value_508)
                                                        _stmt_stack[-1].append(value_509)
                                                        value_510 = _Cell("_zod")
                                                        _stmt_stack[-1].append(value_510)
                                                        value_511 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_509, value_510)
                                                        _stmt_stack[-1].append(value_511)
                                                        value_512 = _Cell(value_511)
                                                        _stmt_stack[-1].append(value_512)
                                                        value_513 = _Cell("values")
                                                        _stmt_stack[-1].append(value_513)
                                                        value_514 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_512, value_513)
                                                        _stmt_stack[-1].append(value_514)
                                                        local_t2p_l1301_92099740ff_514 = value_514
                                                        _roots.scopes[-1].append(local_t2p_l1301_92099740ff_514)
                                                    value_516 = local_t2p_l1301_92099740ff_514
                                                    value_517 = value_516.tag
                                                    value_518 = value_517 == 0
                                                    value_519 = value_518
                                                    if not value_518:
                                                        value_520 = local_t2p_l1301_92099740ff_514
                                                        value_521 = value_520.tag
                                                        value_522 = value_521 == 1
                                                        value_519 = value_522
                                                    if value_519:
                                                        value_524 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_524)
                                                        value_523 = value_524
                                                    else:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_525 = local_t2p_l1301_92099740ff_514
                                                                local_t2p_l1302_fa0bc6be84_525 = value_525
                                                                _roots.scopes[-1].append(local_t2p_l1302_fa0bc6be84_525)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_527 = local_t2p_l1302_fa0bc6be84_525
                                                                value_528 = _Cell(value_527)
                                                                _stmt_stack[-1].append(value_528)
                                                                value_529 = "has"
                                                                value_530 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_529,))
                                                                _stmt_stack[-1].append(value_530)
                                                                value_531 = _Cell(value_530)
                                                                _stmt_stack[-1].append(value_531)
                                                                value_532 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_528, value_531)
                                                                _stmt_stack[-1].append(value_532)
                                                                local_t2p_l1303_885e366366_532 = value_532
                                                                _roots.scopes[-1].append(local_t2p_l1303_885e366366_532)
                                                            with _roots.heap.statement_context:
                                                                value_534 = local_t2p_l1302_fa0bc6be84_525
                                                                value_535 = _Cell(value_534)
                                                                _stmt_stack[-1].append(value_535)
                                                                value_536 = local_t2p_l1303_885e366366_532
                                                                value_537 = _Cell(value_536)
                                                                _stmt_stack[-1].append(value_537)
                                                                value_538 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_535, value_537)
                                                                _stmt_stack[-1].append(value_538)
                                                                local_t2p_l1304_72c49bd72d_538 = value_538
                                                                _roots.scopes[-1].append(local_t2p_l1304_72c49bd72d_538)
                                                            value_540 = local_t2p_l1304_72c49bd72d_538
                                                            value_541 = _Cell(value_540)
                                                            _stmt_stack[-1].append(value_541)
                                                            value_542 = local_t2p_l1302_fa0bc6be84_525
                                                            value_543 = _Cell(value_542)
                                                            _stmt_stack[-1].append(value_543)
                                                            value_544 = local_t2p_l1303_885e366366_532
                                                            value_545 = _Cell(value_544)
                                                            _stmt_stack[-1].append(value_545)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_546 = _Cell("undefined")
                                                                    _stmt_stack[-1].append(value_546)
                                                                    value_547 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_547)
                                                                    value_548 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_546, value_547)
                                                                    _stmt_stack[-1].append(value_548)
                                                                    value_549 = _Cell(value_548)
                                                                    _stmt_stack[-1].append(value_549)
                                                                    value_550 = _roots.keep(_Vector([value_549], 1))
                                                                    local_t2p_l1305_e2e8581b30_550 = _roots.bind(_Cell(value_550))
                                                                value_552 = _roots.keep(local_t2p_l1305_e2e8581b30_550)
                                                                value_553 = value_552
                                                            value_554 = _Cell(value_553)
                                                            _stmt_stack[-1].append(value_554)
                                                            value_555 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_541, value_543, value_545, value_554)
                                                            _stmt_stack[-1].append(value_555)
                                                            value_556 = value_555
                                                        value_523 = value_556
                                                    value_557 = _roots.keep(value_523)
                                                value_558 = _Cell(value_557)
                                                _stmt_stack[-1].append(value_558)
                                                value_559 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_558)
                                                value_560 = not (value_559)
                                                value_561 = value_560
                                                value_562 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_561,))
                                                _stmt_stack[-1].append(value_562)
                                                value_563 = _Cell(value_562)
                                                _stmt_stack[-1].append(value_563)
                                                value_564 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_563)
                                                value_565 = not (value_564)
                                                value_566 = value_565
                                                value_567 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_566,))
                                                _stmt_stack[-1].append(value_567)
                                                raise _Return(value_567)
                                        value_507()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_568 = local_t2p_l1294_54ab7f0ac5_40
                                    value_569 = value_568 <= 29
                                    if value_569:
                                        pass
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_570 = local_t2p_l1294_54ab7f0ac5_40
                                    value_571 = value_570 <= 30
                                    if value_571:
                                        pass
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_572 = local_t2p_l1294_54ab7f0ac5_40
                                    value_573 = value_572 <= 31
                                    if value_573:
                                        pass
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_574 = local_t2p_l1294_54ab7f0ac5_40
                                    value_575 = value_574 <= 32
                                    if value_575:
                                        def value_576():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            with _roots.heap.statement_context:
                                                value_577 = local_t2p_l1292_b7f473c893_7.get()
                                                _stmt_stack[-1].append(value_577)
                                                value_578 = _Cell(value_577)
                                                _stmt_stack[-1].append(value_578)
                                                value_579 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_578)
                                                _stmt_stack[-1].append(value_579)
                                                value_580 = _Cell(value_579)
                                                _stmt_stack[-1].append(value_580)
                                                value_581 = _Cell("innerType")
                                                _stmt_stack[-1].append(value_581)
                                                value_582 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_580, value_581)
                                                _stmt_stack[-1].append(value_582)
                                                value_583 = _Cell(value_582)
                                                _stmt_stack[-1].append(value_583)
                                                value_584 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_583)
                                                if value_584:
                                                    value_586 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:52342")
                                                    _stmt_stack[-1].append(value_586)
                                                    value_587 = _Cell("fastPathAcceptsAbsence")
                                                    _stmt_stack[-1].append(value_587)
                                                    value_588 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_588)
                                                    value_589 = _Cell("function fastPathAcceptsAbsence(schema) {\n    // An island is handed `input[key]` and cannot tell absent from explicitly undefined, so report absence-accepting and let the object emit the presence guard (#6405).\n    if (schema._zod.def.coerce)\n        return true;\n    const def = schema._zod.def;\n    switch (def.type) {\n        case \"any\":\n        case \"unknown\":\n        case \"undefined\":\n        case \"void\":\n        case \"default\":\n        case \"prefault\":\n        case \"transform\":\n        case \"custom\":\n        case \"lazy\":\n            return true;\n        case \"string\":\n        case \"number\":\n        case \"boolean\":\n        case \"bigint\":\n        case \"symbol\":\n        case \"null\":\n        case \"never\":\n        case \"nan\":\n        case \"date\":\n        case \"object\":\n        case \"array\":\n        case \"tuple\":\n        case \"record\":\n        case \"map\":\n        case \"set\":\n        case \"file\":\n        case \"template_literal\":\n            return false;\n        case \"nonoptional\":\n            // Normally rejects an absent key, but not when something inside supplies a value for it: `.default(v).optional().nonoptional()` accepts absence and yields v. Defer to the inner — over-reporting here only costs a presence check, and a fast path that wrongly rejects still falls back to the runtime.\n            return def.innerType ? fastPathAcceptsAbsence(def.innerType) : false;\n        case \"literal\":\n            return !!def.values?.includes(undefined);\n        case \"enum\":\n            return !!schema._zod.values?.has(undefined);\n        case \"optional\":\n        case \"nullable\":\n        case \"readonly\":\n        case \"success\":\n            return def.innerType ? fastPathAcceptsAbsence(def.innerType) : true;\n        case \"catch\":\n            // catch always produces a value (inner may fail → catchValue substitutes), so it accepts an absent key regardless of inner.\n            return true;\n        case \"union\":\n            return def.options ? def.options.some(fastPathAcceptsAbsence) : true;\n        case \"intersection\":\n            if (!def.left || !def.right)\n                return true;\n            return fastPathAcceptsAbsence(def.left) && fastPathAcceptsAbsence(def.right);\n        case \"pipe\":\n            return def.in ? fastPathAcceptsAbsence(def.in) : true;\n        default:\n            return true;\n    }\n}")
                                                    _stmt_stack[-1].append(value_589)
                                                    value_590 = _Cell(True)
                                                    _stmt_stack[-1].append(value_590)
                                                    value_591 = _Cell(True)
                                                    _stmt_stack[-1].append(value_591)
                                                    def value_592():
                                                        def invoke(argument0, argument1, argument2, argument3):
                                                            return unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                        def clone():
                                                            return value_592()
                                                        return _Function(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0, invoke, clone, state._function_code(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0), (state, ))
                                                    value_593 = _roots.keep(value_592())
                                                    value_594 = _Cell(value_593)
                                                    _stmt_stack[-1].append(value_594)
                                                    value_595 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_586, value_587, value_588, value_589, value_590, value_591, value_594)
                                                    _stmt_stack[-1].append(value_595)
                                                    value_596 = _Cell(value_595)
                                                    _stmt_stack[-1].append(value_596)
                                                    value_597 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_597)
                                                    value_598 = _Cell(value_597)
                                                    _stmt_stack[-1].append(value_598)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_599 = local_t2p_l1292_b7f473c893_7.get()
                                                            _stmt_stack[-1].append(value_599)
                                                            value_600 = _Cell(value_599)
                                                            _stmt_stack[-1].append(value_600)
                                                            value_601 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_600)
                                                            _stmt_stack[-1].append(value_601)
                                                            value_602 = _Cell(value_601)
                                                            _stmt_stack[-1].append(value_602)
                                                            value_603 = _Cell("innerType")
                                                            _stmt_stack[-1].append(value_603)
                                                            value_604 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_602, value_603)
                                                            _stmt_stack[-1].append(value_604)
                                                            value_605 = _Cell(value_604)
                                                            _stmt_stack[-1].append(value_605)
                                                            value_606 = _roots.keep(_Vector([value_605], 1))
                                                            local_t2p_l1306_3a991e7162_606 = _roots.bind(_Cell(value_606))
                                                        value_608 = _roots.keep(local_t2p_l1306_3a991e7162_606)
                                                        value_609 = value_608
                                                    value_610 = _Cell(value_609)
                                                    _stmt_stack[-1].append(value_610)
                                                    value_611 = _Cell("fastPathAcceptsAbsence")
                                                    _stmt_stack[-1].append(value_611)
                                                    value_612 = _Cell(True)
                                                    _stmt_stack[-1].append(value_612)
                                                    value_613 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_596, value_598, value_610, value_611, value_612)
                                                    _stmt_stack[-1].append(value_613)
                                                    value_585 = value_613
                                                else:
                                                    value_614 = True
                                                    value_615 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_614,))
                                                    _stmt_stack[-1].append(value_615)
                                                    value_585 = value_615
                                                raise _Return(value_585)
                                        value_576()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_616 = local_t2p_l1294_54ab7f0ac5_40
                                    value_617 = value_616 <= 33
                                    if value_617:
                                        def value_618():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            _stmt_stack.append([])
                                            try:
                                                value_619 = True
                                                value_620 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_619,))
                                                _stmt_stack[-1].append(value_620)
                                                raise _Return(value_620)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_618()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_621 = local_t2p_l1294_54ab7f0ac5_40
                                    value_622 = value_621 <= 34
                                    if value_622:
                                        def value_623():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            with _roots.heap.statement_context:
                                                value_624 = local_t2p_l1292_b7f473c893_7.get()
                                                _stmt_stack[-1].append(value_624)
                                                value_625 = _Cell(value_624)
                                                _stmt_stack[-1].append(value_625)
                                                value_626 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_625)
                                                _stmt_stack[-1].append(value_626)
                                                value_627 = _Cell(value_626)
                                                _stmt_stack[-1].append(value_627)
                                                value_628 = _Cell("options")
                                                _stmt_stack[-1].append(value_628)
                                                value_629 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_627, value_628)
                                                _stmt_stack[-1].append(value_629)
                                                value_630 = _Cell(value_629)
                                                _stmt_stack[-1].append(value_630)
                                                value_631 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_630)
                                                if value_631:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_633 = local_t2p_l1292_b7f473c893_7.get()
                                                            _stmt_stack[-1].append(value_633)
                                                            value_634 = _Cell(value_633)
                                                            _stmt_stack[-1].append(value_634)
                                                            value_635 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_634)
                                                            _stmt_stack[-1].append(value_635)
                                                            value_636 = _Cell(value_635)
                                                            _stmt_stack[-1].append(value_636)
                                                            value_637 = _Cell("options")
                                                            _stmt_stack[-1].append(value_637)
                                                            value_638 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_636, value_637)
                                                            _stmt_stack[-1].append(value_638)
                                                            local_t2p_l1307_19d812566a_638 = value_638
                                                            _roots.scopes[-1].append(local_t2p_l1307_19d812566a_638)
                                                        with _roots.heap.statement_context:
                                                            value_640 = local_t2p_l1307_19d812566a_638
                                                            value_641 = _Cell(value_640)
                                                            _stmt_stack[-1].append(value_641)
                                                            value_642 = "some"
                                                            value_643 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_642,))
                                                            _stmt_stack[-1].append(value_643)
                                                            value_644 = _Cell(value_643)
                                                            _stmt_stack[-1].append(value_644)
                                                            value_645 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_641, value_644)
                                                            _stmt_stack[-1].append(value_645)
                                                            local_t2p_l1308_189a6aafe6_645 = value_645
                                                            _roots.scopes[-1].append(local_t2p_l1308_189a6aafe6_645)
                                                        with _roots.heap.statement_context:
                                                            value_647 = local_t2p_l1307_19d812566a_638
                                                            value_648 = _Cell(value_647)
                                                            _stmt_stack[-1].append(value_648)
                                                            value_649 = local_t2p_l1308_189a6aafe6_645
                                                            value_650 = _Cell(value_649)
                                                            _stmt_stack[-1].append(value_650)
                                                            value_651 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_648, value_650)
                                                            _stmt_stack[-1].append(value_651)
                                                            local_t2p_l1309_270e541cf8_651 = value_651
                                                            _roots.scopes[-1].append(local_t2p_l1309_270e541cf8_651)
                                                        value_653 = local_t2p_l1309_270e541cf8_651
                                                        value_654 = _Cell(value_653)
                                                        _stmt_stack[-1].append(value_654)
                                                        value_655 = local_t2p_l1307_19d812566a_638
                                                        value_656 = _Cell(value_655)
                                                        _stmt_stack[-1].append(value_656)
                                                        value_657 = local_t2p_l1308_189a6aafe6_645
                                                        value_658 = _Cell(value_657)
                                                        _stmt_stack[-1].append(value_658)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_659 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:52342")
                                                                _stmt_stack[-1].append(value_659)
                                                                value_660 = _Cell("fastPathAcceptsAbsence")
                                                                _stmt_stack[-1].append(value_660)
                                                                value_661 = _Cell(1.0)
                                                                _stmt_stack[-1].append(value_661)
                                                                value_662 = _Cell("function fastPathAcceptsAbsence(schema) {\n    // An island is handed `input[key]` and cannot tell absent from explicitly undefined, so report absence-accepting and let the object emit the presence guard (#6405).\n    if (schema._zod.def.coerce)\n        return true;\n    const def = schema._zod.def;\n    switch (def.type) {\n        case \"any\":\n        case \"unknown\":\n        case \"undefined\":\n        case \"void\":\n        case \"default\":\n        case \"prefault\":\n        case \"transform\":\n        case \"custom\":\n        case \"lazy\":\n            return true;\n        case \"string\":\n        case \"number\":\n        case \"boolean\":\n        case \"bigint\":\n        case \"symbol\":\n        case \"null\":\n        case \"never\":\n        case \"nan\":\n        case \"date\":\n        case \"object\":\n        case \"array\":\n        case \"tuple\":\n        case \"record\":\n        case \"map\":\n        case \"set\":\n        case \"file\":\n        case \"template_literal\":\n            return false;\n        case \"nonoptional\":\n            // Normally rejects an absent key, but not when something inside supplies a value for it: `.default(v).optional().nonoptional()` accepts absence and yields v. Defer to the inner — over-reporting here only costs a presence check, and a fast path that wrongly rejects still falls back to the runtime.\n            return def.innerType ? fastPathAcceptsAbsence(def.innerType) : false;\n        case \"literal\":\n            return !!def.values?.includes(undefined);\n        case \"enum\":\n            return !!schema._zod.values?.has(undefined);\n        case \"optional\":\n        case \"nullable\":\n        case \"readonly\":\n        case \"success\":\n            return def.innerType ? fastPathAcceptsAbsence(def.innerType) : true;\n        case \"catch\":\n            // catch always produces a value (inner may fail → catchValue substitutes), so it accepts an absent key regardless of inner.\n            return true;\n        case \"union\":\n            return def.options ? def.options.some(fastPathAcceptsAbsence) : true;\n        case \"intersection\":\n            if (!def.left || !def.right)\n                return true;\n            return fastPathAcceptsAbsence(def.left) && fastPathAcceptsAbsence(def.right);\n        case \"pipe\":\n            return def.in ? fastPathAcceptsAbsence(def.in) : true;\n        default:\n            return true;\n    }\n}")
                                                                _stmt_stack[-1].append(value_662)
                                                                value_663 = _Cell(True)
                                                                _stmt_stack[-1].append(value_663)
                                                                value_664 = _Cell(True)
                                                                _stmt_stack[-1].append(value_664)
                                                                def value_665():
                                                                    def invoke(argument0, argument1, argument2, argument3):
                                                                        return unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                    def clone():
                                                                        return value_665()
                                                                    return _Function(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0, invoke, clone, state._function_code(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0), (state, ))
                                                                value_666 = _roots.keep(value_665())
                                                                value_667 = _Cell(value_666)
                                                                _stmt_stack[-1].append(value_667)
                                                                value_668 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_659, value_660, value_661, value_662, value_663, value_664, value_667)
                                                                _stmt_stack[-1].append(value_668)
                                                                value_669 = _Cell(value_668)
                                                                _stmt_stack[-1].append(value_669)
                                                                value_670 = _roots.keep(_Vector([value_669], 1))
                                                                local_t2p_l1310_3613d8cd44_670 = _roots.bind(_Cell(value_670))
                                                            value_672 = _roots.keep(local_t2p_l1310_3613d8cd44_670)
                                                            value_673 = value_672
                                                        value_674 = _Cell(value_673)
                                                        _stmt_stack[-1].append(value_674)
                                                        value_675 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_654, value_656, value_658, value_674)
                                                        _stmt_stack[-1].append(value_675)
                                                        value_676 = value_675
                                                    value_632 = value_676
                                                else:
                                                    value_677 = True
                                                    value_678 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_677,))
                                                    _stmt_stack[-1].append(value_678)
                                                    value_632 = value_678
                                                raise _Return(value_632)
                                        value_623()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_679 = local_t2p_l1294_54ab7f0ac5_40
                                    value_680 = value_679 <= 35
                                    if value_680:
                                        def value_681():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_682 = local_t2p_l1292_b7f473c893_7.get()
                                                        _stmt_stack[-1].append(value_682)
                                                        value_683 = _Cell(value_682)
                                                        _stmt_stack[-1].append(value_683)
                                                        value_684 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_683)
                                                        _stmt_stack[-1].append(value_684)
                                                        value_685 = _Cell(value_684)
                                                        _stmt_stack[-1].append(value_685)
                                                        value_686 = _Cell("left")
                                                        _stmt_stack[-1].append(value_686)
                                                        value_687 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_685, value_686)
                                                        _stmt_stack[-1].append(value_687)
                                                        value_688 = _Cell(value_687)
                                                        _stmt_stack[-1].append(value_688)
                                                        value_689 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_688)
                                                        value_690 = not (value_689)
                                                        value_691 = value_690
                                                        value_692 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_691,))
                                                        _stmt_stack[-1].append(value_692)
                                                        local_t2p_l1311_97e8d11cca_692 = value_692
                                                        _roots.scopes[-1].append(local_t2p_l1311_97e8d11cca_692)
                                                    value_694 = local_t2p_l1311_97e8d11cca_692
                                                    value_695 = _Cell(value_694)
                                                    _stmt_stack[-1].append(value_695)
                                                    value_696 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_695)
                                                    if value_696:
                                                        value_698 = local_t2p_l1311_97e8d11cca_692
                                                        value_697 = value_698
                                                    else:
                                                        value_699 = local_t2p_l1292_b7f473c893_7.get()
                                                        _stmt_stack[-1].append(value_699)
                                                        value_700 = _Cell(value_699)
                                                        _stmt_stack[-1].append(value_700)
                                                        value_701 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_700)
                                                        _stmt_stack[-1].append(value_701)
                                                        value_702 = _Cell(value_701)
                                                        _stmt_stack[-1].append(value_702)
                                                        value_703 = _Cell("right")
                                                        _stmt_stack[-1].append(value_703)
                                                        value_704 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_702, value_703)
                                                        _stmt_stack[-1].append(value_704)
                                                        value_705 = _Cell(value_704)
                                                        _stmt_stack[-1].append(value_705)
                                                        value_706 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_705)
                                                        value_707 = not (value_706)
                                                        value_708 = value_707
                                                        value_709 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_708,))
                                                        _stmt_stack[-1].append(value_709)
                                                        value_697 = value_709
                                                    value_710 = _roots.keep(value_697)
                                                value_711 = _Cell(value_710)
                                                _stmt_stack[-1].append(value_711)
                                                value_712 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_711)
                                                if value_712:
                                                    with _roots.heap.statement_context:
                                                        value_713 = True
                                                        value_714 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_713,))
                                                        _stmt_stack[-1].append(value_714)
                                                        raise _Return(value_714)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_715 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:52342")
                                                        _stmt_stack[-1].append(value_715)
                                                        value_716 = _Cell("fastPathAcceptsAbsence")
                                                        _stmt_stack[-1].append(value_716)
                                                        value_717 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_717)
                                                        value_718 = _Cell("function fastPathAcceptsAbsence(schema) {\n    // An island is handed `input[key]` and cannot tell absent from explicitly undefined, so report absence-accepting and let the object emit the presence guard (#6405).\n    if (schema._zod.def.coerce)\n        return true;\n    const def = schema._zod.def;\n    switch (def.type) {\n        case \"any\":\n        case \"unknown\":\n        case \"undefined\":\n        case \"void\":\n        case \"default\":\n        case \"prefault\":\n        case \"transform\":\n        case \"custom\":\n        case \"lazy\":\n            return true;\n        case \"string\":\n        case \"number\":\n        case \"boolean\":\n        case \"bigint\":\n        case \"symbol\":\n        case \"null\":\n        case \"never\":\n        case \"nan\":\n        case \"date\":\n        case \"object\":\n        case \"array\":\n        case \"tuple\":\n        case \"record\":\n        case \"map\":\n        case \"set\":\n        case \"file\":\n        case \"template_literal\":\n            return false;\n        case \"nonoptional\":\n            // Normally rejects an absent key, but not when something inside supplies a value for it: `.default(v).optional().nonoptional()` accepts absence and yields v. Defer to the inner — over-reporting here only costs a presence check, and a fast path that wrongly rejects still falls back to the runtime.\n            return def.innerType ? fastPathAcceptsAbsence(def.innerType) : false;\n        case \"literal\":\n            return !!def.values?.includes(undefined);\n        case \"enum\":\n            return !!schema._zod.values?.has(undefined);\n        case \"optional\":\n        case \"nullable\":\n        case \"readonly\":\n        case \"success\":\n            return def.innerType ? fastPathAcceptsAbsence(def.innerType) : true;\n        case \"catch\":\n            // catch always produces a value (inner may fail → catchValue substitutes), so it accepts an absent key regardless of inner.\n            return true;\n        case \"union\":\n            return def.options ? def.options.some(fastPathAcceptsAbsence) : true;\n        case \"intersection\":\n            if (!def.left || !def.right)\n                return true;\n            return fastPathAcceptsAbsence(def.left) && fastPathAcceptsAbsence(def.right);\n        case \"pipe\":\n            return def.in ? fastPathAcceptsAbsence(def.in) : true;\n        default:\n            return true;\n    }\n}")
                                                        _stmt_stack[-1].append(value_718)
                                                        value_719 = _Cell(True)
                                                        _stmt_stack[-1].append(value_719)
                                                        value_720 = _Cell(True)
                                                        _stmt_stack[-1].append(value_720)
                                                        def value_721():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_721()
                                                            return _Function(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0, invoke, clone, state._function_code(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0), (state, ))
                                                        value_722 = _roots.keep(value_721())
                                                        value_723 = _Cell(value_722)
                                                        _stmt_stack[-1].append(value_723)
                                                        value_724 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_715, value_716, value_717, value_718, value_719, value_720, value_723)
                                                        _stmt_stack[-1].append(value_724)
                                                        value_725 = _Cell(value_724)
                                                        _stmt_stack[-1].append(value_725)
                                                        value_726 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_726)
                                                        value_727 = _Cell(value_726)
                                                        _stmt_stack[-1].append(value_727)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_728 = local_t2p_l1292_b7f473c893_7.get()
                                                                _stmt_stack[-1].append(value_728)
                                                                value_729 = _Cell(value_728)
                                                                _stmt_stack[-1].append(value_729)
                                                                value_730 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_729)
                                                                _stmt_stack[-1].append(value_730)
                                                                value_731 = _Cell(value_730)
                                                                _stmt_stack[-1].append(value_731)
                                                                value_732 = _Cell("left")
                                                                _stmt_stack[-1].append(value_732)
                                                                value_733 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_731, value_732)
                                                                _stmt_stack[-1].append(value_733)
                                                                value_734 = _Cell(value_733)
                                                                _stmt_stack[-1].append(value_734)
                                                                value_735 = _roots.keep(_Vector([value_734], 1))
                                                                local_t2p_l1312_27ee713011_735 = _roots.bind(_Cell(value_735))
                                                            value_737 = _roots.keep(local_t2p_l1312_27ee713011_735)
                                                            value_738 = value_737
                                                        value_739 = _Cell(value_738)
                                                        _stmt_stack[-1].append(value_739)
                                                        value_740 = _Cell("fastPathAcceptsAbsence")
                                                        _stmt_stack[-1].append(value_740)
                                                        value_741 = _Cell(True)
                                                        _stmt_stack[-1].append(value_741)
                                                        value_742 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_725, value_727, value_739, value_740, value_741)
                                                        _stmt_stack[-1].append(value_742)
                                                        local_t2p_l1313_2e9ecc8816_742 = value_742
                                                        _roots.scopes[-1].append(local_t2p_l1313_2e9ecc8816_742)
                                                    value_744 = local_t2p_l1313_2e9ecc8816_742
                                                    value_745 = _Cell(value_744)
                                                    _stmt_stack[-1].append(value_745)
                                                    value_746 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_745)
                                                    if value_746:
                                                        value_748 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:52342")
                                                        _stmt_stack[-1].append(value_748)
                                                        value_749 = _Cell("fastPathAcceptsAbsence")
                                                        _stmt_stack[-1].append(value_749)
                                                        value_750 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_750)
                                                        value_751 = _Cell("function fastPathAcceptsAbsence(schema) {\n    // An island is handed `input[key]` and cannot tell absent from explicitly undefined, so report absence-accepting and let the object emit the presence guard (#6405).\n    if (schema._zod.def.coerce)\n        return true;\n    const def = schema._zod.def;\n    switch (def.type) {\n        case \"any\":\n        case \"unknown\":\n        case \"undefined\":\n        case \"void\":\n        case \"default\":\n        case \"prefault\":\n        case \"transform\":\n        case \"custom\":\n        case \"lazy\":\n            return true;\n        case \"string\":\n        case \"number\":\n        case \"boolean\":\n        case \"bigint\":\n        case \"symbol\":\n        case \"null\":\n        case \"never\":\n        case \"nan\":\n        case \"date\":\n        case \"object\":\n        case \"array\":\n        case \"tuple\":\n        case \"record\":\n        case \"map\":\n        case \"set\":\n        case \"file\":\n        case \"template_literal\":\n            return false;\n        case \"nonoptional\":\n            // Normally rejects an absent key, but not when something inside supplies a value for it: `.default(v).optional().nonoptional()` accepts absence and yields v. Defer to the inner — over-reporting here only costs a presence check, and a fast path that wrongly rejects still falls back to the runtime.\n            return def.innerType ? fastPathAcceptsAbsence(def.innerType) : false;\n        case \"literal\":\n            return !!def.values?.includes(undefined);\n        case \"enum\":\n            return !!schema._zod.values?.has(undefined);\n        case \"optional\":\n        case \"nullable\":\n        case \"readonly\":\n        case \"success\":\n            return def.innerType ? fastPathAcceptsAbsence(def.innerType) : true;\n        case \"catch\":\n            // catch always produces a value (inner may fail → catchValue substitutes), so it accepts an absent key regardless of inner.\n            return true;\n        case \"union\":\n            return def.options ? def.options.some(fastPathAcceptsAbsence) : true;\n        case \"intersection\":\n            if (!def.left || !def.right)\n                return true;\n            return fastPathAcceptsAbsence(def.left) && fastPathAcceptsAbsence(def.right);\n        case \"pipe\":\n            return def.in ? fastPathAcceptsAbsence(def.in) : true;\n        default:\n            return true;\n    }\n}")
                                                        _stmt_stack[-1].append(value_751)
                                                        value_752 = _Cell(True)
                                                        _stmt_stack[-1].append(value_752)
                                                        value_753 = _Cell(True)
                                                        _stmt_stack[-1].append(value_753)
                                                        def value_754():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_754()
                                                            return _Function(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0, invoke, clone, state._function_code(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0), (state, ))
                                                        value_755 = _roots.keep(value_754())
                                                        value_756 = _Cell(value_755)
                                                        _stmt_stack[-1].append(value_756)
                                                        value_757 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_748, value_749, value_750, value_751, value_752, value_753, value_756)
                                                        _stmt_stack[-1].append(value_757)
                                                        value_758 = _Cell(value_757)
                                                        _stmt_stack[-1].append(value_758)
                                                        value_759 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_759)
                                                        value_760 = _Cell(value_759)
                                                        _stmt_stack[-1].append(value_760)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_761 = local_t2p_l1292_b7f473c893_7.get()
                                                                _stmt_stack[-1].append(value_761)
                                                                value_762 = _Cell(value_761)
                                                                _stmt_stack[-1].append(value_762)
                                                                value_763 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_762)
                                                                _stmt_stack[-1].append(value_763)
                                                                value_764 = _Cell(value_763)
                                                                _stmt_stack[-1].append(value_764)
                                                                value_765 = _Cell("right")
                                                                _stmt_stack[-1].append(value_765)
                                                                value_766 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_764, value_765)
                                                                _stmt_stack[-1].append(value_766)
                                                                value_767 = _Cell(value_766)
                                                                _stmt_stack[-1].append(value_767)
                                                                value_768 = _roots.keep(_Vector([value_767], 1))
                                                                local_t2p_l1314_037bf3f312_768 = _roots.bind(_Cell(value_768))
                                                            value_770 = _roots.keep(local_t2p_l1314_037bf3f312_768)
                                                            value_771 = value_770
                                                        value_772 = _Cell(value_771)
                                                        _stmt_stack[-1].append(value_772)
                                                        value_773 = _Cell("fastPathAcceptsAbsence")
                                                        _stmt_stack[-1].append(value_773)
                                                        value_774 = _Cell(True)
                                                        _stmt_stack[-1].append(value_774)
                                                        value_775 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_758, value_760, value_772, value_773, value_774)
                                                        _stmt_stack[-1].append(value_775)
                                                        value_747 = value_775
                                                    else:
                                                        value_776 = local_t2p_l1313_2e9ecc8816_742
                                                        value_747 = value_776
                                                    value_777 = _roots.keep(value_747)
                                                raise _Return(value_777)
                                        value_681()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_778 = local_t2p_l1294_54ab7f0ac5_40
                                    value_779 = value_778 <= 36
                                    if value_779:
                                        def value_780():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            with _roots.heap.statement_context:
                                                value_781 = local_t2p_l1292_b7f473c893_7.get()
                                                _stmt_stack[-1].append(value_781)
                                                value_782 = _Cell(value_781)
                                                _stmt_stack[-1].append(value_782)
                                                value_783 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_782)
                                                _stmt_stack[-1].append(value_783)
                                                value_784 = _Cell(value_783)
                                                _stmt_stack[-1].append(value_784)
                                                value_785 = _Cell("in")
                                                _stmt_stack[-1].append(value_785)
                                                value_786 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_784, value_785)
                                                _stmt_stack[-1].append(value_786)
                                                value_787 = _Cell(value_786)
                                                _stmt_stack[-1].append(value_787)
                                                value_788 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_787)
                                                if value_788:
                                                    value_790 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:52342")
                                                    _stmt_stack[-1].append(value_790)
                                                    value_791 = _Cell("fastPathAcceptsAbsence")
                                                    _stmt_stack[-1].append(value_791)
                                                    value_792 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_792)
                                                    value_793 = _Cell("function fastPathAcceptsAbsence(schema) {\n    // An island is handed `input[key]` and cannot tell absent from explicitly undefined, so report absence-accepting and let the object emit the presence guard (#6405).\n    if (schema._zod.def.coerce)\n        return true;\n    const def = schema._zod.def;\n    switch (def.type) {\n        case \"any\":\n        case \"unknown\":\n        case \"undefined\":\n        case \"void\":\n        case \"default\":\n        case \"prefault\":\n        case \"transform\":\n        case \"custom\":\n        case \"lazy\":\n            return true;\n        case \"string\":\n        case \"number\":\n        case \"boolean\":\n        case \"bigint\":\n        case \"symbol\":\n        case \"null\":\n        case \"never\":\n        case \"nan\":\n        case \"date\":\n        case \"object\":\n        case \"array\":\n        case \"tuple\":\n        case \"record\":\n        case \"map\":\n        case \"set\":\n        case \"file\":\n        case \"template_literal\":\n            return false;\n        case \"nonoptional\":\n            // Normally rejects an absent key, but not when something inside supplies a value for it: `.default(v).optional().nonoptional()` accepts absence and yields v. Defer to the inner — over-reporting here only costs a presence check, and a fast path that wrongly rejects still falls back to the runtime.\n            return def.innerType ? fastPathAcceptsAbsence(def.innerType) : false;\n        case \"literal\":\n            return !!def.values?.includes(undefined);\n        case \"enum\":\n            return !!schema._zod.values?.has(undefined);\n        case \"optional\":\n        case \"nullable\":\n        case \"readonly\":\n        case \"success\":\n            return def.innerType ? fastPathAcceptsAbsence(def.innerType) : true;\n        case \"catch\":\n            // catch always produces a value (inner may fail → catchValue substitutes), so it accepts an absent key regardless of inner.\n            return true;\n        case \"union\":\n            return def.options ? def.options.some(fastPathAcceptsAbsence) : true;\n        case \"intersection\":\n            if (!def.left || !def.right)\n                return true;\n            return fastPathAcceptsAbsence(def.left) && fastPathAcceptsAbsence(def.right);\n        case \"pipe\":\n            return def.in ? fastPathAcceptsAbsence(def.in) : true;\n        default:\n            return true;\n    }\n}")
                                                    _stmt_stack[-1].append(value_793)
                                                    value_794 = _Cell(True)
                                                    _stmt_stack[-1].append(value_794)
                                                    value_795 = _Cell(True)
                                                    _stmt_stack[-1].append(value_795)
                                                    def value_796():
                                                        def invoke(argument0, argument1, argument2, argument3):
                                                            return unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                        def clone():
                                                            return value_796()
                                                        return _Function(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0, invoke, clone, state._function_code(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0), (state, ))
                                                    value_797 = _roots.keep(value_796())
                                                    value_798 = _Cell(value_797)
                                                    _stmt_stack[-1].append(value_798)
                                                    value_799 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_790, value_791, value_792, value_793, value_794, value_795, value_798)
                                                    _stmt_stack[-1].append(value_799)
                                                    value_800 = _Cell(value_799)
                                                    _stmt_stack[-1].append(value_800)
                                                    value_801 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_801)
                                                    value_802 = _Cell(value_801)
                                                    _stmt_stack[-1].append(value_802)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_803 = local_t2p_l1292_b7f473c893_7.get()
                                                            _stmt_stack[-1].append(value_803)
                                                            value_804 = _Cell(value_803)
                                                            _stmt_stack[-1].append(value_804)
                                                            value_805 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_804)
                                                            _stmt_stack[-1].append(value_805)
                                                            value_806 = _Cell(value_805)
                                                            _stmt_stack[-1].append(value_806)
                                                            value_807 = _Cell("in")
                                                            _stmt_stack[-1].append(value_807)
                                                            value_808 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_806, value_807)
                                                            _stmt_stack[-1].append(value_808)
                                                            value_809 = _Cell(value_808)
                                                            _stmt_stack[-1].append(value_809)
                                                            value_810 = _roots.keep(_Vector([value_809], 1))
                                                            local_t2p_l1315_6d85839cc5_810 = _roots.bind(_Cell(value_810))
                                                        value_812 = _roots.keep(local_t2p_l1315_6d85839cc5_810)
                                                        value_813 = value_812
                                                    value_814 = _Cell(value_813)
                                                    _stmt_stack[-1].append(value_814)
                                                    value_815 = _Cell("fastPathAcceptsAbsence")
                                                    _stmt_stack[-1].append(value_815)
                                                    value_816 = _Cell(True)
                                                    _stmt_stack[-1].append(value_816)
                                                    value_817 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_800, value_802, value_814, value_815, value_816)
                                                    _stmt_stack[-1].append(value_817)
                                                    value_789 = value_817
                                                else:
                                                    value_818 = True
                                                    value_819 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_818,))
                                                    _stmt_stack[-1].append(value_819)
                                                    value_789 = value_819
                                                raise _Return(value_789)
                                        value_780()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_820 = local_t2p_l1294_54ab7f0ac5_40
                                    value_821 = value_820 <= 37
                                    if value_821:
                                        def value_822():
                                            nonlocal local_t2p_l1294_54ab7f0ac5_40
                                            _stmt_stack.append([])
                                            try:
                                                value_823 = True
                                                value_824 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_823,))
                                                _stmt_stack[-1].append(value_824)
                                                raise _Return(value_824)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_822()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_43:
                                if value_43.type_key == "_exception_8a62ca4c7905e4":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1316_94b83c0777_824 = _roots.bind(_Cell(value_43.value))
                                else:
                                    raise
                        except BaseException as value_43:
                            value_42 = value_43
                        if not isinstance(value_42, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_42):
                                    pass
                            except BaseException as value_43:
                                value_42 = value_43
                        if value_42 is not None:
                            raise value_42
            _stmt_stack.append([])
            try:
                value_826 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_826)
                raise _Return(value_826)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_040d3bfc81 = False
def fn____npm_cache_packages_e149b34141797f1bdf_040d3bfc81(state, local_t2p_l1607_c66fa577de_0, local_t2p_l1608_e83a8139ff_1, local_t2p_l1609_1393d963e2_2, local_t2p_l1610_c5bb484954_3, local_t2p_l1611_a7bad2e2da_4, local_t2p_l1612_1332455529_5, local_t2p_l1613_74a1aac59d_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_040d3bfc81"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_040d3bfc81, unit_232313f05355, unit_67ea2f6cc884, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b33c606c9e38, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_040d3bfc81:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_040d3bfc81 = True
    with state._heap.frame(state, (local_t2p_l1607_c66fa577de_0, local_t2p_l1608_e83a8139ff_1, local_t2p_l1609_1393d963e2_2, local_t2p_l1610_c5bb484954_3, local_t2p_l1611_a7bad2e2da_4, local_t2p_l1612_1332455529_5, local_t2p_l1613_74a1aac59d_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("def")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1614_dc3e676bc8_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1614_dc3e676bc8_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("innerOutput")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1615_5019fb7d16_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1615_5019fb7d16_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("outputVar")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1616_53e1bde191_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1616_53e1bde191_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l1614_dc3e676bc8_10
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1612_1332455529_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("_zod")
                _stmt_stack[-1].append(value_24)
                value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("def")
                _stmt_stack[-1].append(value_27)
                value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l1615_5019fb7d16_14
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:34243")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("generateCheck")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(4.0)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("function generateCheck(doc, ctx, schema, accessor, needsValue = true) {\n    const def = schema._zod.def;\n    const type = def.type;\n    // A coercing schema would compile to the bare type test and reject what it should convert; inside a union that reads as a rejected branch, so refuse at codegen.\n    if (def.coerce) {\n        throw new ZodCompileUnsupportedError(`coercion (z.coerce.${type}())`);\n    }\n    // A node builds its output when its caller reads one, or when it carries checks of its own, since a check reads what was built. One polarity for the whole walk: this is what the node does, and it is what its children are told they need.\n    const buildsValue = needsValue || !!def.checks?.length;\n    let typeAccessor;\n    switch (type) {\n        case \"string\":\n            typeAccessor = generateStringCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"number\":\n            typeAccessor = generateNumberCheck(doc, schema, accessor);\n            break;\n        case \"boolean\":\n            typeAccessor = generateBooleanCheck(doc, accessor);\n            break;\n        case \"bigint\":\n            typeAccessor = generateBigIntCheck(doc, schema, accessor);\n            break;\n        case \"symbol\":\n            typeAccessor = generateSymbolCheck(doc, accessor);\n            break;\n        case \"undefined\":\n            typeAccessor = generateUndefinedCheck(doc, accessor);\n            break;\n        case \"null\":\n            typeAccessor = generateNullCheck(doc, accessor);\n            break;\n        case \"any\":\n        case \"unknown\":\n            // No check needed - pass through\n            typeAccessor = accessor;\n            break;\n        case \"never\":\n            doc.write(\"return INVALID;\");\n            typeAccessor = accessor;\n            break;\n        case \"void\":\n            typeAccessor = generateVoidCheck(doc, accessor);\n            break;\n        case \"nan\":\n            typeAccessor = generateNaNCheck(doc, accessor);\n            break;\n        case \"date\":\n            typeAccessor = generateDateCheck(doc, accessor);\n            break;\n        case \"object\":\n            typeAccessor = generateObjectCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"optional\":\n            typeAccessor = generateOptionalCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"nullable\":\n            typeAccessor = generateNullableCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"array\":\n            typeAccessor = generateArrayCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"literal\":\n            typeAccessor = generateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"enum\":\n            typeAccessor = generateEnumCheck(doc, ctx, schema, accessor);\n            break;\n        case \"readonly\": {\n            const innerOut = generateWrapperCheck(doc, ctx, schema, accessor);\n            // Runtime freezes the parsed value (schemas.ts handleReadonlyResult).\n            const frozenVar = newVar(ctx);\n            doc.write(`const ${frozenVar} = Object.freeze(${innerOut});`);\n            typeAccessor = frozenVar;\n            break;\n        }\n        case \"success\":\n            // Runtime output is `issues.length === 0`. The fast path only reaches\n            // here when the inner check passed (failure returns INVALID and the\n            // runtime fallback reproduces the inner issues), so the output is\n            // always `true`.\n            generateWrapperCheck(doc, ctx, schema, accessor);\n            typeAccessor = \"true\";\n            break;\n        case \"default\":\n        case \"prefault\":\n            typeAccessor = generateDefaultCheck(doc, ctx, schema, accessor);\n            break;\n        case \"nonoptional\":\n            typeAccessor = generateNonOptionalCheck(doc, ctx, schema, accessor);\n            break;\n        case \"tuple\":\n            typeAccessor = generateTupleCheck(doc, ctx, schema, accessor);\n            break;\n        case \"union\":\n            typeAccessor = generateUnionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"intersection\":\n            typeAccessor = generateIntersectionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"record\":\n            typeAccessor = generateRecordCheck(doc, ctx, schema, accessor);\n            break;\n        case \"map\":\n            typeAccessor = generateMapCheck(doc, ctx, schema, accessor);\n            break;\n        case \"set\":\n            typeAccessor = generateSetCheck(doc, ctx, schema, accessor);\n            break;\n        case \"file\":\n            typeAccessor = generateFileCheck(doc, accessor);\n            break;\n        case \"template_literal\":\n            typeAccessor = generateTemplateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"lazy\":\n            typeAccessor = generateLazyCheck(doc, ctx, schema, accessor);\n            break;\n        case \"pipe\":\n            typeAccessor = generatePipeCheck(doc, ctx, schema, accessor);\n            break;\n        case \"custom\":\n            typeAccessor = generateCustomCheck(doc, ctx, schema, accessor);\n            break;\n        case \"transform\":\n            typeAccessor = generateTransformCheck(doc, ctx, schema, accessor);\n            break;\n        case \"catch\":\n            typeAccessor = generateCatchCheck(doc, ctx, schema, accessor);\n            break;\n        default: {\n            void type;\n            throw new ZodCompileUnsupportedError(`schema type ${type}`);\n        }\n    }\n    // a node that built nothing has no checks to run: not building requires an empty check list\n    if (typeAccessor === null)\n        return null;\n    // Generate checks after the type-specific validation (may transform value)\n    return generateChecks(doc, ctx, schema, typeAccessor);\n}")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(True)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(True)
                _stmt_stack[-1].append(value_38)
                def value_39():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_39()
                    return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d), (state, ))
                value_40 = _roots.keep(value_39())
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_33, value_34, value_35, value_36, value_37, value_38, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l1610_c5bb484954_3.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l1611_a7bad2e2da_4.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l1614_dc3e676bc8_10
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell("innerType")
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_53, value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l1613_74a1aac59d_6.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _roots.keep(_Vector([value_47, value_49, value_56, value_58], 4))
                        local_t2p_l1617_f1611a09e7_59 = _roots.bind(_Cell(value_59))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_61 = _roots.keep(local_t2p_l1617_f1611a09e7_59)
                    value_62 = value_61
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("generateCheck")
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(True)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_43, value_45, value_63, value_64, value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_67)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_69 = local_t2p_l1616_53e1bde191_18
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell("newVar")
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(1.0)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(True)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(True)
                _stmt_stack[-1].append(value_76)
                def value_77():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_77()
                    return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                value_78 = _roots.keep(value_77())
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_71, value_72, value_73, value_74, value_75, value_76, value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                with _roots.heap.scope_context:
                    try:
                        value_84 = local_t2p_l1611_a7bad2e2da_4.get()
                        value_85 = _Cell(value_84)
                        value_86 = _Vector([value_85], 1)
                        local_t2p_l1618_0b7ee226e5_86 = _roots.bind(_Cell(value_86))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_88 = _roots.keep(local_t2p_l1618_0b7ee226e5_86)
                    value_89 = value_88
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell("newVar")
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(True)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_81, value_83, value_90, value_91, value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_70, value_94)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_96 = local_t2p_l1610_c5bb484954_3.get()
                        local_t2p_l1619_815cffc3c1_96 = value_96
                        _roots.scopes[-1].append(local_t2p_l1619_815cffc3c1_96)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_98 = local_t2p_l1619_815cffc3c1_96
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = "write"
                        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_99, value_102)
                        _stmt_stack[-1].append(value_103)
                        local_t2p_l1620_77574b5ffb_103 = value_103
                        _roots.scopes[-1].append(local_t2p_l1620_77574b5ffb_103)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_105 = local_t2p_l1619_815cffc3c1_96
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = local_t2p_l1620_77574b5ffb_103
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_106, value_108)
                        _stmt_stack[-1].append(value_109)
                        local_t2p_l1621_5eca5aa561_109 = value_109
                        _roots.scopes[-1].append(local_t2p_l1621_5eca5aa561_109)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_111 = local_t2p_l1621_5eca5aa561_109
                    value_112 = _Cell(value_111)
                    _stmt_stack[-1].append(value_112)
                    value_113 = local_t2p_l1619_815cffc3c1_96
                    value_114 = _Cell(value_113)
                    _stmt_stack[-1].append(value_114)
                    value_115 = local_t2p_l1620_77574b5ffb_103
                    value_116 = _Cell(value_115)
                    _stmt_stack[-1].append(value_116)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_117 = "const "
                            value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_117,))
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = local_t2p_l1616_53e1bde191_18
                            value_121 = _Cell(value_120)
                            _stmt_stack[-1].append(value_121)
                            value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121)
                            _stmt_stack[-1].append(value_122)
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_123)
                            _stmt_stack[-1].append(value_124)
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_119, value_125)
                            _stmt_stack[-1].append(value_126)
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = " = "
                            value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_128,))
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = local_t2p_l1615_5019fb7d16_14
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = ";"
                            value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_137,))
                            _stmt_stack[-1].append(value_138)
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_136, value_139)
                            _stmt_stack[-1].append(value_140)
                            value_141 = _Cell(value_140)
                            _stmt_stack[-1].append(value_141)
                            value_142 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_130, value_141)
                            _stmt_stack[-1].append(value_142)
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_127, value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = _roots.keep(_Vector([value_145], 1))
                            local_t2p_l1622_fa4d1e5576_146 = _roots.bind(_Cell(value_146))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_148 = _roots.keep(local_t2p_l1622_fa4d1e5576_146)
                        value_149 = value_148
                    value_150 = _Cell(value_149)
                    _stmt_stack[-1].append(value_150)
                    value_151 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_112, value_114, value_116, value_150)
                    _stmt_stack[-1].append(value_151)
                    value_152 = value_151
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_153 = local_t2p_l1610_c5bb484954_3.get()
                        local_t2p_l1623_8aa01d5e3c_153 = value_153
                        _roots.scopes[-1].append(local_t2p_l1623_8aa01d5e3c_153)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_155 = local_t2p_l1623_8aa01d5e3c_153
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = "write"
                        value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_157,))
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_156, value_159)
                        _stmt_stack[-1].append(value_160)
                        local_t2p_l1624_6b6b94acf3_160 = value_160
                        _roots.scopes[-1].append(local_t2p_l1624_6b6b94acf3_160)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_162 = local_t2p_l1623_8aa01d5e3c_153
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = local_t2p_l1624_6b6b94acf3_160
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        value_166 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_163, value_165)
                        _stmt_stack[-1].append(value_166)
                        local_t2p_l1625_475a7b3033_166 = value_166
                        _roots.scopes[-1].append(local_t2p_l1625_475a7b3033_166)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_168 = local_t2p_l1625_475a7b3033_166
                    value_169 = _Cell(value_168)
                    _stmt_stack[-1].append(value_169)
                    value_170 = local_t2p_l1623_8aa01d5e3c_153
                    value_171 = _Cell(value_170)
                    _stmt_stack[-1].append(value_171)
                    value_172 = local_t2p_l1624_6b6b94acf3_160
                    value_173 = _Cell(value_172)
                    _stmt_stack[-1].append(value_173)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_174 = "if ("
                            value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
                            _stmt_stack[-1].append(value_175)
                            value_176 = _Cell(value_175)
                            _stmt_stack[-1].append(value_176)
                            value_177 = local_t2p_l1616_53e1bde191_18
                            value_178 = _Cell(value_177)
                            _stmt_stack[-1].append(value_178)
                            value_179 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_178)
                            _stmt_stack[-1].append(value_179)
                            value_180 = _Cell(value_179)
                            _stmt_stack[-1].append(value_180)
                            value_181 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_180)
                            _stmt_stack[-1].append(value_181)
                            value_182 = _Cell(value_181)
                            _stmt_stack[-1].append(value_182)
                            value_183 = " === undefined) return INVALID;"
                            value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_183,))
                            _stmt_stack[-1].append(value_184)
                            value_185 = _Cell(value_184)
                            _stmt_stack[-1].append(value_185)
                            value_186 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_182, value_185)
                            _stmt_stack[-1].append(value_186)
                            value_187 = _Cell(value_186)
                            _stmt_stack[-1].append(value_187)
                            value_188 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_176, value_187)
                            _stmt_stack[-1].append(value_188)
                            value_189 = _Cell(value_188)
                            _stmt_stack[-1].append(value_189)
                            value_190 = _roots.keep(_Vector([value_189], 1))
                            local_t2p_l1626_4b7331ba58_190 = _roots.bind(_Cell(value_190))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_192 = _roots.keep(local_t2p_l1626_4b7331ba58_190)
                        value_193 = value_192
                    value_194 = _Cell(value_193)
                    _stmt_stack[-1].append(value_194)
                    value_195 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_169, value_171, value_173, value_194)
                    _stmt_stack[-1].append(value_195)
                    value_196 = value_195
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_197 = local_t2p_l1616_53e1bde191_18
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_198)
                _stmt_stack[-1].append(value_199)
                _roots.operands[0].append(value_199)
                return value_199
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_200)
                return value_200
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_39d50c8421 = False
def fn____npm_cache_packages_e149b34141797f1bdf_39d50c8421(state, local_t2p_l2135_a8c0a85d66_0, local_t2p_l2136_a5b7911545_1, local_t2p_l2137_bb41b57ae8_2, local_t2p_l2138_70ba8f31e4_3, local_t2p_l2139_af7692fc3a_4, local_t2p_l2140_a332380b36_5, local_t2p_l2141_f343ed8047_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_39d50c8421"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_39d50c8421, unit_232313f05355, unit_8bbb157562b1, unit_932fa0dc201b, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_39d50c8421:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_39d50c8421 = True
    with state._heap.frame(state, (local_t2p_l2135_a8c0a85d66_0, local_t2p_l2136_a5b7911545_1, local_t2p_l2137_bb41b57ae8_2, local_t2p_l2138_70ba8f31e4_3, local_t2p_l2139_af7692fc3a_4, local_t2p_l2140_a332380b36_5, local_t2p_l2141_f343ed8047_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("pattern")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l2142_9ddc4df635_10 = value_10
                _roots.scopes[-1].append(local_t2p_l2142_9ddc4df635_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_12 = local_t2p_l2138_70ba8f31e4_3.get()
                        local_t2p_l2143_af3c324277_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l2143_af3c324277_12)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l2143_af3c324277_12
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = "write"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l2144_a848b50348_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2144_a848b50348_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l2143_af3c324277_12
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l2144_a848b50348_19
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_22, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l2145_586903718d_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l2145_586903718d_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l2145_586903718d_25
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l2143_af3c324277_12
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l2144_a848b50348_19
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_33 = "if (typeof "
                            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l2141_f343ed8047_6.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = " !== \"string\") return INVALID;"
                            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_39, value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_35, value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _roots.keep(_Vector([value_46], 1))
                            local_t2p_l2146_336636d9f4_47 = _roots.bind(_Cell(value_47))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_49 = _roots.keep(local_t2p_l2146_336636d9f4_47)
                        value_50 = value_49
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_28, value_30, value_32, value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = value_52
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l2142_9ddc4df635_10
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l2140_a332380b36_5.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("_zod")
                _stmt_stack[-1].append(value_58)
                value_59 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_57, value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell("pattern")
                _stmt_stack[-1].append(value_61)
                value_62 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_60, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_55, value_63)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_65 = local_t2p_l2142_9ddc4df635_10
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_68)
                if value_69:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_70 = _Cell("patternConst")
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell(False)
                            _stmt_stack[-1].append(value_71)
                            value_72 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_70, value_71)
                            _stmt_stack[-1].append(value_72)
                            local_t2p_l2147_f4b405b5bc_72 = value_72
                            _roots.scopes[-1].append(local_t2p_l2147_f4b405b5bc_72)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_74 = local_t2p_l2147_f4b405b5bc_72
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185")
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell("addConstant")
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(2.0)
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell("function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}")
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(True)
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(True)
                            _stmt_stack[-1].append(value_81)
                            def value_82():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_82()
                                return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
                            value_83 = _roots.keep(value_82())
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_76, value_77, value_78, value_79, value_80, value_81, value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_89 = local_t2p_l2139_af7692fc3a_4.get()
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = local_t2p_l2142_9ddc4df635_10
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = _roots.keep(_Vector([value_90, value_94], 2))
                                    local_t2p_l2148_b0c31e9121_95 = _roots.bind(_Cell(value_95))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_97 = _roots.keep(local_t2p_l2148_b0c31e9121_95)
                                value_98 = value_97
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = _Cell("addConstant")
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell(True)
                            _stmt_stack[-1].append(value_101)
                            value_102 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_86, value_88, value_99, value_100, value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_75, value_103)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_105 = local_t2p_l2138_70ba8f31e4_3.get()
                                    local_t2p_l2149_7e8e6a5ec7_105 = value_105
                                    _roots.scopes[-1].append(local_t2p_l2149_7e8e6a5ec7_105)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_107 = local_t2p_l2149_7e8e6a5ec7_105
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = "write"
                                    value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_109,))
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = _Cell(value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_108, value_111)
                                    _stmt_stack[-1].append(value_112)
                                    local_t2p_l2150_67249b4711_112 = value_112
                                    _roots.scopes[-1].append(local_t2p_l2150_67249b4711_112)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_114 = local_t2p_l2149_7e8e6a5ec7_105
                                    value_115 = _Cell(value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = local_t2p_l2150_67249b4711_112
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_115, value_117)
                                    _stmt_stack[-1].append(value_118)
                                    local_t2p_l2151_c22b369a8e_118 = value_118
                                    _roots.scopes[-1].append(local_t2p_l2151_c22b369a8e_118)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_120 = local_t2p_l2151_c22b369a8e_118
                                value_121 = _Cell(value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = local_t2p_l2149_7e8e6a5ec7_105
                                value_123 = _Cell(value_122)
                                _stmt_stack[-1].append(value_123)
                                value_124 = local_t2p_l2150_67249b4711_112
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_126 = ""
                                        value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_126,))
                                        _stmt_stack[-1].append(value_127)
                                        value_128 = _Cell(value_127)
                                        _stmt_stack[-1].append(value_128)
                                        value_129 = local_t2p_l2147_f4b405b5bc_72
                                        value_130 = _Cell(value_129)
                                        _stmt_stack[-1].append(value_130)
                                        value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_130)
                                        _stmt_stack[-1].append(value_131)
                                        value_132 = _Cell(value_131)
                                        _stmt_stack[-1].append(value_132)
                                        value_133 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_132)
                                        _stmt_stack[-1].append(value_133)
                                        value_134 = _Cell(value_133)
                                        _stmt_stack[-1].append(value_134)
                                        value_135 = ".lastIndex = 0;"
                                        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_135,))
                                        _stmt_stack[-1].append(value_136)
                                        value_137 = _Cell(value_136)
                                        _stmt_stack[-1].append(value_137)
                                        value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_134, value_137)
                                        _stmt_stack[-1].append(value_138)
                                        value_139 = _Cell(value_138)
                                        _stmt_stack[-1].append(value_139)
                                        value_140 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_128, value_139)
                                        _stmt_stack[-1].append(value_140)
                                        value_141 = _Cell(value_140)
                                        _stmt_stack[-1].append(value_141)
                                        value_142 = _roots.keep(_Vector([value_141], 1))
                                        local_t2p_l2152_c7ee8a98fe_142 = _roots.bind(_Cell(value_142))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_144 = _roots.keep(local_t2p_l2152_c7ee8a98fe_142)
                                    value_145 = value_144
                                value_146 = _Cell(value_145)
                                _stmt_stack[-1].append(value_146)
                                value_147 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_121, value_123, value_125, value_146)
                                _stmt_stack[-1].append(value_147)
                                value_148 = value_147
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_149 = local_t2p_l2138_70ba8f31e4_3.get()
                                    local_t2p_l2153_4c8d611b52_149 = value_149
                                    _roots.scopes[-1].append(local_t2p_l2153_4c8d611b52_149)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_151 = local_t2p_l2153_4c8d611b52_149
                                    value_152 = _Cell(value_151)
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = "write"
                                    value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = _Cell(value_154)
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_152, value_155)
                                    _stmt_stack[-1].append(value_156)
                                    local_t2p_l2154_e34bf3a406_156 = value_156
                                    _roots.scopes[-1].append(local_t2p_l2154_e34bf3a406_156)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_158 = local_t2p_l2153_4c8d611b52_149
                                    value_159 = _Cell(value_158)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = local_t2p_l2154_e34bf3a406_156
                                    value_161 = _Cell(value_160)
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_159, value_161)
                                    _stmt_stack[-1].append(value_162)
                                    local_t2p_l2155_4d58ccb075_162 = value_162
                                    _roots.scopes[-1].append(local_t2p_l2155_4d58ccb075_162)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_164 = local_t2p_l2155_4d58ccb075_162
                                value_165 = _Cell(value_164)
                                _stmt_stack[-1].append(value_165)
                                value_166 = local_t2p_l2153_4c8d611b52_149
                                value_167 = _Cell(value_166)
                                _stmt_stack[-1].append(value_167)
                                value_168 = local_t2p_l2154_e34bf3a406_156
                                value_169 = _Cell(value_168)
                                _stmt_stack[-1].append(value_169)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_170 = "if (!"
                                        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_170,))
                                        _stmt_stack[-1].append(value_171)
                                        value_172 = _Cell(value_171)
                                        _stmt_stack[-1].append(value_172)
                                        value_173 = local_t2p_l2147_f4b405b5bc_72
                                        value_174 = _Cell(value_173)
                                        _stmt_stack[-1].append(value_174)
                                        value_175 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_174)
                                        _stmt_stack[-1].append(value_175)
                                        value_176 = _Cell(value_175)
                                        _stmt_stack[-1].append(value_176)
                                        value_177 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_176)
                                        _stmt_stack[-1].append(value_177)
                                        value_178 = _Cell(value_177)
                                        _stmt_stack[-1].append(value_178)
                                        value_179 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_172, value_178)
                                        _stmt_stack[-1].append(value_179)
                                        value_180 = _Cell(value_179)
                                        _stmt_stack[-1].append(value_180)
                                        value_181 = ".test("
                                        value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_181,))
                                        _stmt_stack[-1].append(value_182)
                                        value_183 = _Cell(value_182)
                                        _stmt_stack[-1].append(value_183)
                                        value_184 = local_t2p_l2141_f343ed8047_6.get()
                                        _stmt_stack[-1].append(value_184)
                                        value_185 = _Cell(value_184)
                                        _stmt_stack[-1].append(value_185)
                                        value_186 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_185)
                                        _stmt_stack[-1].append(value_186)
                                        value_187 = _Cell(value_186)
                                        _stmt_stack[-1].append(value_187)
                                        value_188 = ")) return INVALID;"
                                        value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_188,))
                                        _stmt_stack[-1].append(value_189)
                                        value_190 = _Cell(value_189)
                                        _stmt_stack[-1].append(value_190)
                                        value_191 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_187, value_190)
                                        _stmt_stack[-1].append(value_191)
                                        value_192 = _Cell(value_191)
                                        _stmt_stack[-1].append(value_192)
                                        value_193 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_183, value_192)
                                        _stmt_stack[-1].append(value_193)
                                        value_194 = _Cell(value_193)
                                        _stmt_stack[-1].append(value_194)
                                        value_195 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_180, value_194)
                                        _stmt_stack[-1].append(value_195)
                                        value_196 = _Cell(value_195)
                                        _stmt_stack[-1].append(value_196)
                                        value_197 = _roots.keep(_Vector([value_196], 1))
                                        local_t2p_l2156_3417de69d5_197 = _roots.bind(_Cell(value_197))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_199 = _roots.keep(local_t2p_l2156_3417de69d5_197)
                                    value_200 = value_199
                                value_201 = _Cell(value_200)
                                _stmt_stack[-1].append(value_201)
                                value_202 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_165, value_167, value_169, value_201)
                                _stmt_stack[-1].append(value_202)
                                value_203 = value_202
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_204 = local_t2p_l2141_f343ed8047_6.get()
                _roots.operands[0].append(value_204)
                return value_204
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_205)
                return value_205
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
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
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e940a98acd.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_2)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_e940a98acd.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_e940a98acd.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_aadba17e03 = False
def fn____npm_cache_packages_e149b34141797f1bdf_aadba17e03(state, local_t2p_l2640_114ba95d4a_0, local_t2p_l2641_2af6a898cf_1, local_t2p_l2642_8807389f7f_2, local_t2p_l2643_b630276fe1_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aadba17e03"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aadba17e03, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aadba17e03:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aadba17e03 = True
    with state._heap.frame(state, (local_t2p_l2640_114ba95d4a_0, local_t2p_l2641_2af6a898cf_1, local_t2p_l2642_8807389f7f_2, local_t2p_l2643_b630276fe1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2641_2af6a898cf_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2643_b630276fe1_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2640_114ba95d4a_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2643_b630276fe1_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2643_b630276fe1_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2643_b630276fe1_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2643_b630276fe1_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = fn____npm_cache_packages_e149b34141797f1bdf_040d3bfc81(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bd16192313 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bd16192313(state, local_t2p_l2644_0ead6f4b59_0, local_t2p_l2645_da16324bab_1, local_t2p_l2646_8ecc23b773_2, local_t2p_l2647_a934dd05c8_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bd16192313"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bd16192313, unit_b33c606c9e38, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bd16192313:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bd16192313 = True
    with state._heap.frame(state, (local_t2p_l2644_0ead6f4b59_0, local_t2p_l2645_da16324bab_1, local_t2p_l2646_8ecc23b773_2, local_t2p_l2647_a934dd05c8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2645_da16324bab_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2647_a934dd05c8_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2644_0ead6f4b59_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2647_a934dd05c8_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2647_a934dd05c8_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2647_a934dd05c8_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2647_a934dd05c8_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_f5fe81bc1b(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6d31d188a1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6d31d188a1(state, local_t2p_l2984_cbe4bb373e_0, local_t2p_l2985_684f23c99a_1, local_t2p_l2986_928f54bfa2_2, local_t2p_l2987_500d4e8520_3, local_t2p_l2988_e06f566516_4, local_t2p_l2989_ac45644fe9_5, local_t2p_l2990_f665050296_6, local_t2p_l2991_8388de3926_7, local_t2p_l2992_3109e5909f_8):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6d31d188a1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d31d188a1, unit_932fa0dc201b, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d31d188a1:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d31d188a1 = True
    with state._heap.frame(state, (local_t2p_l2984_cbe4bb373e_0, local_t2p_l2985_684f23c99a_1, local_t2p_l2986_928f54bfa2_2, local_t2p_l2987_500d4e8520_3, local_t2p_l2988_e06f566516_4, local_t2p_l2989_ac45644fe9_5, local_t2p_l2990_f665050296_6, local_t2p_l2991_8388de3926_7, local_t2p_l2992_3109e5909f_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l2984_cbe4bb373e_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2985_684f23c99a_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2986_928f54bfa2_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2987_500d4e8520_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l2988_e06f566516_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l2992_3109e5909f_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l2989_ac45644fe9_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l2990_f665050296_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2992_3109e5909f_8.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(0.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_e43607672b(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f7a2977084 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f7a2977084(state, local_t2p_l3667_cfeaf7a61b_0, local_t2p_l3668_17c4249efd_1, local_t2p_l3669_28d9a25999_2, local_t2p_l3670_662bef432c_3, local_t2p_l3671_de64281709_4, local_t2p_l3672_feb43a1c7b_5, local_t2p_l3673_2db817e351_6, local_t2p_l3674_1a2dc82137_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f7a2977084"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f7a2977084, unit_71e806ae5b9b, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f7a2977084:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_4 as unit_71e806ae5b9b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f7a2977084 = True
    with state._heap.frame(state, (local_t2p_l3667_cfeaf7a61b_0, local_t2p_l3668_17c4249efd_1, local_t2p_l3669_28d9a25999_2, local_t2p_l3670_662bef432c_3, local_t2p_l3671_de64281709_4, local_t2p_l3672_feb43a1c7b_5, local_t2p_l3673_2db817e351_6, local_t2p_l3674_1a2dc82137_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l3667_cfeaf7a61b_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3668_17c4249efd_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3669_28d9a25999_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3670_662bef432c_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3674_1a2dc82137_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l3671_de64281709_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l3672_feb43a1c7b_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l3674_1a2dc82137_7.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_5ba7ea80ec(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_27)
                _stmt_stack[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f71a020b06 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f71a020b06(state, local_t2p_l3691_9acec7227e_0, local_t2p_l3692_0d13699563_1, local_t2p_l3693_7a49d0b60d_2, local_t2p_l3694_e27f55dbb3_3, local_t2p_l3695_f68f722cfb_4, local_t2p_l3696_7c69511e53_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f71a020b06"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f71a020b06, unit_20d5a04e0279, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f71a020b06:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_e as unit_20d5a04e0279
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f71a020b06 = True
    with state._heap.frame(state, (local_t2p_l3691_9acec7227e_0, local_t2p_l3692_0d13699563_1, local_t2p_l3693_7a49d0b60d_2, local_t2p_l3694_e27f55dbb3_3, local_t2p_l3695_f68f722cfb_4, local_t2p_l3696_7c69511e53_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l3696_7c69511e53_5.get()
                        local_t2p_l3697_0ed6e7213b_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l3697_0ed6e7213b_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l3697_0ed6e7213b_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "write"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l3698_33bfa3e7a8_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l3698_33bfa3e7a8_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l3697_0ed6e7213b_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l3698_33bfa3e7a8_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l3699_4656f2df03_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l3699_4656f2df03_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l3699_4656f2df03_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l3697_0ed6e7213b_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l3698_33bfa3e7a8_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = "const inner = "
                            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l3691_9acec7227e_0.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = "();"
                            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_36, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_30, value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _roots.keep(_Vector([value_43], 1))
                            local_t2p_l3700_01e24e11b6_44 = _roots.bind(_Cell(value_44))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_46 = _roots.keep(local_t2p_l3700_01e24e11b6_44)
                        value_47 = value_46
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = value_49
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_51 = local_t2p_l3696_7c69511e53_5.get()
                        local_t2p_l3701_cec40bec24_51 = value_51
                        _roots.scopes[-1].append(local_t2p_l3701_cec40bec24_51)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_53 = local_t2p_l3701_cec40bec24_51
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = "write"
                        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_54, value_57)
                        _stmt_stack[-1].append(value_58)
                        local_t2p_l3702_87766ec3db_58 = value_58
                        _roots.scopes[-1].append(local_t2p_l3702_87766ec3db_58)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_60 = local_t2p_l3701_cec40bec24_51
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l3702_87766ec3db_58
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_61, value_63)
                        _stmt_stack[-1].append(value_64)
                        local_t2p_l3703_e8ba2872d7_64 = value_64
                        _roots.scopes[-1].append(local_t2p_l3703_e8ba2872d7_64)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_66 = local_t2p_l3703_e8ba2872d7_64
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = local_t2p_l3701_cec40bec24_51
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = local_t2p_l3702_87766ec3db_58
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_72 = ""
                            value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = local_t2p_l3692_0d13699563_1.get()
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = ".parser = function(input) {"
                            value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
                            _stmt_stack[-1].append(value_82)
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_80, value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_74, value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = _roots.keep(_Vector([value_87], 1))
                            local_t2p_l3704_39d18b219f_88 = _roots.bind(_Cell(value_88))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_90 = _roots.keep(local_t2p_l3704_39d18b219f_88)
                        value_91 = value_90
                    value_92 = _Cell(value_91)
                    _stmt_stack[-1].append(value_92)
                    value_93 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_67, value_69, value_71, value_92)
                    _stmt_stack[-1].append(value_93)
                    value_94 = value_93
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_95 = local_t2p_l3696_7c69511e53_5.get()
                        local_t2p_l3705_091cac394d_95 = value_95
                        _roots.scopes[-1].append(local_t2p_l3705_091cac394d_95)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_97 = local_t2p_l3705_091cac394d_95
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = "indented"
                        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_99,))
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_98, value_101)
                        _stmt_stack[-1].append(value_102)
                        local_t2p_l3706_1a7809a3b3_102 = value_102
                        _roots.scopes[-1].append(local_t2p_l3706_1a7809a3b3_102)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_104 = local_t2p_l3705_091cac394d_95
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l3706_1a7809a3b3_102
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_105, value_107)
                        _stmt_stack[-1].append(value_108)
                        local_t2p_l3707_8e6f85028d_108 = value_108
                        _roots.scopes[-1].append(local_t2p_l3707_8e6f85028d_108)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_110 = local_t2p_l3707_8e6f85028d_108
                    value_111 = _Cell(value_110)
                    _stmt_stack[-1].append(value_111)
                    value_112 = local_t2p_l3705_091cac394d_95
                    value_113 = _Cell(value_112)
                    _stmt_stack[-1].append(value_113)
                    value_114 = local_t2p_l3706_1a7809a3b3_102
                    value_115 = _Cell(value_114)
                    _stmt_stack[-1].append(value_115)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_116 = _Cell("")
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(1.0)
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell("(d2) => {\n            // Use runtime Zod parsing - this correctly handles recursive schemas Pass an empty ctx like runtimeRun does — runtime parsers read ctx.skipChecks/ctx.direction unconditionally and crash on undefined.\n            d2.write(`const result = inner._zod.run({ value: input, issues: [] }, {});`);\n            d2.write(`return result.issues.length === 0 ? result.value : INVALID;`);\n        }")
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell(False)
                            _stmt_stack[-1].append(value_119)
                            value_120 = _Cell(True)
                            _stmt_stack[-1].append(value_120)
                            def value_121():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_97a5f2acab(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_121()
                                return _Function(unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_97a5f2acab, invoke, clone, state._function_code(unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_97a5f2acab), (state, ))
                            value_122 = _roots.keep(value_121())
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_116, value_117, value_118, value_119, value_120, value_123)
                            _stmt_stack[-1].append(value_124)
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = _roots.keep(_Vector([value_125], 1))
                            local_t2p_l3708_46c61a7bf1_126 = _roots.bind(_Cell(value_126))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_128 = _roots.keep(local_t2p_l3708_46c61a7bf1_126)
                        value_129 = value_128
                    value_130 = _Cell(value_129)
                    _stmt_stack[-1].append(value_130)
                    value_131 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_111, value_113, value_115, value_130)
                    _stmt_stack[-1].append(value_131)
                    value_132 = value_131
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_133 = local_t2p_l3696_7c69511e53_5.get()
                        local_t2p_l3709_2d377a3025_133 = value_133
                        _roots.scopes[-1].append(local_t2p_l3709_2d377a3025_133)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_135 = local_t2p_l3709_2d377a3025_133
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = "write"
                        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_137,))
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_136, value_139)
                        _stmt_stack[-1].append(value_140)
                        local_t2p_l3710_0ba0b3652c_140 = value_140
                        _roots.scopes[-1].append(local_t2p_l3710_0ba0b3652c_140)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_142 = local_t2p_l3709_2d377a3025_133
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = local_t2p_l3710_0ba0b3652c_140
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_143, value_145)
                        _stmt_stack[-1].append(value_146)
                        local_t2p_l3711_16f2f53b3b_146 = value_146
                        _roots.scopes[-1].append(local_t2p_l3711_16f2f53b3b_146)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_148 = local_t2p_l3711_16f2f53b3b_146
                    value_149 = _Cell(value_148)
                    _stmt_stack[-1].append(value_149)
                    value_150 = local_t2p_l3709_2d377a3025_133
                    value_151 = _Cell(value_150)
                    _stmt_stack[-1].append(value_151)
                    value_152 = local_t2p_l3710_0ba0b3652c_140
                    value_153 = _Cell(value_152)
                    _stmt_stack[-1].append(value_153)
                    with _roots.heap.scope_context:
                        try:
                            value_154 = "};"
                            value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_154,))
                            value_156 = _Cell(value_155)
                            value_157 = _Vector([value_156], 1)
                            local_t2p_l3712_0de46df8c1_157 = _roots.bind(_Cell(value_157))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_159 = _roots.keep(local_t2p_l3712_0de46df8c1_157)
                        value_160 = value_159
                    value_161 = _Cell(value_160)
                    _stmt_stack[-1].append(value_161)
                    value_162 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_149, value_151, value_153, value_161)
                    _stmt_stack[-1].append(value_162)
                    value_163 = value_162
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_164)
                return value_164
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fd2f9a1e64 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fd2f9a1e64(state, local_t2p_l3719_cfd931711f_0, local_t2p_l3720_1b1450e5c8_1, local_t2p_l3721_142ef24494_2, local_t2p_l3722_5c14e8ee6e_3, local_t2p_l3723_a1300b7e6f_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fd2f9a1e64"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd2f9a1e64, unit_116b1926e7a0, unit_232313f05355, unit_2fd2b32da27f, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd2f9a1e64:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_6 as unit_116b1926e7a0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd2f9a1e64 = True
    with state._heap.frame(state, (local_t2p_l3719_cfd931711f_0, local_t2p_l3720_1b1450e5c8_1, local_t2p_l3721_142ef24494_2, local_t2p_l3722_5c14e8ee6e_3, local_t2p_l3723_a1300b7e6f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("fakePayload")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l3724_aeb2fec6c3_8 = value_8
                _roots.scopes[-1].append(local_t2p_l3724_aeb2fec6c3_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = _Cell("result")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l3725_272d9ce349_12 = value_12
                _roots.scopes[-1].append(local_t2p_l3725_272d9ce349_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l3724_aeb2fec6c3_8
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_16 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l3726_9d3c5b6680_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l3726_9d3c5b6680_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l3726_9d3c5b6680_16
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell("value")
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l3723_a1300b7e6f_4.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_19, value_20, value_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l3726_9d3c5b6680_16
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("issues")
                        _stmt_stack[-1].append(value_26)
                        with _roots.heap.scope_context:
                            try:
                                value_27 = _Vector([], 0)
                                local_t2p_l3727_18fc6cadb8_27 = _roots.bind(_Cell(value_27))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_29 = _roots.keep(local_t2p_l3727_18fc6cadb8_27)
                            value_30 = value_29
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_25, value_26, value_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l3726_9d3c5b6680_16
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("addIssue")
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:25132")
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell("pushIssue")
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(1.0)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell("function pushIssue(issue) {\n    this.issues.push(issue);\n}")
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(True)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(True)
                        _stmt_stack[-1].append(value_43)
                        def value_44():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_a95f8f6912(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_44()
                            return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_a95f8f6912, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_a95f8f6912), (state, ))
                        value_45 = _roots.keep(value_44())
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_38, value_39, value_40, value_41, value_42, value_43, value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_36, value_37, value_48)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_50 = local_t2p_l3726_9d3c5b6680_16
                    value_51 = value_50
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_52)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l3725_272d9ce349_12
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l3719_cfd931711f_0.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_62 = local_t2p_l3723_a1300b7e6f_4.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = local_t2p_l3724_aeb2fec6c3_8
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _roots.keep(_Vector([value_63, value_67], 2))
                        local_t2p_l3728_b228c706fa_68 = _roots.bind(_Cell(value_68))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_70 = _roots.keep(local_t2p_l3728_b228c706fa_68)
                    value_71 = value_70
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("transformFn")
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(True)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_59, value_61, value_72, value_73, value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_55, value_76)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_78 = local_t2p_l3725_272d9ce349_12
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("Promise")
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(True)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_82, value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_81, value_85)
                value_87 = value_86
                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_87,))
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_89)
                if value_90:
                    _stmt_stack.append([])
                    try:
                        value_91 = state.global____npm_cache_packages_e149b34141797f1bdf_0f80d51e97.get()
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell("INVALID")
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_92, value_93)
                        _stmt_stack[-1].append(value_94)
                        _roots.operands[0].append(value_94)
                        return value_94
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_95 = local_t2p_l3724_aeb2fec6c3_8
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell("issues")
                _stmt_stack[-1].append(value_99)
                value_100 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_98, value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell("length")
                _stmt_stack[-1].append(value_102)
                value_103 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_101, value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = 0.0
                value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_105,))
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_104, value_107)
                value_109 = value_108
                value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_109,))
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_111)
                if value_112:
                    value_114 = local_t2p_l3725_272d9ce349_12
                    value_115 = _Cell(value_114)
                    _stmt_stack[-1].append(value_115)
                    value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_115)
                    _stmt_stack[-1].append(value_116)
                    value_113 = value_116
                else:
                    value_117 = state.global____npm_cache_packages_e149b34141797f1bdf_0f80d51e97.get()
                    _stmt_stack[-1].append(value_117)
                    value_118 = _Cell(value_117)
                    _stmt_stack[-1].append(value_118)
                    value_119 = _Cell("INVALID")
                    _stmt_stack[-1].append(value_119)
                    value_120 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_118, value_119)
                    _stmt_stack[-1].append(value_120)
                    value_113 = value_120
                _roots.operands[0].append(value_113)
                return value_113
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_121)
                return value_121
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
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
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_0f80d51e97.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4148383b61 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4148383b61(state, local_t2p_l3799_11c504223d_0, local_t2p_l3800_3cfd08c112_1, local_t2p_l3801_67aa01617e_2, local_t2p_l3802_9a035e759e_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4148383b61"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4148383b61, unit_444b26dc5b65, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4148383b61:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_b as unit_444b26dc5b65
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4148383b61 = True
    with state._heap.frame(state, (local_t2p_l3799_11c504223d_0, local_t2p_l3800_3cfd08c112_1, local_t2p_l3801_67aa01617e_2, local_t2p_l3802_9a035e759e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3800_3cfd08c112_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3802_9a035e759e_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3799_11c504223d_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3802_9a035e759e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3802_9a035e759e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_8df311c3e3(state, value_6, value_8, value_10, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f9e77e3fbe = False
def fn____npm_cache_packages_e149b34141797f1bdf_f9e77e3fbe(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f9e77e3fbe"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9e77e3fbe, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9e77e3fbe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9e77e3fbe = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:2747")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("compile")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function compile(schema, options) {\n    try {\n        const parser = compileFn(schema);\n        const clone = withParser(schema, parser);\n        // withParser leaves the parser as its own validator; the generated assert-only variant is better when we have one\n        clone._zod.bag.validator = compileValidator(schema, parser);\n        return clone;\n    }\n    catch (err) {\n        if (options?.strict)\n            throw err;\n        // a schema we can't compile still has to work, so hand it back untouched on the runtime parser — the same silent fallback global mode already does\n        return schema;\n    }\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_4148383b61(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_4148383b61, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_4148383b61), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_94dee4a443 = False
def fn____npm_cache_packages_e149b34141797f1bdf_94dee4a443(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_94dee4a443"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_94dee4a443, unit_8bbb157562b1, unit_b0a1f694f5e0
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_94dee4a443:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_1 as unit_b0a1f694f5e0
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_94dee4a443 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:3950")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("withParser")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function withParser(schema, parser) {\n    // generated code never receives the parse context, so only the runtime can close a reference cycle; compileFn refuses these too\n    if (isRecursiveSchema(schema)) {\n        throw new ZodCompileUnsupportedError(\"a schema whose subtree contains a reference cycle\");\n    }\n    const clone = util.clone(schema);\n    // Capture the source-of-truth runtime eagerly. If schema._zod.run is itself a shim installed by global-mode (`__originalRun` set), unwrap past it. Otherwise capturing the live property lazily would let a later self- replacement of schema._zod.run feed our wrapper back into itself.\n    const liveRun = schema._zod.run;\n    const originalRun = liveRun.__originalRun ?? liveRun;\n    // Delegate to the *original* schema's run on bypass/fallback, not the clone's. The original closed over its own `inst` at construction time, and issue payloads use that reference to derive things like the class name for `z.instanceof(Test)`; calling the clone's freshly-initialized run would push issues with `inst === clone` and diverge from the original schema's error messages.\n    const wrapped = (payload, ctx) => {\n        if (ctx?.async ||\n            ctx?.direction === \"backward\" ||\n            ctx?.skipChecks ||\n            ctx?.[FALLBACK_FLAG]) {\n            return originalRun(payload, ctx);\n        }\n        // A memoized back-edge: only the runtime can close a reference cycle, and a transform on one must raise $ZodCyclicError from its own parse.\n        if (ctx && isBackEdge(ctx, payload.value)) {\n            return originalRun(payload, ctx);\n        }\n        const out = parser(payload.value);\n        if (out !== INVALID) {\n            payload.value = out;\n            return payload;\n        }\n        // Mark this parse as runtime-driven: under global mode every nested schema carries its own compiled wrapper, and without the flag the parent's runtime fallback re-enters each child's fast path, running user callbacks a third time on invalid input.\n        if (ctx)\n            ctx[FALLBACK_FLAG] = true;\n        return originalRun(payload, ctx);\n    };\n    // Let later compiles of (or through) this run unwrap to the true runtime — both the global shim and repeated z.compile calls rely on this. The bag also carries the parser and the validator, so the standalone validate can skip the payload and wrapper on the happy path.\n    wrapped.__originalRun = originalRun;\n    clone._zod.bag.fallbackRun = originalRun;\n    // a supplied parser answers `validate` too: one implementation means parse and validate cannot disagree, and its undefined `definite` keeps the runtime re-parse on every rejection\n    clone._zod.bag.validator = parser;\n    clone._zod.run = wrapped;\n    // The fast parse/safeParse closures fall back through the source schema's methods. If the source is shim- or wrapper-managed, those methods route into a compiled run and would execute user callbacks a third time on invalid input — the plain method → wrapper path is exactly 2x, so skip.\n    if (!liveRun.__originalRun)\n        installCompiledUserMethods(clone, schema, parser);\n    return clone;\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_4586195d40(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_4586195d40, invoke, clone, state._function_code(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_4586195d40), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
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
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("FALLBACK_FLAG")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
