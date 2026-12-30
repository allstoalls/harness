# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_d330493284 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d330493284(state, local_t2p_l488_78b76163f2_0, local_t2p_l489_42336b02b8_1, local_t2p_l490_58e23165ad_2, local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d330493284"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d330493284, unit_1cd8e40752bf, unit_232313f05355, unit_27fa1200fdb8, unit_32323df03657, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_af36d2e1ca4c, unit_d33207cfb7ea, unit_d79bc5f7d0bd, unit_d9bfb981a530, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d330493284:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_8 as unit_32323df03657
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_9 as unit_af36d2e1ca4c
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_b as unit_d33207cfb7ea
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_f as unit_d9bfb981a530
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d330493284 = True
    with state._heap.frame(state, (local_t2p_l488_78b76163f2_0, local_t2p_l489_42336b02b8_1, local_t2p_l490_58e23165ad_2, local_t2p_l491_126243e8fb_3, local_t2p_l492_e3178678e3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("root")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l493_fa8f39ed4f_8 = value_8
                _roots.scopes[-1].append(local_t2p_l493_fa8f39ed4f_8)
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
                value_10 = _Cell("flattenRef")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l494_ab787e6efb_12 = _roots.bind(_Cell(value_12))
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
                value_14 = _Cell("result")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l495_67f356c5ec_16 = _roots.bind(_Cell(value_16))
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
                value_18 = _Cell("rootMetaId")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l496_5b2a6fdfe1_20 = value_20
                _roots.scopes[-1].append(local_t2p_l496_5b2a6fdfe1_20)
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
                value_22 = _Cell("defs")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l497_ae6655a79d_24 = _roots.bind(_Cell(value_24))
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
                value_26 = local_t2p_l493_fa8f39ed4f_8
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l491_126243e8fb_3.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("seen")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_29, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l498_469f77a78e_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l498_469f77a78e_31)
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
                        value_33 = local_t2p_l498_469f77a78e_31
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = "get"
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_34, value_37)
                        _stmt_stack[-1].append(value_38)
                        local_t2p_l499_e1383f4d52_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l499_e1383f4d52_38)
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
                        value_40 = local_t2p_l498_469f77a78e_31
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l499_e1383f4d52_38
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_41, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l500_93817ce5d7_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l500_93817ce5d7_44)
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
                    value_46 = local_t2p_l500_93817ce5d7_44
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = local_t2p_l498_469f77a78e_31
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = local_t2p_l499_e1383f4d52_38
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    with _roots.heap.scope_context:
                        try:
                            value_52 = local_t2p_l492_e3178678e3_4.get()
                            value_53 = _Cell(value_52)
                            value_54 = _Vector([value_53], 1)
                            local_t2p_l501_1fb8749e80_54 = _roots.bind(_Cell(value_54))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_56 = _roots.keep(local_t2p_l501_1fb8749e80_54)
                        value_57 = value_56
                    value_58 = _Cell(value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_47, value_49, value_51, value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = value_59
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_27, value_61)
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
                value_63 = local_t2p_l493_fa8f39ed4f_8
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_66)
                value_68 = not (value_67)
                value_69 = value_68
                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_69,))
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_71)
                if value_72:
                    _stmt_stack.append([])
                    try:
                        value_73 = _Cell("Error")
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(True)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_73, value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        with _roots.heap.scope_context:
                            try:
                                value_77 = "Unprocessed schema. This is a bug in Zod."
                                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
                                value_79 = _Cell(value_78)
                                value_80 = _Vector([value_79], 1)
                                local_t2p_l502_99e128b1e4_80 = _roots.bind(_Cell(value_80))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_82 = _roots.keep(local_t2p_l502_99e128b1e4_80)
                            value_83 = value_82
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_76, value_84)
                        _stmt_stack[-1].append(value_85)
                        raise _Thrown("_exception_e18b50ad06c684", value_85, True)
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
                value_86 = local_t2p_l494_ab787e6efb_12.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell("flattenRef")
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(1.0)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell("(zodSchema) => {\n        const seen = ctx.seen.get(zodSchema);\n        // already processed\n        if (seen.ref === null)\n            return;\n        const schema = seen.def ?? seen.schema;\n        const _cached = { ...schema };\n        const ref = seen.ref;\n        seen.ref = null; // prevent infinite recursion\n        if (ref) {\n            flattenRef(ref);\n            const refSeen = ctx.seen.get(ref);\n            const refSchema = refSeen.schema;\n            // merge referenced schema into current\n            if (refSchema.$ref && (ctx.target === \"draft-07\" || ctx.target === \"draft-04\" || ctx.target === \"openapi-3.0\")) {\n                // older drafts can't combine $ref with other properties\n                schema.allOf = schema.allOf ?? [];\n                schema.allOf.push(refSchema);\n            }\n            else {\n                assignProps(schema, refSchema);\n            }\n            // restore child's own properties (child wins)\n            assignProps(schema, _cached);\n            const isParentRef = zodSchema._zod.parent === ref;\n            // For parent chain, child is a refinement - remove parent-only properties\n            if (isParentRef) {\n                for (const key in schema) {\n                    if (key === \"$ref\" || key === \"allOf\")\n                        continue;\n                    if (!(key in _cached)) {\n                        delete schema[key];\n                    }\n                }\n            }\n            // When ref was extracted to $defs, remove properties that match the definition\n            if (refSchema.$ref && refSeen.def) {\n                for (const key in schema) {\n                    if (key === \"$ref\" || key === \"allOf\")\n                        continue;\n                    if (key in refSeen.def && JSON.stringify(schema[key]) === JSON.stringify(refSeen.def[key])) {\n                        delete schema[key];\n                    }\n                }\n            }\n        }\n        // If parent was extracted (has $ref), propagate $ref to this schema. This handles cases like: readonly().meta({id}).describe() where processor sets ref to innerType but parent should be referenced\n        const parent = zodSchema._zod.parent;\n        if (parent && parent !== ref) {\n            // Ensure parent is processed first so its def has inherited properties\n            flattenRef(parent);\n            const parentSeen = ctx.seen.get(parent);\n            if (parentSeen?.schema.$ref) {\n                schema.$ref = parentSeen.schema.$ref;\n                // De-duplicate with parent's definition\n                if (parentSeen.def) {\n                    for (const key in schema) {\n                        if (key === \"$ref\" || key === \"allOf\")\n                            continue;\n                        if (key in parentSeen.def && JSON.stringify(schema[key]) === JSON.stringify(parentSeen.def[key])) {\n                            delete schema[key];\n                        }\n                    }\n                }\n            }\n        }\n        // execute overrides\n        ctx.override({\n            zodSchema: zodSchema,\n            jsonSchema: schema,\n            path: seen.path ?? [],\n        });\n    }")
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(False)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(True)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l491_126243e8fb_3.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l494_ab787e6efb_12.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                def value_97(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_af36d2e1ca4c.fn____npm_cache_packages_e149b34141797f1bdf_fe50b77c82(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_98 = capture0.get()
                        value_99 = _storage._copy_e18b50ad06c684(value_98, True)
                        value_100 = _Cell(value_99)
                        value_101 = capture1.get()
                        value_102 = _Cell(value_101)
                        return value_97(value_100, value_102)
                    return _Function(unit_af36d2e1ca4c.fn____npm_cache_packages_e149b34141797f1bdf_fe50b77c82, invoke, clone, state._function_code(unit_af36d2e1ca4c.fn____npm_cache_packages_e149b34141797f1bdf_fe50b77c82), (state, capture0, capture1,))
                value_103 = _roots.keep(value_97(value_94, value_96))
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_88, value_89, value_90, value_91, value_92, value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_87, value_106)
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
                        value_108 = local_t2p_l491_126243e8fb_3.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell("external")
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_109, value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_112)
                        value_114 = not (value_113)
                        value_115 = value_114
                        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_115,))
                        _stmt_stack[-1].append(value_116)
                        local_t2p_l503_ed16e6bea3_116 = value_116
                        _roots.scopes[-1].append(local_t2p_l503_ed16e6bea3_116)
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
                    value_118 = local_t2p_l503_ed16e6bea3_116
                    value_119 = _Cell(value_118)
                    _stmt_stack[-1].append(value_119)
                    value_120 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_119)
                    if value_120:
                        value_122 = local_t2p_l503_ed16e6bea3_116
                        value_121 = value_122
                    else:
                        value_123 = local_t2p_l491_126243e8fb_3.get()
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell("sharedEmitDoneFor")
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_124, value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l491_126243e8fb_3.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell("external")
                        _stmt_stack[-1].append(value_130)
                        value_131 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_129, value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_127, value_132)
                        value_134 = not (value_133)
                        value_135 = value_134
                        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_135,))
                        _stmt_stack[-1].append(value_136)
                        value_121 = value_136
                    value_137 = _roots.keep(value_121)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_138)
                if value_139:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_140():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_141 = _Vector([], 0)
                                                    local_t2p_l504_6040cb87d3_141 = _roots.bind(_Cell(value_141))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_143 = _roots.keep(local_t2p_l504_6040cb87d3_141)
                                                    value_144 = _Cell(value_143)
                                                    _stmt_stack[-1].append(value_144)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_145 = local_t2p_l491_126243e8fb_3.get()
                                                            _stmt_stack[-1].append(value_145)
                                                            value_146 = _Cell(value_145)
                                                            _stmt_stack[-1].append(value_146)
                                                            value_147 = _Cell("seen")
                                                            _stmt_stack[-1].append(value_147)
                                                            value_148 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_146, value_147)
                                                            _stmt_stack[-1].append(value_148)
                                                            local_t2p_l505_c54c4e8bce_148 = value_148
                                                            _roots.scopes[-1].append(local_t2p_l505_c54c4e8bce_148)
                                                        with _roots.heap.statement_context:
                                                            value_150 = local_t2p_l505_c54c4e8bce_148
                                                            value_151 = _Cell(value_150)
                                                            _stmt_stack[-1].append(value_151)
                                                            value_152 = "entries"
                                                            value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_152,))
                                                            _stmt_stack[-1].append(value_153)
                                                            value_154 = _Cell(value_153)
                                                            _stmt_stack[-1].append(value_154)
                                                            value_155 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_151, value_154)
                                                            _stmt_stack[-1].append(value_155)
                                                            local_t2p_l506_edb8dfdf9f_155 = value_155
                                                            _roots.scopes[-1].append(local_t2p_l506_edb8dfdf9f_155)
                                                        with _roots.heap.statement_context:
                                                            value_157 = local_t2p_l505_c54c4e8bce_148
                                                            value_158 = _Cell(value_157)
                                                            _stmt_stack[-1].append(value_158)
                                                            value_159 = local_t2p_l506_edb8dfdf9f_155
                                                            value_160 = _Cell(value_159)
                                                            _stmt_stack[-1].append(value_160)
                                                            value_161 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_158, value_160)
                                                            _stmt_stack[-1].append(value_161)
                                                            local_t2p_l507_974132fc1e_161 = value_161
                                                            _roots.scopes[-1].append(local_t2p_l507_974132fc1e_161)
                                                        value_163 = local_t2p_l507_974132fc1e_161
                                                        value_164 = _Cell(value_163)
                                                        _stmt_stack[-1].append(value_164)
                                                        value_165 = local_t2p_l505_c54c4e8bce_148
                                                        value_166 = _Cell(value_165)
                                                        _stmt_stack[-1].append(value_166)
                                                        value_167 = local_t2p_l506_edb8dfdf9f_155
                                                        value_168 = _Cell(value_167)
                                                        _stmt_stack[-1].append(value_168)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_169 = _Vector([], 0)
                                                                local_t2p_l508_c00033ee7a_169 = _roots.bind(_Cell(value_169))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_171 = _roots.keep(local_t2p_l508_c00033ee7a_169)
                                                            value_172 = value_171
                                                        value_173 = _Cell(value_172)
                                                        _stmt_stack[-1].append(value_173)
                                                        value_174 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_164, value_166, value_168, value_173)
                                                        _stmt_stack[-1].append(value_174)
                                                        value_175 = value_174
                                                    value_176 = _Cell(value_175)
                                                    _stmt_stack[-1].append(value_176)
                                                    value_177 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_144, value_176)
                                                value_178 = _roots.keep(local_t2p_l504_6040cb87d3_141)
                                                value_179 = value_178
                                            return value_179
                                        value_180 = _roots.keep(value_140())
                                        value_181 = _Cell(value_180)
                                        _stmt_stack[-1].append(value_181)
                                        value_182 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_181)
                                        _stmt_stack[-1].append(value_182)
                                        local_t2p_l509_30ff9f5cf5_182 = value_182
                                        _roots.scopes[-1].append(local_t2p_l509_30ff9f5cf5_182)
                                    _stmt_stack.append([])
                                    try:
                                        value_184 = local_t2p_l509_30ff9f5cf5_182
                                        value_185 = _Cell(value_184)
                                        _stmt_stack[-1].append(value_185)
                                        value_186 = "reverse"
                                        value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_186,))
                                        _stmt_stack[-1].append(value_187)
                                        value_188 = _Cell(value_187)
                                        _stmt_stack[-1].append(value_188)
                                        value_189 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_185, value_188)
                                        _stmt_stack[-1].append(value_189)
                                        local_t2p_l510_f728cb540b_189 = value_189
                                        _roots.scopes[-1].append(local_t2p_l510_f728cb540b_189)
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
                                        value_191 = local_t2p_l509_30ff9f5cf5_182
                                        value_192 = _Cell(value_191)
                                        _stmt_stack[-1].append(value_192)
                                        value_193 = local_t2p_l510_f728cb540b_189
                                        value_194 = _Cell(value_193)
                                        _stmt_stack[-1].append(value_194)
                                        value_195 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_192, value_194)
                                        _stmt_stack[-1].append(value_195)
                                        local_t2p_l511_fda375da5f_195 = value_195
                                        _roots.scopes[-1].append(local_t2p_l511_fda375da5f_195)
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
                                    value_197 = local_t2p_l511_fda375da5f_195
                                    value_198 = _Cell(value_197)
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = local_t2p_l509_30ff9f5cf5_182
                                    value_200 = _Cell(value_199)
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = local_t2p_l510_f728cb540b_189
                                    value_202 = _Cell(value_201)
                                    _stmt_stack[-1].append(value_202)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_203 = _Vector([], 0)
                                            local_t2p_l512_06d1e42187_203 = _roots.bind(_Cell(value_203))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_205 = _roots.keep(local_t2p_l512_06d1e42187_203)
                                        value_206 = value_205
                                    value_207 = _Cell(value_206)
                                    _stmt_stack[-1].append(value_207)
                                    value_208 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_198, value_200, value_202, value_207)
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = value_208
                                value_210 = _Cell(value_209)
                                _stmt_stack[-1].append(value_210)
                                value_211 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_210)
                                _stmt_stack[-1].append(value_211)
                                local_t2p_l513_e75f8ec5d5_211 = _roots.bind(_Cell(value_211))
                            _stmt_stack.append([])
                            try:
                                value_213 = local_t2p_l513_e75f8ec5d5_211.get()
                                _stmt_stack[-1].append(value_213)
                                value_214 = _Cell(value_213)
                                _stmt_stack[-1].append(value_214)
                                value_215 = _Cell(0.0)
                                _stmt_stack[-1].append(value_215)
                                value_216 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_214, value_215)
                                local_t2p_l514_a1b60fd3d9_216 = value_216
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
                                value_218 = None
                                try:
                                    try:
                                        def value_220():
                                            nonlocal local_t2p_l514_a1b60fd3d9_216
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_221 = local_t2p_l514_a1b60fd3d9_216
                                                        value_222 = value_221 >= 0.0
                                                        value_223 = value_222
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_223:
                                                        break
                                                    try:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_224 = local_t2p_l513_e75f8ec5d5_211.get()
                                                                _stmt_stack[-1].append(value_224)
                                                                value_225 = _Cell(value_224)
                                                                _stmt_stack[-1].append(value_225)
                                                                value_226 = local_t2p_l514_a1b60fd3d9_216
                                                                value_227 = _Cell(value_226)
                                                                _stmt_stack[-1].append(value_227)
                                                                value_228 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_225, value_227)
                                                                _stmt_stack[-1].append(value_228)
                                                                local_t2p_l515_5a7553e71f_228 = value_228
                                                                _roots.scopes[-1].append(local_t2p_l515_5a7553e71f_228)
                                                            with _roots.heap.statement_context:
                                                                value_230 = local_t2p_l494_ab787e6efb_12.get()
                                                                _stmt_stack[-1].append(value_230)
                                                                value_231 = _Cell(value_230)
                                                                _stmt_stack[-1].append(value_231)
                                                                value_232 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_231)
                                                                _stmt_stack[-1].append(value_232)
                                                                value_233 = _Cell(value_232)
                                                                _stmt_stack[-1].append(value_233)
                                                                value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_234)
                                                                value_235 = _Cell(value_234)
                                                                _stmt_stack[-1].append(value_235)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_236 = local_t2p_l515_5a7553e71f_228
                                                                        value_237 = _Cell(value_236)
                                                                        _stmt_stack[-1].append(value_237)
                                                                        value_238 = 0.0
                                                                        value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_238,))
                                                                        _stmt_stack[-1].append(value_239)
                                                                        value_240 = _Cell(value_239)
                                                                        _stmt_stack[-1].append(value_240)
                                                                        value_241 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_237, value_240)
                                                                        _stmt_stack[-1].append(value_241)
                                                                        value_242 = _Cell(value_241)
                                                                        _stmt_stack[-1].append(value_242)
                                                                        value_243 = _roots.keep(_Vector([value_242], 1))
                                                                        local_t2p_l516_ae30b01bc5_243 = _roots.bind(_Cell(value_243))
                                                                    value_245 = _roots.keep(local_t2p_l516_ae30b01bc5_243)
                                                                    value_246 = value_245
                                                                value_247 = _Cell(value_246)
                                                                _stmt_stack[-1].append(value_247)
                                                                value_248 = _Cell("flattenRef")
                                                                _stmt_stack[-1].append(value_248)
                                                                value_249 = _Cell(True)
                                                                _stmt_stack[-1].append(value_249)
                                                                value_250 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_233, value_235, value_247, value_248, value_249)
                                                                _stmt_stack[-1].append(value_250)
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_251 = local_t2p_l513_e75f8ec5d5_211.get()
                                                            _stmt_stack[-1].append(value_251)
                                                            value_252 = _Cell(value_251)
                                                            _stmt_stack[-1].append(value_252)
                                                            value_253 = local_t2p_l514_a1b60fd3d9_216
                                                            value_254 = value_253 + 1.0
                                                            value_255 = _Cell(value_254)
                                                            _stmt_stack[-1].append(value_255)
                                                            value_256 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_252, value_255)
                                                            local_t2p_l514_a1b60fd3d9_216 = value_256
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_220()
                                    except _Thrown as value_219:
                                        if value_219.type_key == "_exception_e18b50ad06c684":
                                            with _roots.heap.scope_context:
                                                local_t2p_l517_0d317d136f_256 = _roots.bind(_Cell(value_219.value))
                                                with _roots.heap.statement_context:
                                                    value_258 = None
                                                    try:
                                                        try:
                                                            def value_260():
                                                                nonlocal local_t2p_l514_a1b60fd3d9_216
                                                                with _roots.heap.statement_context:
                                                                    value_261 = local_t2p_l513_e75f8ec5d5_211.get()
                                                                    _stmt_stack[-1].append(value_261)
                                                                    value_262 = _Cell(value_261)
                                                                    _stmt_stack[-1].append(value_262)
                                                                    value_263 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_262)
                                                            value_260()
                                                        except _Thrown as value_259:
                                                            if value_259.type_key == "_exception_e18b50ad06c684":
                                                                with _roots.heap.scope_context:
                                                                    local_t2p_l518_0660c091ee_263 = _roots.bind(_Cell(value_259.value))
                                                            else:
                                                                raise
                                                    except BaseException as value_259:
                                                        value_258 = value_259
                                                    if not isinstance(value_258, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_258):
                                                                pass
                                                        except BaseException as value_259:
                                                            value_258 = value_259
                                                    if value_258 is not None:
                                                        raise value_258
                                                _stmt_stack.append([])
                                                try:
                                                    value_265 = local_t2p_l517_0d317d136f_256.get()
                                                    _stmt_stack[-1].append(value_265)
                                                    raise _Thrown("_exception_e18b50ad06c684", value_265, True)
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
                                except BaseException as value_219:
                                    value_218 = value_219
                                if not isinstance(value_218, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_218):
                                            def value_266():
                                                nonlocal local_t2p_l514_a1b60fd3d9_216
                                                _stmt_stack.append([])
                                                try:
                                                    value_267 = local_t2p_l513_e75f8ec5d5_211.get()
                                                    _stmt_stack[-1].append(value_267)
                                                    value_268 = _Cell(value_267)
                                                    _stmt_stack[-1].append(value_268)
                                                    value_269 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_268)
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
                                            value_266()
                                    except BaseException as value_219:
                                        value_218 = value_219
                                if value_218 is not None:
                                    raise value_218
                    with _roots.heap.statement_context:
                        value_270 = local_t2p_l491_126243e8fb_3.get()
                        _stmt_stack[-1].append(value_270)
                        value_271 = _Cell(value_270)
                        _stmt_stack[-1].append(value_271)
                        value_272 = _Cell("target")
                        _stmt_stack[-1].append(value_272)
                        value_273 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_271, value_272)
                        _stmt_stack[-1].append(value_273)
                        value_274 = _Cell(value_273)
                        _stmt_stack[-1].append(value_274)
                        value_275 = "openapi-3.0"
                        value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_275,))
                        _stmt_stack[-1].append(value_276)
                        value_277 = _Cell(value_276)
                        _stmt_stack[-1].append(value_277)
                        value_278 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_274, value_277)
                        value_279 = not (value_278)
                        value_280 = value_279
                        value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_280,))
                        _stmt_stack[-1].append(value_281)
                        value_282 = _Cell(value_281)
                        _stmt_stack[-1].append(value_282)
                        value_283 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_282)
                        if value_283:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_284():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_285 = local_t2p_l491_126243e8fb_3.get()
                                                    _stmt_stack[-1].append(value_285)
                                                    value_286 = _Cell(value_285)
                                                    _stmt_stack[-1].append(value_286)
                                                    value_287 = _Cell("seen")
                                                    _stmt_stack[-1].append(value_287)
                                                    value_288 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_286, value_287)
                                                    _stmt_stack[-1].append(value_288)
                                                    local_t2p_l519_8cffd8b1b1_288 = value_288
                                                    _roots.scopes[-1].append(local_t2p_l519_8cffd8b1b1_288)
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
                                                    value_290 = local_t2p_l519_8cffd8b1b1_288
                                                    value_291 = _Cell(value_290)
                                                    _stmt_stack[-1].append(value_291)
                                                    value_292 = "entries"
                                                    value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_292,))
                                                    _stmt_stack[-1].append(value_293)
                                                    value_294 = _Cell(value_293)
                                                    _stmt_stack[-1].append(value_294)
                                                    value_295 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_291, value_294)
                                                    _stmt_stack[-1].append(value_295)
                                                    local_t2p_l520_24a0ed1c81_295 = value_295
                                                    _roots.scopes[-1].append(local_t2p_l520_24a0ed1c81_295)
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
                                                    value_297 = local_t2p_l519_8cffd8b1b1_288
                                                    value_298 = _Cell(value_297)
                                                    _stmt_stack[-1].append(value_298)
                                                    value_299 = local_t2p_l520_24a0ed1c81_295
                                                    value_300 = _Cell(value_299)
                                                    _stmt_stack[-1].append(value_300)
                                                    value_301 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_298, value_300)
                                                    _stmt_stack[-1].append(value_301)
                                                    local_t2p_l521_fb7dbd9e24_301 = value_301
                                                    _roots.scopes[-1].append(local_t2p_l521_fb7dbd9e24_301)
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
                                                value_303 = local_t2p_l521_fb7dbd9e24_301
                                                value_304 = _Cell(value_303)
                                                _stmt_stack[-1].append(value_304)
                                                value_305 = local_t2p_l519_8cffd8b1b1_288
                                                value_306 = _Cell(value_305)
                                                _stmt_stack[-1].append(value_306)
                                                value_307 = local_t2p_l520_24a0ed1c81_295
                                                value_308 = _Cell(value_307)
                                                _stmt_stack[-1].append(value_308)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_309 = _Vector([], 0)
                                                        local_t2p_l522_60f1e343f3_309 = _roots.bind(_Cell(value_309))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_311 = _roots.keep(local_t2p_l522_60f1e343f3_309)
                                                    value_312 = value_311
                                                value_313 = _Cell(value_312)
                                                _stmt_stack[-1].append(value_313)
                                                value_314 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_304, value_306, value_308, value_313)
                                                _stmt_stack[-1].append(value_314)
                                                value_315 = value_314
                                            return value_315
                                        value_316 = _roots.keep(value_284())
                                        value_317 = _Cell(value_316)
                                        _stmt_stack[-1].append(value_317)
                                        value_318 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_317)
                                        _stmt_stack[-1].append(value_318)
                                        local_t2p_l523_dc52ff6926_318 = _roots.bind(_Cell(value_318))
                                    _stmt_stack.append([])
                                    try:
                                        value_320 = local_t2p_l523_dc52ff6926_318.get()
                                        _stmt_stack[-1].append(value_320)
                                        value_321 = _Cell(value_320)
                                        _stmt_stack[-1].append(value_321)
                                        value_322 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_322)
                                        value_323 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_321, value_322)
                                        local_t2p_l524_fe15ee999e_323 = value_323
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
                                        value_325 = None
                                        try:
                                            try:
                                                def value_327():
                                                    nonlocal local_t2p_l524_fe15ee999e_323
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_328 = local_t2p_l524_fe15ee999e_323
                                                                value_329 = value_328 >= 0.0
                                                                value_330 = value_329
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_330:
                                                                break
                                                            try:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_331 = local_t2p_l523_dc52ff6926_318.get()
                                                                        _stmt_stack[-1].append(value_331)
                                                                        value_332 = _Cell(value_331)
                                                                        _stmt_stack[-1].append(value_332)
                                                                        value_333 = local_t2p_l524_fe15ee999e_323
                                                                        value_334 = _Cell(value_333)
                                                                        _stmt_stack[-1].append(value_334)
                                                                        value_335 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_332, value_334)
                                                                        _stmt_stack[-1].append(value_335)
                                                                        local_t2p_l525_a3d70e171d_335 = value_335
                                                                        _roots.scopes[-1].append(local_t2p_l525_a3d70e171d_335)
                                                                    with _roots.heap.statement_context:
                                                                        value_337 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:11044")
                                                                        _stmt_stack[-1].append(value_337)
                                                                        value_338 = _Cell("compactTypeUnion")
                                                                        _stmt_stack[-1].append(value_338)
                                                                        value_339 = _Cell(1.0)
                                                                        _stmt_stack[-1].append(value_339)
                                                                        value_340 = _Cell("function compactTypeUnion(schema) {\n    const options = schema.anyOf;\n    if (!Array.isArray(options) || options.length === 0 || schema.type !== undefined)\n        return;\n    const types = [];\n    for (const option of options) {\n        if (!option || typeof option !== \"object\")\n            return;\n        // A branch that is itself a compactible union folds into this one — nested `anyOf` and a flat `type` array say the same thing. Compacting it first also makes the result independent of the order this pass walks the seen map in.\n        compactTypeUnion(option);\n        const keys = Object.keys(option);\n        if (keys.length !== 1 || keys[0] !== \"type\")\n            return;\n        const type = option.type;\n        for (const member of Array.isArray(type) ? type : [type]) {\n            if (typeof member !== \"string\")\n                return;\n            if (!types.includes(member))\n                types.push(member);\n        }\n    }\n    delete schema.anyOf;\n    // A `type` array must be non-empty and unique (metaschema); a single member is spelled as a bare string.\n    schema.type = types.length === 1 ? types[0] : types;\n}")
                                                                        _stmt_stack[-1].append(value_340)
                                                                        value_341 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_341)
                                                                        value_342 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_342)
                                                                        def value_343():
                                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                                return unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_4ba506a880(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                            def clone():
                                                                                return value_343()
                                                                            return _Function(unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_4ba506a880, invoke, clone, state._function_code(unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_4ba506a880), (state, ))
                                                                        value_344 = _roots.keep(value_343())
                                                                        value_345 = _Cell(value_344)
                                                                        _stmt_stack[-1].append(value_345)
                                                                        value_346 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_337, value_338, value_339, value_340, value_341, value_342, value_345)
                                                                        _stmt_stack[-1].append(value_346)
                                                                        value_347 = _Cell(value_346)
                                                                        _stmt_stack[-1].append(value_347)
                                                                        value_348 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                        _stmt_stack[-1].append(value_348)
                                                                        value_349 = _Cell(value_348)
                                                                        _stmt_stack[-1].append(value_349)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_350 = local_t2p_l525_a3d70e171d_335
                                                                                        value_351 = _Cell(value_350)
                                                                                        _stmt_stack[-1].append(value_351)
                                                                                        value_352 = 1.0
                                                                                        value_353 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_352,))
                                                                                        _stmt_stack[-1].append(value_353)
                                                                                        value_354 = _Cell(value_353)
                                                                                        _stmt_stack[-1].append(value_354)
                                                                                        value_355 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_351, value_354)
                                                                                        _stmt_stack[-1].append(value_355)
                                                                                        value_356 = _Cell(value_355)
                                                                                        _stmt_stack[-1].append(value_356)
                                                                                        value_357 = _Cell("def")
                                                                                        _stmt_stack[-1].append(value_357)
                                                                                        value_358 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_356, value_357)
                                                                                        _stmt_stack[-1].append(value_358)
                                                                                        local_t2p_l526_573d1a5220_358 = value_358
                                                                                        _roots.scopes[-1].append(local_t2p_l526_573d1a5220_358)
                                                                                    value_360 = local_t2p_l526_573d1a5220_358
                                                                                    value_361 = value_360.tag
                                                                                    value_362 = value_361 == 0
                                                                                    value_363 = value_362
                                                                                    if not value_362:
                                                                                        value_364 = local_t2p_l526_573d1a5220_358
                                                                                        value_365 = value_364.tag
                                                                                        value_366 = value_365 == 1
                                                                                        value_363 = value_366
                                                                                    if value_363:
                                                                                        value_368 = local_t2p_l525_a3d70e171d_335
                                                                                        value_369 = _Cell(value_368)
                                                                                        _stmt_stack[-1].append(value_369)
                                                                                        value_370 = 1.0
                                                                                        value_371 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_370,))
                                                                                        _stmt_stack[-1].append(value_371)
                                                                                        value_372 = _Cell(value_371)
                                                                                        _stmt_stack[-1].append(value_372)
                                                                                        value_373 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_369, value_372)
                                                                                        _stmt_stack[-1].append(value_373)
                                                                                        value_374 = _Cell(value_373)
                                                                                        _stmt_stack[-1].append(value_374)
                                                                                        value_375 = _Cell("schema")
                                                                                        _stmt_stack[-1].append(value_375)
                                                                                        value_376 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_374, value_375)
                                                                                        _stmt_stack[-1].append(value_376)
                                                                                        value_367 = value_376
                                                                                    else:
                                                                                        value_377 = local_t2p_l526_573d1a5220_358
                                                                                        value_367 = value_377
                                                                                    value_378 = _roots.keep(value_367)
                                                                                value_379 = _Cell(value_378)
                                                                                _stmt_stack[-1].append(value_379)
                                                                                value_380 = _roots.keep(_Vector([value_379], 1))
                                                                                local_t2p_l527_e0c5459c24_380 = _roots.bind(_Cell(value_380))
                                                                            value_382 = _roots.keep(local_t2p_l527_e0c5459c24_380)
                                                                            value_383 = value_382
                                                                        value_384 = _Cell(value_383)
                                                                        _stmt_stack[-1].append(value_384)
                                                                        value_385 = _Cell("compactTypeUnion")
                                                                        _stmt_stack[-1].append(value_385)
                                                                        value_386 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_386)
                                                                        value_387 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_347, value_349, value_384, value_385, value_386)
                                                                        _stmt_stack[-1].append(value_387)
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_388 = local_t2p_l523_dc52ff6926_318.get()
                                                                    _stmt_stack[-1].append(value_388)
                                                                    value_389 = _Cell(value_388)
                                                                    _stmt_stack[-1].append(value_389)
                                                                    value_390 = local_t2p_l524_fe15ee999e_323
                                                                    value_391 = value_390 + 1.0
                                                                    value_392 = _Cell(value_391)
                                                                    _stmt_stack[-1].append(value_392)
                                                                    value_393 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_389, value_392)
                                                                    local_t2p_l524_fe15ee999e_323 = value_393
                                                            except _Continue:
                                                                continue
                                                            except _Break:
                                                                break
                                                value_327()
                                            except _Thrown as value_326:
                                                if value_326.type_key == "_exception_e18b50ad06c684":
                                                    with _roots.heap.scope_context:
                                                        local_t2p_l528_c499f3437c_393 = _roots.bind(_Cell(value_326.value))
                                                        with _roots.heap.statement_context:
                                                            value_395 = None
                                                            try:
                                                                try:
                                                                    def value_397():
                                                                        nonlocal local_t2p_l524_fe15ee999e_323
                                                                        with _roots.heap.statement_context:
                                                                            value_398 = local_t2p_l523_dc52ff6926_318.get()
                                                                            _stmt_stack[-1].append(value_398)
                                                                            value_399 = _Cell(value_398)
                                                                            _stmt_stack[-1].append(value_399)
                                                                            value_400 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_399)
                                                                    value_397()
                                                                except _Thrown as value_396:
                                                                    if value_396.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l529_e1ecbfe862_400 = _roots.bind(_Cell(value_396.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_396:
                                                                value_395 = value_396
                                                            if not isinstance(value_395, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_395):
                                                                        pass
                                                                except BaseException as value_396:
                                                                    value_395 = value_396
                                                            if value_395 is not None:
                                                                raise value_395
                                                        with _roots.heap.statement_context:
                                                            value_402 = local_t2p_l528_c499f3437c_393.get()
                                                            _stmt_stack[-1].append(value_402)
                                                            raise _Thrown("_exception_e18b50ad06c684", value_402, True)
                                                else:
                                                    raise
                                        except BaseException as value_326:
                                            value_325 = value_326
                                        if not isinstance(value_325, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_325):
                                                    def value_403():
                                                        nonlocal local_t2p_l524_fe15ee999e_323
                                                        with _roots.heap.statement_context:
                                                            value_404 = local_t2p_l523_dc52ff6926_318.get()
                                                            _stmt_stack[-1].append(value_404)
                                                            value_405 = _Cell(value_404)
                                                            _stmt_stack[-1].append(value_405)
                                                            value_406 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_405)
                                                    value_403()
                                            except BaseException as value_326:
                                                value_325 = value_326
                                        if value_325 is not None:
                                            raise value_325
                        else:
                            pass
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_407 = local_t2p_l491_126243e8fb_3.get()
                                _stmt_stack[-1].append(value_407)
                                value_408 = _Cell(value_407)
                                _stmt_stack[-1].append(value_408)
                                value_409 = _Cell("deferred")
                                _stmt_stack[-1].append(value_409)
                                value_410 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_408, value_409)
                                _stmt_stack[-1].append(value_410)
                                value_411 = _Cell(value_410)
                                _stmt_stack[-1].append(value_411)
                                value_412 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_411)
                                _stmt_stack[-1].append(value_412)
                                local_t2p_l530_ba9203539e_412 = _roots.bind(_Cell(value_412))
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
                                value_414 = local_t2p_l530_ba9203539e_412.get()
                                _stmt_stack[-1].append(value_414)
                                value_415 = _Cell(value_414)
                                _stmt_stack[-1].append(value_415)
                                value_416 = _Cell(0.0)
                                _stmt_stack[-1].append(value_416)
                                value_417 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_415, value_416)
                                local_t2p_l531_fc838e851f_417 = value_417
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
                                value_419 = None
                                try:
                                    try:
                                        def value_421():
                                            nonlocal local_t2p_l531_fc838e851f_417
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_422 = local_t2p_l531_fc838e851f_417
                                                        value_423 = value_422 >= 0.0
                                                        value_424 = value_423
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_424:
                                                        break
                                                    try:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_425 = local_t2p_l530_ba9203539e_412.get()
                                                                _stmt_stack[-1].append(value_425)
                                                                value_426 = _Cell(value_425)
                                                                _stmt_stack[-1].append(value_426)
                                                                value_427 = local_t2p_l531_fc838e851f_417
                                                                value_428 = _Cell(value_427)
                                                                _stmt_stack[-1].append(value_428)
                                                                value_429 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_426, value_428)
                                                                _stmt_stack[-1].append(value_429)
                                                                local_t2p_l532_691e756ac2_429 = value_429
                                                                _roots.scopes[-1].append(local_t2p_l532_691e756ac2_429)
                                                            with _roots.heap.statement_context:
                                                                value_431 = local_t2p_l532_691e756ac2_429
                                                                value_432 = _Cell(value_431)
                                                                _stmt_stack[-1].append(value_432)
                                                                value_433 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_433)
                                                                value_434 = _Cell(value_433)
                                                                _stmt_stack[-1].append(value_434)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_435 = _Vector([], 0)
                                                                        local_t2p_l533_ecda6dd5e5_435 = _roots.bind(_Cell(value_435))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_437 = _roots.keep(local_t2p_l533_ecda6dd5e5_435)
                                                                    value_438 = value_437
                                                                value_439 = _Cell(value_438)
                                                                _stmt_stack[-1].append(value_439)
                                                                value_440 = _Cell("rewrite")
                                                                _stmt_stack[-1].append(value_440)
                                                                value_441 = _Cell(True)
                                                                _stmt_stack[-1].append(value_441)
                                                                value_442 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_432, value_434, value_439, value_440, value_441)
                                                                _stmt_stack[-1].append(value_442)
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_443 = local_t2p_l530_ba9203539e_412.get()
                                                            _stmt_stack[-1].append(value_443)
                                                            value_444 = _Cell(value_443)
                                                            _stmt_stack[-1].append(value_444)
                                                            value_445 = local_t2p_l531_fc838e851f_417
                                                            value_446 = value_445 + 1.0
                                                            value_447 = _Cell(value_446)
                                                            _stmt_stack[-1].append(value_447)
                                                            value_448 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_444, value_447)
                                                            local_t2p_l531_fc838e851f_417 = value_448
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_421()
                                    except _Thrown as value_420:
                                        if value_420.type_key == "_exception_e18b50ad06c684":
                                            with _roots.heap.scope_context:
                                                local_t2p_l534_4bfc2a95c8_448 = _roots.bind(_Cell(value_420.value))
                                                with _roots.heap.statement_context:
                                                    value_450 = None
                                                    try:
                                                        try:
                                                            def value_452():
                                                                nonlocal local_t2p_l531_fc838e851f_417
                                                                with _roots.heap.statement_context:
                                                                    value_453 = local_t2p_l530_ba9203539e_412.get()
                                                                    _stmt_stack[-1].append(value_453)
                                                                    value_454 = _Cell(value_453)
                                                                    _stmt_stack[-1].append(value_454)
                                                                    value_455 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_454)
                                                            value_452()
                                                        except _Thrown as value_451:
                                                            if value_451.type_key == "_exception_e18b50ad06c684":
                                                                with _roots.heap.scope_context:
                                                                    local_t2p_l535_ce7ac7303c_455 = _roots.bind(_Cell(value_451.value))
                                                            else:
                                                                raise
                                                    except BaseException as value_451:
                                                        value_450 = value_451
                                                    if not isinstance(value_450, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_450):
                                                                pass
                                                        except BaseException as value_451:
                                                            value_450 = value_451
                                                    if value_450 is not None:
                                                        raise value_450
                                                _stmt_stack.append([])
                                                try:
                                                    value_457 = local_t2p_l534_4bfc2a95c8_448.get()
                                                    _stmt_stack[-1].append(value_457)
                                                    raise _Thrown("_exception_e18b50ad06c684", value_457, True)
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
                                except BaseException as value_420:
                                    value_419 = value_420
                                if not isinstance(value_419, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_419):
                                            def value_458():
                                                nonlocal local_t2p_l531_fc838e851f_417
                                                _stmt_stack.append([])
                                                try:
                                                    value_459 = local_t2p_l530_ba9203539e_412.get()
                                                    _stmt_stack[-1].append(value_459)
                                                    value_460 = _Cell(value_459)
                                                    _stmt_stack[-1].append(value_460)
                                                    value_461 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_460)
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
                                            value_458()
                                    except BaseException as value_420:
                                        value_419 = value_420
                                if value_419 is not None:
                                    raise value_419
                    with _roots.heap.statement_context:
                        value_462 = local_t2p_l491_126243e8fb_3.get()
                        _stmt_stack[-1].append(value_462)
                        value_463 = _Cell(value_462)
                        _stmt_stack[-1].append(value_463)
                        value_464 = _Cell("intersections")
                        _stmt_stack[-1].append(value_464)
                        value_465 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_463, value_464)
                        _stmt_stack[-1].append(value_465)
                        value_466 = _Cell(value_465)
                        _stmt_stack[-1].append(value_466)
                        value_467 = _Cell("length")
                        _stmt_stack[-1].append(value_467)
                        value_468 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_466, value_467)
                        _stmt_stack[-1].append(value_468)
                        value_469 = _Cell(value_468)
                        _stmt_stack[-1].append(value_469)
                        value_470 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_469)
                        if value_470:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_471 = _Cell("carriers")
                                    _stmt_stack[-1].append(value_471)
                                    value_472 = _Cell(False)
                                    _stmt_stack[-1].append(value_472)
                                    value_473 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_471, value_472)
                                    _stmt_stack[-1].append(value_473)
                                    local_t2p_l536_9efe786c56_473 = _roots.bind(_Cell(value_473))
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
                                    value_475 = local_t2p_l536_9efe786c56_473.get()
                                    _stmt_stack[-1].append(value_475)
                                    value_476 = _Cell(value_475)
                                    _stmt_stack[-1].append(value_476)
                                    value_477 = _Cell("Map")
                                    _stmt_stack[-1].append(value_477)
                                    value_478 = _Cell(True)
                                    _stmt_stack[-1].append(value_478)
                                    value_479 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_477, value_478)
                                    _stmt_stack[-1].append(value_479)
                                    value_480 = _Cell(value_479)
                                    _stmt_stack[-1].append(value_480)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_481 = _Vector([], 0)
                                            local_t2p_l537_b6bbef3564_481 = _roots.bind(_Cell(value_481))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_483 = _roots.keep(local_t2p_l537_b6bbef3564_481)
                                        value_484 = value_483
                                    value_485 = _Cell(value_484)
                                    _stmt_stack[-1].append(value_485)
                                    value_486 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_480, value_485)
                                    _stmt_stack[-1].append(value_486)
                                    value_487 = _Cell(value_486)
                                    _stmt_stack[-1].append(value_487)
                                    value_488 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_476, value_487)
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
                                        with _roots.heap.statement_context:
                                            def value_489():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_490 = local_t2p_l491_126243e8fb_3.get()
                                                        _stmt_stack[-1].append(value_490)
                                                        value_491 = _Cell(value_490)
                                                        _stmt_stack[-1].append(value_491)
                                                        value_492 = _Cell("seen")
                                                        _stmt_stack[-1].append(value_492)
                                                        value_493 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_491, value_492)
                                                        _stmt_stack[-1].append(value_493)
                                                        local_t2p_l538_5b7157ca52_493 = value_493
                                                        _roots.scopes[-1].append(local_t2p_l538_5b7157ca52_493)
                                                    with _roots.heap.statement_context:
                                                        value_495 = local_t2p_l538_5b7157ca52_493
                                                        value_496 = _Cell(value_495)
                                                        _stmt_stack[-1].append(value_496)
                                                        value_497 = "values"
                                                        value_498 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_497,))
                                                        _stmt_stack[-1].append(value_498)
                                                        value_499 = _Cell(value_498)
                                                        _stmt_stack[-1].append(value_499)
                                                        value_500 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_496, value_499)
                                                        _stmt_stack[-1].append(value_500)
                                                        local_t2p_l539_8d81df9e6d_500 = value_500
                                                        _roots.scopes[-1].append(local_t2p_l539_8d81df9e6d_500)
                                                    with _roots.heap.statement_context:
                                                        value_502 = local_t2p_l538_5b7157ca52_493
                                                        value_503 = _Cell(value_502)
                                                        _stmt_stack[-1].append(value_503)
                                                        value_504 = local_t2p_l539_8d81df9e6d_500
                                                        value_505 = _Cell(value_504)
                                                        _stmt_stack[-1].append(value_505)
                                                        value_506 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_503, value_505)
                                                        _stmt_stack[-1].append(value_506)
                                                        local_t2p_l540_bee0969299_506 = value_506
                                                        _roots.scopes[-1].append(local_t2p_l540_bee0969299_506)
                                                    value_508 = local_t2p_l540_bee0969299_506
                                                    value_509 = _Cell(value_508)
                                                    _stmt_stack[-1].append(value_509)
                                                    value_510 = local_t2p_l538_5b7157ca52_493
                                                    value_511 = _Cell(value_510)
                                                    _stmt_stack[-1].append(value_511)
                                                    value_512 = local_t2p_l539_8d81df9e6d_500
                                                    value_513 = _Cell(value_512)
                                                    _stmt_stack[-1].append(value_513)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_514 = _Vector([], 0)
                                                            local_t2p_l541_21c83f85b0_514 = _roots.bind(_Cell(value_514))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_516 = _roots.keep(local_t2p_l541_21c83f85b0_514)
                                                        value_517 = value_516
                                                    value_518 = _Cell(value_517)
                                                    _stmt_stack[-1].append(value_518)
                                                    value_519 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_509, value_511, value_513, value_518)
                                                    _stmt_stack[-1].append(value_519)
                                                    value_520 = value_519
                                                return value_520
                                            value_521 = _roots.keep(value_489())
                                            value_522 = _Cell(value_521)
                                            _stmt_stack[-1].append(value_522)
                                            value_523 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_522)
                                            _stmt_stack[-1].append(value_523)
                                            local_t2p_l542_38d677de85_523 = _roots.bind(_Cell(value_523))
                                        _stmt_stack.append([])
                                        try:
                                            value_525 = local_t2p_l542_38d677de85_523.get()
                                            _stmt_stack[-1].append(value_525)
                                            value_526 = _Cell(value_525)
                                            _stmt_stack[-1].append(value_526)
                                            value_527 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_527)
                                            value_528 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_526, value_527)
                                            local_t2p_l543_2f6cc98940_528 = value_528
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
                                            value_530 = None
                                            try:
                                                try:
                                                    def value_532():
                                                        nonlocal local_t2p_l543_2f6cc98940_528
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_533 = local_t2p_l543_2f6cc98940_528
                                                                    value_534 = value_533 >= 0.0
                                                                    value_535 = value_534
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                if not value_535:
                                                                    break
                                                                try:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_536 = local_t2p_l542_38d677de85_523.get()
                                                                            _stmt_stack[-1].append(value_536)
                                                                            value_537 = _Cell(value_536)
                                                                            _stmt_stack[-1].append(value_537)
                                                                            value_538 = local_t2p_l543_2f6cc98940_528
                                                                            value_539 = _Cell(value_538)
                                                                            _stmt_stack[-1].append(value_539)
                                                                            value_540 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_537, value_539)
                                                                            _stmt_stack[-1].append(value_540)
                                                                            local_t2p_l544_4bfd037262_540 = value_540
                                                                            _roots.scopes[-1].append(local_t2p_l544_4bfd037262_540)
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_542 = local_t2p_l544_4bfd037262_540
                                                                                            value_543 = _Cell(value_542)
                                                                                            _stmt_stack[-1].append(value_543)
                                                                                            value_544 = _Cell("schema")
                                                                                            _stmt_stack[-1].append(value_544)
                                                                                            value_545 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_543, value_544)
                                                                                            _stmt_stack[-1].append(value_545)
                                                                                            value_546 = _Cell(value_545)
                                                                                            _stmt_stack[-1].append(value_546)
                                                                                            value_547 = local_t2p_l544_4bfd037262_540
                                                                                            value_548 = _Cell(value_547)
                                                                                            _stmt_stack[-1].append(value_548)
                                                                                            value_549 = _Cell("def")
                                                                                            _stmt_stack[-1].append(value_549)
                                                                                            value_550 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_548, value_549)
                                                                                            _stmt_stack[-1].append(value_550)
                                                                                            value_551 = _Cell(value_550)
                                                                                            _stmt_stack[-1].append(value_551)
                                                                                            value_552 = _roots.keep(_Vector([value_546, value_551], 2))
                                                                                            local_t2p_l545_923cc8f8e1_552 = _roots.bind(_Cell(value_552))
                                                                                        value_554 = _roots.keep(local_t2p_l545_923cc8f8e1_552)
                                                                                        value_555 = value_554
                                                                                    value_556 = _Cell(value_555)
                                                                                    _stmt_stack[-1].append(value_556)
                                                                                    value_557 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_556)
                                                                                    _stmt_stack[-1].append(value_557)
                                                                                    value_558 = _Cell(value_557)
                                                                                    _stmt_stack[-1].append(value_558)
                                                                                    value_559 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_558)
                                                                                    _stmt_stack[-1].append(value_559)
                                                                                    local_t2p_l546_a6850d7b55_559 = _roots.bind(_Cell(value_559))
                                                                                with _roots.heap.statement_context:
                                                                                    value_561 = local_t2p_l546_a6850d7b55_559.get()
                                                                                    _stmt_stack[-1].append(value_561)
                                                                                    value_562 = _Cell(value_561)
                                                                                    _stmt_stack[-1].append(value_562)
                                                                                    value_563 = _Cell(0.0)
                                                                                    _stmt_stack[-1].append(value_563)
                                                                                    value_564 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_562, value_563)
                                                                                    local_t2p_l547_9596fa1b52_564 = value_564
                                                                                with _roots.heap.statement_context:
                                                                                    value_566 = None
                                                                                    try:
                                                                                        try:
                                                                                            with _roots.heap.statement_context:
                                                                                                while True:
                                                                                                    try:
                                                                                                        value_568 = local_t2p_l547_9596fa1b52_564
                                                                                                        value_569 = value_568 >= 0.0
                                                                                                        value_570 = value_569
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    if not value_570:
                                                                                                        break
                                                                                                    try:
                                                                                                        def value_571():
                                                                                                            nonlocal local_t2p_l543_2f6cc98940_528, local_t2p_l547_9596fa1b52_564
                                                                                                            with _roots.heap.scope_context:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_572 = local_t2p_l546_a6850d7b55_559.get()
                                                                                                                    _stmt_stack[-1].append(value_572)
                                                                                                                    value_573 = _Cell(value_572)
                                                                                                                    _stmt_stack[-1].append(value_573)
                                                                                                                    value_574 = local_t2p_l547_9596fa1b52_564
                                                                                                                    value_575 = _Cell(value_574)
                                                                                                                    _stmt_stack[-1].append(value_575)
                                                                                                                    value_576 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_573, value_575)
                                                                                                                    _stmt_stack[-1].append(value_576)
                                                                                                                    local_t2p_l548_ea772ff224_576 = value_576
                                                                                                                    _roots.scopes[-1].append(local_t2p_l548_ea772ff224_576)
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_578 = _Cell("allOf")
                                                                                                                    _stmt_stack[-1].append(value_578)
                                                                                                                    value_579 = _Cell(False)
                                                                                                                    _stmt_stack[-1].append(value_579)
                                                                                                                    value_580 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_578, value_579)
                                                                                                                    _stmt_stack[-1].append(value_580)
                                                                                                                    local_t2p_l549_ee579b0f4e_580 = value_580
                                                                                                                    _roots.scopes[-1].append(local_t2p_l549_ee579b0f4e_580)
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_582 = _Cell("existing")
                                                                                                                    _stmt_stack[-1].append(value_582)
                                                                                                                    value_583 = _Cell(False)
                                                                                                                    _stmt_stack[-1].append(value_583)
                                                                                                                    value_584 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_582, value_583)
                                                                                                                    _stmt_stack[-1].append(value_584)
                                                                                                                    local_t2p_l550_f2642d36b1_584 = value_584
                                                                                                                    _roots.scopes[-1].append(local_t2p_l550_f2642d36b1_584)
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_586 = local_t2p_l549_ee579b0f4e_580
                                                                                                                    value_587 = _Cell(value_586)
                                                                                                                    _stmt_stack[-1].append(value_587)
                                                                                                                    with _roots.heap.scope_context:
                                                                                                                        try:
                                                                                                                            value_588 = local_t2p_l548_ea772ff224_576
                                                                                                                            local_t2p_l551_4aa9d21e64_588 = value_588
                                                                                                                            _roots.scopes[-1].append(local_t2p_l551_4aa9d21e64_588)
                                                                                                                        finally:
                                                                                                                            if _stmt_heap.tables:
                                                                                                                                _stmt_heap.work += 1
                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                    _stmt_heap.collect()
                                                                                                                        value_590 = local_t2p_l551_4aa9d21e64_588
                                                                                                                        value_591 = value_590.tag
                                                                                                                        value_592 = value_591 == 0
                                                                                                                        value_593 = value_592
                                                                                                                        if not value_592:
                                                                                                                            value_594 = local_t2p_l551_4aa9d21e64_588
                                                                                                                            value_595 = value_594.tag
                                                                                                                            value_596 = value_595 == 1
                                                                                                                            value_593 = value_596
                                                                                                                        if value_593:
                                                                                                                            value_598 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                                            _stmt_stack[-1].append(value_598)
                                                                                                                            value_597 = value_598
                                                                                                                        else:
                                                                                                                            value_599 = local_t2p_l551_4aa9d21e64_588
                                                                                                                            value_600 = _Cell(value_599)
                                                                                                                            _stmt_stack[-1].append(value_600)
                                                                                                                            value_601 = _Cell("allOf")
                                                                                                                            _stmt_stack[-1].append(value_601)
                                                                                                                            value_602 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_600, value_601)
                                                                                                                            _stmt_stack[-1].append(value_602)
                                                                                                                            value_597 = value_602
                                                                                                                        value_603 = _roots.keep(value_597)
                                                                                                                    value_604 = _Cell(value_603)
                                                                                                                    _stmt_stack[-1].append(value_604)
                                                                                                                    value_605 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_587, value_604)
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    with _roots.heap.scope_context:
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_606 = _Cell("Array")
                                                                                                                            _stmt_stack[-1].append(value_606)
                                                                                                                            value_607 = _Cell(True)
                                                                                                                            _stmt_stack[-1].append(value_607)
                                                                                                                            value_608 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_606, value_607)
                                                                                                                            _stmt_stack[-1].append(value_608)
                                                                                                                            local_t2p_l552_26016538c9_608 = value_608
                                                                                                                            _roots.scopes[-1].append(local_t2p_l552_26016538c9_608)
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_610 = local_t2p_l552_26016538c9_608
                                                                                                                            value_611 = _Cell(value_610)
                                                                                                                            _stmt_stack[-1].append(value_611)
                                                                                                                            value_612 = "isArray"
                                                                                                                            value_613 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_612,))
                                                                                                                            _stmt_stack[-1].append(value_613)
                                                                                                                            value_614 = _Cell(value_613)
                                                                                                                            _stmt_stack[-1].append(value_614)
                                                                                                                            value_615 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_611, value_614)
                                                                                                                            _stmt_stack[-1].append(value_615)
                                                                                                                            local_t2p_l553_2a47907632_615 = value_615
                                                                                                                            _roots.scopes[-1].append(local_t2p_l553_2a47907632_615)
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_617 = local_t2p_l552_26016538c9_608
                                                                                                                            value_618 = _Cell(value_617)
                                                                                                                            _stmt_stack[-1].append(value_618)
                                                                                                                            value_619 = local_t2p_l553_2a47907632_615
                                                                                                                            value_620 = _Cell(value_619)
                                                                                                                            _stmt_stack[-1].append(value_620)
                                                                                                                            value_621 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_618, value_620)
                                                                                                                            _stmt_stack[-1].append(value_621)
                                                                                                                            local_t2p_l554_0f472eb6b2_621 = value_621
                                                                                                                            _roots.scopes[-1].append(local_t2p_l554_0f472eb6b2_621)
                                                                                                                        value_623 = local_t2p_l554_0f472eb6b2_621
                                                                                                                        value_624 = _Cell(value_623)
                                                                                                                        _stmt_stack[-1].append(value_624)
                                                                                                                        value_625 = local_t2p_l552_26016538c9_608
                                                                                                                        value_626 = _Cell(value_625)
                                                                                                                        _stmt_stack[-1].append(value_626)
                                                                                                                        value_627 = local_t2p_l553_2a47907632_615
                                                                                                                        value_628 = _Cell(value_627)
                                                                                                                        _stmt_stack[-1].append(value_628)
                                                                                                                        with _roots.heap.scope_context:
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_629 = local_t2p_l549_ee579b0f4e_580
                                                                                                                                value_630 = _Cell(value_629)
                                                                                                                                _stmt_stack[-1].append(value_630)
                                                                                                                                value_631 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_630)
                                                                                                                                _stmt_stack[-1].append(value_631)
                                                                                                                                value_632 = _Cell(value_631)
                                                                                                                                _stmt_stack[-1].append(value_632)
                                                                                                                                value_633 = _roots.keep(_Vector([value_632], 1))
                                                                                                                                local_t2p_l555_dfdcbc3755_633 = _roots.bind(_Cell(value_633))
                                                                                                                            value_635 = _roots.keep(local_t2p_l555_dfdcbc3755_633)
                                                                                                                            value_636 = value_635
                                                                                                                        value_637 = _Cell(value_636)
                                                                                                                        _stmt_stack[-1].append(value_637)
                                                                                                                        value_638 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_624, value_626, value_628, value_637)
                                                                                                                        _stmt_stack[-1].append(value_638)
                                                                                                                        value_639 = value_638
                                                                                                                    value_640 = _Cell(value_639)
                                                                                                                    _stmt_stack[-1].append(value_640)
                                                                                                                    value_641 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_640)
                                                                                                                    value_642 = not (value_641)
                                                                                                                    value_643 = value_642
                                                                                                                    value_644 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_643,))
                                                                                                                    _stmt_stack[-1].append(value_644)
                                                                                                                    value_645 = _Cell(value_644)
                                                                                                                    _stmt_stack[-1].append(value_645)
                                                                                                                    value_646 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_645)
                                                                                                                    if value_646:
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            raise _Continue()
                                                                                                                    else:
                                                                                                                        pass
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_647 = local_t2p_l550_f2642d36b1_584
                                                                                                                    value_648 = _Cell(value_647)
                                                                                                                    _stmt_stack[-1].append(value_648)
                                                                                                                    with _roots.heap.scope_context:
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_649 = local_t2p_l536_9efe786c56_473.get()
                                                                                                                            _stmt_stack[-1].append(value_649)
                                                                                                                            value_650 = _Cell(value_649)
                                                                                                                            _stmt_stack[-1].append(value_650)
                                                                                                                            value_651 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_650)
                                                                                                                            _stmt_stack[-1].append(value_651)
                                                                                                                            local_t2p_l556_15b400df29_651 = value_651
                                                                                                                            _roots.scopes[-1].append(local_t2p_l556_15b400df29_651)
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_653 = local_t2p_l556_15b400df29_651
                                                                                                                            value_654 = _Cell(value_653)
                                                                                                                            _stmt_stack[-1].append(value_654)
                                                                                                                            value_655 = "get"
                                                                                                                            value_656 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_655,))
                                                                                                                            _stmt_stack[-1].append(value_656)
                                                                                                                            value_657 = _Cell(value_656)
                                                                                                                            _stmt_stack[-1].append(value_657)
                                                                                                                            value_658 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_654, value_657)
                                                                                                                            _stmt_stack[-1].append(value_658)
                                                                                                                            local_t2p_l557_e2803761bd_658 = value_658
                                                                                                                            _roots.scopes[-1].append(local_t2p_l557_e2803761bd_658)
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_660 = local_t2p_l556_15b400df29_651
                                                                                                                            value_661 = _Cell(value_660)
                                                                                                                            _stmt_stack[-1].append(value_661)
                                                                                                                            value_662 = local_t2p_l557_e2803761bd_658
                                                                                                                            value_663 = _Cell(value_662)
                                                                                                                            _stmt_stack[-1].append(value_663)
                                                                                                                            value_664 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_661, value_663)
                                                                                                                            _stmt_stack[-1].append(value_664)
                                                                                                                            local_t2p_l558_a50ee4c0e6_664 = value_664
                                                                                                                            _roots.scopes[-1].append(local_t2p_l558_a50ee4c0e6_664)
                                                                                                                        value_666 = local_t2p_l558_a50ee4c0e6_664
                                                                                                                        value_667 = _Cell(value_666)
                                                                                                                        _stmt_stack[-1].append(value_667)
                                                                                                                        value_668 = local_t2p_l556_15b400df29_651
                                                                                                                        value_669 = _Cell(value_668)
                                                                                                                        _stmt_stack[-1].append(value_669)
                                                                                                                        value_670 = local_t2p_l557_e2803761bd_658
                                                                                                                        value_671 = _Cell(value_670)
                                                                                                                        _stmt_stack[-1].append(value_671)
                                                                                                                        with _roots.heap.scope_context:
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_672 = local_t2p_l549_ee579b0f4e_580
                                                                                                                                value_673 = _Cell(value_672)
                                                                                                                                _stmt_stack[-1].append(value_673)
                                                                                                                                value_674 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_673)
                                                                                                                                _stmt_stack[-1].append(value_674)
                                                                                                                                value_675 = _Cell(value_674)
                                                                                                                                _stmt_stack[-1].append(value_675)
                                                                                                                                value_676 = _roots.keep(_Vector([value_675], 1))
                                                                                                                                local_t2p_l559_2c535902bc_676 = _roots.bind(_Cell(value_676))
                                                                                                                            value_678 = _roots.keep(local_t2p_l559_2c535902bc_676)
                                                                                                                            value_679 = value_678
                                                                                                                        value_680 = _Cell(value_679)
                                                                                                                        _stmt_stack[-1].append(value_680)
                                                                                                                        value_681 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_667, value_669, value_671, value_680)
                                                                                                                        _stmt_stack[-1].append(value_681)
                                                                                                                        value_682 = value_681
                                                                                                                    value_683 = _Cell(value_682)
                                                                                                                    _stmt_stack[-1].append(value_683)
                                                                                                                    value_684 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_648, value_683)
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_685 = local_t2p_l550_f2642d36b1_584
                                                                                                                    value_686 = _Cell(value_685)
                                                                                                                    _stmt_stack[-1].append(value_686)
                                                                                                                    value_687 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_686)
                                                                                                                    _stmt_stack[-1].append(value_687)
                                                                                                                    value_688 = _Cell(value_687)
                                                                                                                    _stmt_stack[-1].append(value_688)
                                                                                                                    value_689 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_688)
                                                                                                                    if value_689:
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            with _roots.heap.scope_context:
                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                    value_690 = local_t2p_l550_f2642d36b1_584
                                                                                                                                    value_691 = _Cell(value_690)
                                                                                                                                    _stmt_stack[-1].append(value_691)
                                                                                                                                    value_692 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_691)
                                                                                                                                    _stmt_stack[-1].append(value_692)
                                                                                                                                    local_t2p_l560_5d6fc149fa_692 = value_692
                                                                                                                                    _roots.scopes[-1].append(local_t2p_l560_5d6fc149fa_692)
                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                    value_694 = local_t2p_l560_5d6fc149fa_692
                                                                                                                                    value_695 = _Cell(value_694)
                                                                                                                                    _stmt_stack[-1].append(value_695)
                                                                                                                                    value_696 = "push"
                                                                                                                                    value_697 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_696,))
                                                                                                                                    _stmt_stack[-1].append(value_697)
                                                                                                                                    value_698 = _Cell(value_697)
                                                                                                                                    _stmt_stack[-1].append(value_698)
                                                                                                                                    value_699 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_695, value_698)
                                                                                                                                    _stmt_stack[-1].append(value_699)
                                                                                                                                    local_t2p_l561_b018810c9d_699 = value_699
                                                                                                                                    _roots.scopes[-1].append(local_t2p_l561_b018810c9d_699)
                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                    value_701 = local_t2p_l560_5d6fc149fa_692
                                                                                                                                    value_702 = _Cell(value_701)
                                                                                                                                    _stmt_stack[-1].append(value_702)
                                                                                                                                    value_703 = local_t2p_l561_b018810c9d_699
                                                                                                                                    value_704 = _Cell(value_703)
                                                                                                                                    _stmt_stack[-1].append(value_704)
                                                                                                                                    value_705 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_702, value_704)
                                                                                                                                    _stmt_stack[-1].append(value_705)
                                                                                                                                    local_t2p_l562_5ff29ab6b7_705 = value_705
                                                                                                                                    _roots.scopes[-1].append(local_t2p_l562_5ff29ab6b7_705)
                                                                                                                                value_707 = local_t2p_l562_5ff29ab6b7_705
                                                                                                                                value_708 = _Cell(value_707)
                                                                                                                                _stmt_stack[-1].append(value_708)
                                                                                                                                value_709 = local_t2p_l560_5d6fc149fa_692
                                                                                                                                value_710 = _Cell(value_709)
                                                                                                                                _stmt_stack[-1].append(value_710)
                                                                                                                                value_711 = local_t2p_l561_b018810c9d_699
                                                                                                                                value_712 = _Cell(value_711)
                                                                                                                                _stmt_stack[-1].append(value_712)
                                                                                                                                with _roots.heap.scope_context:
                                                                                                                                    try:
                                                                                                                                        value_713 = local_t2p_l548_ea772ff224_576
                                                                                                                                        value_714 = _Cell(value_713)
                                                                                                                                        value_715 = _Vector([value_714], 1)
                                                                                                                                        local_t2p_l563_4270d02cdb_715 = _roots.bind(_Cell(value_715))
                                                                                                                                    finally:
                                                                                                                                        if _stmt_heap.tables:
                                                                                                                                            _stmt_heap.work += 1
                                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                _stmt_heap.collect()
                                                                                                                                    value_717 = _roots.keep(local_t2p_l563_4270d02cdb_715)
                                                                                                                                    value_718 = value_717
                                                                                                                                value_719 = _Cell(value_718)
                                                                                                                                _stmt_stack[-1].append(value_719)
                                                                                                                                value_720 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_708, value_710, value_712, value_719)
                                                                                                                                _stmt_stack[-1].append(value_720)
                                                                                                                                value_721 = value_720
                                                                                                                    else:
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            with _roots.heap.scope_context:
                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                    value_722 = local_t2p_l536_9efe786c56_473.get()
                                                                                                                                    _stmt_stack[-1].append(value_722)
                                                                                                                                    value_723 = _Cell(value_722)
                                                                                                                                    _stmt_stack[-1].append(value_723)
                                                                                                                                    value_724 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_723)
                                                                                                                                    _stmt_stack[-1].append(value_724)
                                                                                                                                    local_t2p_l564_efa1141083_724 = value_724
                                                                                                                                    _roots.scopes[-1].append(local_t2p_l564_efa1141083_724)
                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                    value_726 = local_t2p_l564_efa1141083_724
                                                                                                                                    value_727 = _Cell(value_726)
                                                                                                                                    _stmt_stack[-1].append(value_727)
                                                                                                                                    value_728 = "set"
                                                                                                                                    value_729 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_728,))
                                                                                                                                    _stmt_stack[-1].append(value_729)
                                                                                                                                    value_730 = _Cell(value_729)
                                                                                                                                    _stmt_stack[-1].append(value_730)
                                                                                                                                    value_731 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_727, value_730)
                                                                                                                                    _stmt_stack[-1].append(value_731)
                                                                                                                                    local_t2p_l565_579a05e406_731 = value_731
                                                                                                                                    _roots.scopes[-1].append(local_t2p_l565_579a05e406_731)
                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                    value_733 = local_t2p_l564_efa1141083_724
                                                                                                                                    value_734 = _Cell(value_733)
                                                                                                                                    _stmt_stack[-1].append(value_734)
                                                                                                                                    value_735 = local_t2p_l565_579a05e406_731
                                                                                                                                    value_736 = _Cell(value_735)
                                                                                                                                    _stmt_stack[-1].append(value_736)
                                                                                                                                    value_737 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_734, value_736)
                                                                                                                                    _stmt_stack[-1].append(value_737)
                                                                                                                                    local_t2p_l566_9f1d9cc683_737 = value_737
                                                                                                                                    _roots.scopes[-1].append(local_t2p_l566_9f1d9cc683_737)
                                                                                                                                value_739 = local_t2p_l566_9f1d9cc683_737
                                                                                                                                value_740 = _Cell(value_739)
                                                                                                                                _stmt_stack[-1].append(value_740)
                                                                                                                                value_741 = local_t2p_l564_efa1141083_724
                                                                                                                                value_742 = _Cell(value_741)
                                                                                                                                _stmt_stack[-1].append(value_742)
                                                                                                                                value_743 = local_t2p_l565_579a05e406_731
                                                                                                                                value_744 = _Cell(value_743)
                                                                                                                                _stmt_stack[-1].append(value_744)
                                                                                                                                with _roots.heap.scope_context:
                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                        value_745 = local_t2p_l549_ee579b0f4e_580
                                                                                                                                        value_746 = _Cell(value_745)
                                                                                                                                        _stmt_stack[-1].append(value_746)
                                                                                                                                        value_747 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_746)
                                                                                                                                        _stmt_stack[-1].append(value_747)
                                                                                                                                        value_748 = _Cell(value_747)
                                                                                                                                        _stmt_stack[-1].append(value_748)
                                                                                                                                        with _roots.heap.scope_context:
                                                                                                                                            try:
                                                                                                                                                value_749 = local_t2p_l548_ea772ff224_576
                                                                                                                                                value_750 = _Cell(value_749)
                                                                                                                                                value_751 = _Vector([value_750], 1)
                                                                                                                                                local_t2p_l567_87123bd059_751 = _roots.bind(_Cell(value_751))
                                                                                                                                            finally:
                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                            value_753 = _roots.keep(local_t2p_l567_87123bd059_751)
                                                                                                                                            value_754 = value_753
                                                                                                                                        value_755 = _Cell(value_754)
                                                                                                                                        _stmt_stack[-1].append(value_755)
                                                                                                                                        value_756 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_755)
                                                                                                                                        _stmt_stack[-1].append(value_756)
                                                                                                                                        value_757 = _Cell(value_756)
                                                                                                                                        _stmt_stack[-1].append(value_757)
                                                                                                                                        value_758 = _roots.keep(_Vector([value_748, value_757], 2))
                                                                                                                                        local_t2p_l568_4d938ee070_758 = _roots.bind(_Cell(value_758))
                                                                                                                                    value_760 = _roots.keep(local_t2p_l568_4d938ee070_758)
                                                                                                                                    value_761 = value_760
                                                                                                                                value_762 = _Cell(value_761)
                                                                                                                                _stmt_stack[-1].append(value_762)
                                                                                                                                value_763 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_740, value_742, value_744, value_762)
                                                                                                                                _stmt_stack[-1].append(value_763)
                                                                                                                                value_764 = value_763
                                                                                                        value_571()
                                                                                                    except _Continue:
                                                                                                        pass
                                                                                                    except _Break:
                                                                                                        break
                                                                                                    try:
                                                                                                        def value_765():
                                                                                                            nonlocal local_t2p_l543_2f6cc98940_528, local_t2p_l547_9596fa1b52_564
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_766 = local_t2p_l546_a6850d7b55_559.get()
                                                                                                                _stmt_stack[-1].append(value_766)
                                                                                                                value_767 = _Cell(value_766)
                                                                                                                _stmt_stack[-1].append(value_767)
                                                                                                                value_768 = local_t2p_l547_9596fa1b52_564
                                                                                                                value_769 = value_768 + 1.0
                                                                                                                value_770 = _Cell(value_769)
                                                                                                                _stmt_stack[-1].append(value_770)
                                                                                                                value_771 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_767, value_770)
                                                                                                                local_t2p_l547_9596fa1b52_564 = value_771
                                                                                                        value_765()
                                                                                                    except _Continue:
                                                                                                        continue
                                                                                                    except _Break:
                                                                                                        break
                                                                                        except _Thrown as value_567:
                                                                                            if value_567.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l569_e4066fede4_771 = _roots.bind(_Cell(value_567.value))
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_773 = None
                                                                                                        try:
                                                                                                            try:
                                                                                                                def value_775():
                                                                                                                    nonlocal local_t2p_l543_2f6cc98940_528, local_t2p_l547_9596fa1b52_564
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_776 = local_t2p_l546_a6850d7b55_559.get()
                                                                                                                        _stmt_stack[-1].append(value_776)
                                                                                                                        value_777 = _Cell(value_776)
                                                                                                                        _stmt_stack[-1].append(value_777)
                                                                                                                        value_778 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_777)
                                                                                                                value_775()
                                                                                                            except _Thrown as value_774:
                                                                                                                if value_774.type_key == "_exception_e18b50ad06c684":
                                                                                                                    with _roots.heap.scope_context:
                                                                                                                        local_t2p_l570_031a6232cd_778 = _roots.bind(_Cell(value_774.value))
                                                                                                                else:
                                                                                                                    raise
                                                                                                        except BaseException as value_774:
                                                                                                            value_773 = value_774
                                                                                                        if not isinstance(value_773, (_Exit, _Abort)):
                                                                                                            try:
                                                                                                                with _Unwinding(state, value_773):
                                                                                                                    pass
                                                                                                            except BaseException as value_774:
                                                                                                                value_773 = value_774
                                                                                                        if value_773 is not None:
                                                                                                            raise value_773
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_780 = local_t2p_l569_e4066fede4_771.get()
                                                                                                        _stmt_stack[-1].append(value_780)
                                                                                                        raise _Thrown("_exception_e18b50ad06c684", value_780, True)
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_567:
                                                                                        value_566 = value_567
                                                                                    if not isinstance(value_566, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_566):
                                                                                                def value_781():
                                                                                                    nonlocal local_t2p_l543_2f6cc98940_528, local_t2p_l547_9596fa1b52_564
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_782 = local_t2p_l546_a6850d7b55_559.get()
                                                                                                        _stmt_stack[-1].append(value_782)
                                                                                                        value_783 = _Cell(value_782)
                                                                                                        _stmt_stack[-1].append(value_783)
                                                                                                        value_784 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_783)
                                                                                                value_781()
                                                                                        except BaseException as value_567:
                                                                                            value_566 = value_567
                                                                                    if value_566 is not None:
                                                                                        raise value_566
                                                                except _Continue:
                                                                    pass
                                                                except _Break:
                                                                    break
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_785 = local_t2p_l542_38d677de85_523.get()
                                                                        _stmt_stack[-1].append(value_785)
                                                                        value_786 = _Cell(value_785)
                                                                        _stmt_stack[-1].append(value_786)
                                                                        value_787 = local_t2p_l543_2f6cc98940_528
                                                                        value_788 = value_787 + 1.0
                                                                        value_789 = _Cell(value_788)
                                                                        _stmt_stack[-1].append(value_789)
                                                                        value_790 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_786, value_789)
                                                                        local_t2p_l543_2f6cc98940_528 = value_790
                                                                except _Continue:
                                                                    continue
                                                                except _Break:
                                                                    break
                                                    value_532()
                                                except _Thrown as value_531:
                                                    if value_531.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l571_1d9b267f7c_790 = _roots.bind(_Cell(value_531.value))
                                                            with _roots.heap.statement_context:
                                                                value_792 = None
                                                                try:
                                                                    try:
                                                                        def value_794():
                                                                            nonlocal local_t2p_l543_2f6cc98940_528
                                                                            with _roots.heap.statement_context:
                                                                                value_795 = local_t2p_l542_38d677de85_523.get()
                                                                                _stmt_stack[-1].append(value_795)
                                                                                value_796 = _Cell(value_795)
                                                                                _stmt_stack[-1].append(value_796)
                                                                                value_797 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_796)
                                                                        value_794()
                                                                    except _Thrown as value_793:
                                                                        if value_793.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l572_9c6a68fa26_797 = _roots.bind(_Cell(value_793.value))
                                                                        else:
                                                                            raise
                                                                except BaseException as value_793:
                                                                    value_792 = value_793
                                                                if not isinstance(value_792, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_792):
                                                                            pass
                                                                    except BaseException as value_793:
                                                                        value_792 = value_793
                                                                if value_792 is not None:
                                                                    raise value_792
                                                            with _roots.heap.statement_context:
                                                                value_799 = local_t2p_l571_1d9b267f7c_790.get()
                                                                _stmt_stack[-1].append(value_799)
                                                                raise _Thrown("_exception_e18b50ad06c684", value_799, True)
                                                    else:
                                                        raise
                                            except BaseException as value_531:
                                                value_530 = value_531
                                            if not isinstance(value_530, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_530):
                                                        def value_800():
                                                            nonlocal local_t2p_l543_2f6cc98940_528
                                                            with _roots.heap.statement_context:
                                                                value_801 = local_t2p_l542_38d677de85_523.get()
                                                                _stmt_stack[-1].append(value_801)
                                                                value_802 = _Cell(value_801)
                                                                _stmt_stack[-1].append(value_802)
                                                                value_803 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_802)
                                                        value_800()
                                                except BaseException as value_531:
                                                    value_530 = value_531
                                            if value_530 is not None:
                                                raise value_530
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_804 = local_t2p_l491_126243e8fb_3.get()
                                            _stmt_stack[-1].append(value_804)
                                            value_805 = _Cell(value_804)
                                            _stmt_stack[-1].append(value_805)
                                            value_806 = _Cell("intersections")
                                            _stmt_stack[-1].append(value_806)
                                            value_807 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_805, value_806)
                                            _stmt_stack[-1].append(value_807)
                                            value_808 = _Cell(value_807)
                                            _stmt_stack[-1].append(value_808)
                                            value_809 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_808)
                                            _stmt_stack[-1].append(value_809)
                                            local_t2p_l573_faea95a5e7_809 = _roots.bind(_Cell(value_809))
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
                                            value_811 = local_t2p_l573_faea95a5e7_809.get()
                                            _stmt_stack[-1].append(value_811)
                                            value_812 = _Cell(value_811)
                                            _stmt_stack[-1].append(value_812)
                                            value_813 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_813)
                                            value_814 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_812, value_813)
                                            local_t2p_l574_0796ad2be3_814 = value_814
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
                                            value_816 = None
                                            try:
                                                try:
                                                    def value_818():
                                                        nonlocal local_t2p_l574_0796ad2be3_814
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_819 = local_t2p_l574_0796ad2be3_814
                                                                    value_820 = value_819 >= 0.0
                                                                    value_821 = value_820
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                if not value_821:
                                                                    break
                                                                try:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_822 = local_t2p_l573_faea95a5e7_809.get()
                                                                            _stmt_stack[-1].append(value_822)
                                                                            value_823 = _Cell(value_822)
                                                                            _stmt_stack[-1].append(value_823)
                                                                            value_824 = local_t2p_l574_0796ad2be3_814
                                                                            value_825 = _Cell(value_824)
                                                                            _stmt_stack[-1].append(value_825)
                                                                            value_826 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_823, value_825)
                                                                            _stmt_stack[-1].append(value_826)
                                                                            local_t2p_l575_47f4bb310b_826 = _roots.bind(_Cell(value_826))
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_828 = local_t2p_l536_9efe786c56_473.get()
                                                                                                    _stmt_stack[-1].append(value_828)
                                                                                                    value_829 = _Cell(value_828)
                                                                                                    _stmt_stack[-1].append(value_829)
                                                                                                    value_830 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_829)
                                                                                                    _stmt_stack[-1].append(value_830)
                                                                                                    local_t2p_l576_40d0b7954d_830 = value_830
                                                                                                    _roots.scopes[-1].append(local_t2p_l576_40d0b7954d_830)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_832 = local_t2p_l576_40d0b7954d_830
                                                                                                    value_833 = _Cell(value_832)
                                                                                                    _stmt_stack[-1].append(value_833)
                                                                                                    value_834 = "get"
                                                                                                    value_835 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_834,))
                                                                                                    _stmt_stack[-1].append(value_835)
                                                                                                    value_836 = _Cell(value_835)
                                                                                                    _stmt_stack[-1].append(value_836)
                                                                                                    value_837 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_833, value_836)
                                                                                                    _stmt_stack[-1].append(value_837)
                                                                                                    local_t2p_l577_ad277bd12b_837 = value_837
                                                                                                    _roots.scopes[-1].append(local_t2p_l577_ad277bd12b_837)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_839 = local_t2p_l576_40d0b7954d_830
                                                                                                    value_840 = _Cell(value_839)
                                                                                                    _stmt_stack[-1].append(value_840)
                                                                                                    value_841 = local_t2p_l577_ad277bd12b_837
                                                                                                    value_842 = _Cell(value_841)
                                                                                                    _stmt_stack[-1].append(value_842)
                                                                                                    value_843 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_840, value_842)
                                                                                                    _stmt_stack[-1].append(value_843)
                                                                                                    local_t2p_l578_3cf192e1e4_843 = value_843
                                                                                                    _roots.scopes[-1].append(local_t2p_l578_3cf192e1e4_843)
                                                                                                value_845 = local_t2p_l578_3cf192e1e4_843
                                                                                                value_846 = _Cell(value_845)
                                                                                                _stmt_stack[-1].append(value_846)
                                                                                                value_847 = local_t2p_l576_40d0b7954d_830
                                                                                                value_848 = _Cell(value_847)
                                                                                                _stmt_stack[-1].append(value_848)
                                                                                                value_849 = local_t2p_l577_ad277bd12b_837
                                                                                                value_850 = _Cell(value_849)
                                                                                                _stmt_stack[-1].append(value_850)
                                                                                                def value_851():
                                                                                                    nonlocal local_t2p_l574_0796ad2be3_814
                                                                                                    with _roots.heap.scope_context:
                                                                                                        try:
                                                                                                            value_852 = local_t2p_l575_47f4bb310b_826.get()
                                                                                                            value_853 = _Cell(value_852)
                                                                                                            value_854 = _Vector([value_853], 1)
                                                                                                            local_t2p_l579_5663c96628_854 = _roots.bind(_Cell(value_854))
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                        value_856 = _roots.keep(local_t2p_l579_5663c96628_854)
                                                                                                        value_857 = value_856
                                                                                                    return value_857
                                                                                                value_858 = _roots.keep(value_851())
                                                                                                value_859 = _Cell(value_858)
                                                                                                _stmt_stack[-1].append(value_859)
                                                                                                value_860 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_846, value_848, value_850, value_859)
                                                                                                _stmt_stack[-1].append(value_860)
                                                                                                value_861 = value_860
                                                                                            local_t2p_l580_2e3b90f1e5_861 = value_861
                                                                                            _roots.scopes[-1].append(local_t2p_l580_2e3b90f1e5_861)
                                                                                        value_863 = local_t2p_l580_2e3b90f1e5_861
                                                                                        value_864 = value_863.tag
                                                                                        value_865 = value_864 == 0
                                                                                        value_866 = value_865
                                                                                        if not value_865:
                                                                                            value_867 = local_t2p_l580_2e3b90f1e5_861
                                                                                            value_868 = value_867.tag
                                                                                            value_869 = value_868 == 1
                                                                                            value_866 = value_869
                                                                                        if value_866:
                                                                                            with _roots.heap.scope_context:
                                                                                                try:
                                                                                                    value_871 = _Vector([], 0)
                                                                                                    local_t2p_l581_a21ccbd132_871 = _roots.bind(_Cell(value_871))
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                value_873 = _roots.keep(local_t2p_l581_a21ccbd132_871)
                                                                                                value_874 = value_873
                                                                                            value_875 = _Cell(value_874)
                                                                                            _stmt_stack[-1].append(value_875)
                                                                                            value_876 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_875)
                                                                                            _stmt_stack[-1].append(value_876)
                                                                                            value_870 = value_876
                                                                                        else:
                                                                                            value_877 = local_t2p_l580_2e3b90f1e5_861
                                                                                            value_870 = value_877
                                                                                        value_878 = _roots.keep(value_870)
                                                                                    value_879 = _Cell(value_878)
                                                                                    _stmt_stack[-1].append(value_879)
                                                                                    value_880 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_879)
                                                                                    _stmt_stack[-1].append(value_880)
                                                                                    local_t2p_l582_9d7e92cd4c_880 = _roots.bind(_Cell(value_880))
                                                                                with _roots.heap.statement_context:
                                                                                    value_882 = local_t2p_l582_9d7e92cd4c_880.get()
                                                                                    _stmt_stack[-1].append(value_882)
                                                                                    value_883 = _Cell(value_882)
                                                                                    _stmt_stack[-1].append(value_883)
                                                                                    value_884 = _Cell(0.0)
                                                                                    _stmt_stack[-1].append(value_884)
                                                                                    value_885 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_883, value_884)
                                                                                    local_t2p_l583_86a49d153c_885 = value_885
                                                                                with _roots.heap.statement_context:
                                                                                    value_887 = None
                                                                                    try:
                                                                                        try:
                                                                                            with _roots.heap.statement_context:
                                                                                                while True:
                                                                                                    try:
                                                                                                        value_889 = local_t2p_l583_86a49d153c_885
                                                                                                        value_890 = value_889 >= 0.0
                                                                                                        value_891 = value_890
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    if not value_891:
                                                                                                        break
                                                                                                    try:
                                                                                                        def value_892():
                                                                                                            nonlocal local_t2p_l574_0796ad2be3_814, local_t2p_l583_86a49d153c_885
                                                                                                            with _roots.heap.scope_context:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_893 = local_t2p_l582_9d7e92cd4c_880.get()
                                                                                                                    _stmt_stack[-1].append(value_893)
                                                                                                                    value_894 = _Cell(value_893)
                                                                                                                    _stmt_stack[-1].append(value_894)
                                                                                                                    value_895 = local_t2p_l583_86a49d153c_885
                                                                                                                    value_896 = _Cell(value_895)
                                                                                                                    _stmt_stack[-1].append(value_896)
                                                                                                                    value_897 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_894, value_896)
                                                                                                                    _stmt_stack[-1].append(value_897)
                                                                                                                    local_t2p_l584_57f02854f9_897 = value_897
                                                                                                                    _roots.scopes[-1].append(local_t2p_l584_57f02854f9_897)
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_899 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:16631")
                                                                                                                    _stmt_stack[-1].append(value_899)
                                                                                                                    value_900 = _Cell("foldIntersection")
                                                                                                                    _stmt_stack[-1].append(value_900)
                                                                                                                    value_901 = _Cell(1.0)
                                                                                                                    _stmt_stack[-1].append(value_901)
                                                                                                                    value_902 = _Cell("function foldIntersection(json) {\n    const allOf = json.allOf;\n    if (!Array.isArray(allOf) || allOf.length < 2)\n        return;\n    // An `override` runs before this pass and may have written object keywords onto the intersection itself. Those are deliberate, so decline rather than overwrite them.\n    for (const key of FOLDABLE_KEYS)\n        if (key in json)\n            return;\n    // An intersection distributes over a union: `A & (X | Y)` is `(A & X) | (A & Y)`. Only the first union is distributed over; a second one stays among the members every branch folds against, where it fails the object check and declines the whole intersection rather than multiplying out.\n    const unions = allOf.filter((m) => UNION_KEYS.some((k) => Array.isArray(m[k])));\n    let folded = null;\n    if (!unions.length) {\n        folded = foldObjects(allOf);\n    }\n    else {\n        const union = unions[0];\n        const keyword = UNION_KEYS.find((k) => Array.isArray(union[k]));\n        if (Object.keys(union).length !== 1)\n            return;\n        const rest = allOf.filter((m) => m !== union);\n        const branches = union[keyword].map((branch) => foldObjects([...rest, branch]));\n        if (branches.some((b) => !b))\n            return;\n        folded = { [keyword]: branches };\n    }\n    if (!folded)\n        return;\n    delete json.allOf;\n    assignProps(json, folded);\n}")
                                                                                                                    _stmt_stack[-1].append(value_902)
                                                                                                                    value_903 = _Cell(True)
                                                                                                                    _stmt_stack[-1].append(value_903)
                                                                                                                    value_904 = _Cell(True)
                                                                                                                    _stmt_stack[-1].append(value_904)
                                                                                                                    def value_905():
                                                                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                                                                            return unit_d33207cfb7ea.fn____npm_cache_packages_e149b34141797f1bdf_1c20e6c6e3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                                                                        def clone():
                                                                                                                            return value_905()
                                                                                                                        return _Function(unit_d33207cfb7ea.fn____npm_cache_packages_e149b34141797f1bdf_1c20e6c6e3, invoke, clone, state._function_code(unit_d33207cfb7ea.fn____npm_cache_packages_e149b34141797f1bdf_1c20e6c6e3), (state, ))
                                                                                                                    value_906 = _roots.keep(value_905())
                                                                                                                    value_907 = _Cell(value_906)
                                                                                                                    _stmt_stack[-1].append(value_907)
                                                                                                                    value_908 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_899, value_900, value_901, value_902, value_903, value_904, value_907)
                                                                                                                    _stmt_stack[-1].append(value_908)
                                                                                                                    value_909 = _Cell(value_908)
                                                                                                                    _stmt_stack[-1].append(value_909)
                                                                                                                    value_910 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                                    _stmt_stack[-1].append(value_910)
                                                                                                                    value_911 = _Cell(value_910)
                                                                                                                    _stmt_stack[-1].append(value_911)
                                                                                                                    with _roots.heap.scope_context:
                                                                                                                        try:
                                                                                                                            value_912 = local_t2p_l584_57f02854f9_897
                                                                                                                            value_913 = _Cell(value_912)
                                                                                                                            value_914 = _Vector([value_913], 1)
                                                                                                                            local_t2p_l585_ac66cdd81c_914 = _roots.bind(_Cell(value_914))
                                                                                                                        finally:
                                                                                                                            if _stmt_heap.tables:
                                                                                                                                _stmt_heap.work += 1
                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                    _stmt_heap.collect()
                                                                                                                        value_916 = _roots.keep(local_t2p_l585_ac66cdd81c_914)
                                                                                                                        value_917 = value_916
                                                                                                                    value_918 = _Cell(value_917)
                                                                                                                    _stmt_stack[-1].append(value_918)
                                                                                                                    value_919 = _Cell("foldIntersection")
                                                                                                                    _stmt_stack[-1].append(value_919)
                                                                                                                    value_920 = _Cell(True)
                                                                                                                    _stmt_stack[-1].append(value_920)
                                                                                                                    value_921 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_909, value_911, value_918, value_919, value_920)
                                                                                                                    _stmt_stack[-1].append(value_921)
                                                                                                        value_892()
                                                                                                    except _Continue:
                                                                                                        pass
                                                                                                    except _Break:
                                                                                                        break
                                                                                                    try:
                                                                                                        def value_922():
                                                                                                            nonlocal local_t2p_l574_0796ad2be3_814, local_t2p_l583_86a49d153c_885
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_923 = local_t2p_l582_9d7e92cd4c_880.get()
                                                                                                                _stmt_stack[-1].append(value_923)
                                                                                                                value_924 = _Cell(value_923)
                                                                                                                _stmt_stack[-1].append(value_924)
                                                                                                                value_925 = local_t2p_l583_86a49d153c_885
                                                                                                                value_926 = value_925 + 1.0
                                                                                                                value_927 = _Cell(value_926)
                                                                                                                _stmt_stack[-1].append(value_927)
                                                                                                                value_928 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_924, value_927)
                                                                                                                local_t2p_l583_86a49d153c_885 = value_928
                                                                                                        value_922()
                                                                                                    except _Continue:
                                                                                                        continue
                                                                                                    except _Break:
                                                                                                        break
                                                                                        except _Thrown as value_888:
                                                                                            if value_888.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l586_d888c7611e_928 = _roots.bind(_Cell(value_888.value))
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_930 = None
                                                                                                        try:
                                                                                                            try:
                                                                                                                def value_932():
                                                                                                                    nonlocal local_t2p_l574_0796ad2be3_814, local_t2p_l583_86a49d153c_885
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_933 = local_t2p_l582_9d7e92cd4c_880.get()
                                                                                                                        _stmt_stack[-1].append(value_933)
                                                                                                                        value_934 = _Cell(value_933)
                                                                                                                        _stmt_stack[-1].append(value_934)
                                                                                                                        value_935 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_934)
                                                                                                                value_932()
                                                                                                            except _Thrown as value_931:
                                                                                                                if value_931.type_key == "_exception_e18b50ad06c684":
                                                                                                                    with _roots.heap.scope_context:
                                                                                                                        local_t2p_l587_ef53ba7415_935 = _roots.bind(_Cell(value_931.value))
                                                                                                                else:
                                                                                                                    raise
                                                                                                        except BaseException as value_931:
                                                                                                            value_930 = value_931
                                                                                                        if not isinstance(value_930, (_Exit, _Abort)):
                                                                                                            try:
                                                                                                                with _Unwinding(state, value_930):
                                                                                                                    pass
                                                                                                            except BaseException as value_931:
                                                                                                                value_930 = value_931
                                                                                                        if value_930 is not None:
                                                                                                            raise value_930
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_937 = local_t2p_l586_d888c7611e_928.get()
                                                                                                        _stmt_stack[-1].append(value_937)
                                                                                                        raise _Thrown("_exception_e18b50ad06c684", value_937, True)
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_888:
                                                                                        value_887 = value_888
                                                                                    if not isinstance(value_887, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_887):
                                                                                                def value_938():
                                                                                                    nonlocal local_t2p_l574_0796ad2be3_814, local_t2p_l583_86a49d153c_885
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_939 = local_t2p_l582_9d7e92cd4c_880.get()
                                                                                                        _stmt_stack[-1].append(value_939)
                                                                                                        value_940 = _Cell(value_939)
                                                                                                        _stmt_stack[-1].append(value_940)
                                                                                                        value_941 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_940)
                                                                                                value_938()
                                                                                        except BaseException as value_888:
                                                                                            value_887 = value_888
                                                                                    if value_887 is not None:
                                                                                        raise value_887
                                                                except _Continue:
                                                                    pass
                                                                except _Break:
                                                                    break
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_942 = local_t2p_l573_faea95a5e7_809.get()
                                                                        _stmt_stack[-1].append(value_942)
                                                                        value_943 = _Cell(value_942)
                                                                        _stmt_stack[-1].append(value_943)
                                                                        value_944 = local_t2p_l574_0796ad2be3_814
                                                                        value_945 = value_944 + 1.0
                                                                        value_946 = _Cell(value_945)
                                                                        _stmt_stack[-1].append(value_946)
                                                                        value_947 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_943, value_946)
                                                                        local_t2p_l574_0796ad2be3_814 = value_947
                                                                except _Continue:
                                                                    continue
                                                                except _Break:
                                                                    break
                                                    value_818()
                                                except _Thrown as value_817:
                                                    if value_817.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l588_bc059e6636_947 = _roots.bind(_Cell(value_817.value))
                                                            with _roots.heap.statement_context:
                                                                value_949 = None
                                                                try:
                                                                    try:
                                                                        def value_951():
                                                                            nonlocal local_t2p_l574_0796ad2be3_814
                                                                            with _roots.heap.statement_context:
                                                                                value_952 = local_t2p_l573_faea95a5e7_809.get()
                                                                                _stmt_stack[-1].append(value_952)
                                                                                value_953 = _Cell(value_952)
                                                                                _stmt_stack[-1].append(value_953)
                                                                                value_954 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_953)
                                                                        value_951()
                                                                    except _Thrown as value_950:
                                                                        if value_950.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l589_4a5b73129b_954 = _roots.bind(_Cell(value_950.value))
                                                                        else:
                                                                            raise
                                                                except BaseException as value_950:
                                                                    value_949 = value_950
                                                                if not isinstance(value_949, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_949):
                                                                            pass
                                                                    except BaseException as value_950:
                                                                        value_949 = value_950
                                                                if value_949 is not None:
                                                                    raise value_949
                                                            with _roots.heap.statement_context:
                                                                value_956 = local_t2p_l588_bc059e6636_947.get()
                                                                _stmt_stack[-1].append(value_956)
                                                                raise _Thrown("_exception_e18b50ad06c684", value_956, True)
                                                    else:
                                                        raise
                                            except BaseException as value_817:
                                                value_816 = value_817
                                            if not isinstance(value_816, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_816):
                                                        def value_957():
                                                            nonlocal local_t2p_l574_0796ad2be3_814
                                                            with _roots.heap.statement_context:
                                                                value_958 = local_t2p_l573_faea95a5e7_809.get()
                                                                _stmt_stack[-1].append(value_958)
                                                                value_959 = _Cell(value_958)
                                                                _stmt_stack[-1].append(value_959)
                                                                value_960 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_959)
                                                        value_957()
                                                except BaseException as value_817:
                                                    value_816 = value_817
                                            if value_816 is not None:
                                                raise value_816
                        else:
                            pass
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_961 = local_t2p_l495_67f356c5ec_16.get()
                _stmt_stack[-1].append(value_961)
                value_962 = _Cell(value_961)
                _stmt_stack[-1].append(value_962)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_963 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_963)
                        local_t2p_l590_c8a82b8591_963 = value_963
                        _roots.scopes[-1].append(local_t2p_l590_c8a82b8591_963)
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
                    value_965 = local_t2p_l590_c8a82b8591_963
                    value_966 = value_965
                value_967 = _Cell(value_966)
                _stmt_stack[-1].append(value_967)
                value_968 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_962, value_967)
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
                try:
                    local_t2p_l591_f4ccb114d8_968 = True
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    value_970 = local_t2p_l591_f4ccb114d8_968
                    if value_970:
                        _stmt_stack.append([])
                        try:
                            value_971 = local_t2p_l491_126243e8fb_3.get()
                            _stmt_stack[-1].append(value_971)
                            value_972 = _Cell(value_971)
                            _stmt_stack[-1].append(value_972)
                            value_973 = _Cell("target")
                            _stmt_stack[-1].append(value_973)
                            value_974 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_972, value_973)
                            _stmt_stack[-1].append(value_974)
                            value_975 = _Cell(value_974)
                            _stmt_stack[-1].append(value_975)
                            value_976 = "draft-2020-12"
                            value_977 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_976,))
                            _stmt_stack[-1].append(value_977)
                            value_978 = _Cell(value_977)
                            _stmt_stack[-1].append(value_978)
                            value_979 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_975, value_978)
                            value_980 = value_979
                            value_981 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_980,))
                            _stmt_stack[-1].append(value_981)
                            value_982 = _Cell(value_981)
                            _stmt_stack[-1].append(value_982)
                            value_983 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_982)
                            if value_983:
                                try:
                                    local_t2p_l591_f4ccb114d8_968 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_984 = local_t2p_l495_67f356c5ec_16.get()
                                            _stmt_stack[-1].append(value_984)
                                            value_985 = _Cell(value_984)
                                            _stmt_stack[-1].append(value_985)
                                            value_986 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_985)
                                            _stmt_stack[-1].append(value_986)
                                            local_t2p_l592_8741627745_986 = _roots.bind(_Cell(value_986))
                                        try:
                                            value_988 = "$schema"
                                            value_989 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_988,))
                                            local_t2p_l593_49880a0aff_989 = _roots.bind(_Cell(value_989))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_991():
                                            nonlocal local_t2p_l591_f4ccb114d8_968
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_992 = "https://json-schema.org/draft/2020-12/schema"
                                                    value_993 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_992,))
                                                    local_t2p_l594_2eb9e74e20_993 = value_993
                                                    _roots.scopes[-1].append(local_t2p_l594_2eb9e74e20_993)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_995 = local_t2p_l592_8741627745_986.get()
                                                    _stmt_stack[-1].append(value_995)
                                                    value_996 = _Cell(value_995)
                                                    _stmt_stack[-1].append(value_996)
                                                    value_997 = local_t2p_l593_49880a0aff_989.get()
                                                    _stmt_stack[-1].append(value_997)
                                                    value_998 = _Cell(value_997)
                                                    _stmt_stack[-1].append(value_998)
                                                    value_999 = local_t2p_l594_2eb9e74e20_993
                                                    value_1000 = _Cell(value_999)
                                                    _stmt_stack[-1].append(value_1000)
                                                    value_1001 = _Cell(True)
                                                    _stmt_stack[-1].append(value_1001)
                                                    value_1002 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_996, value_998, value_1000, value_1001)
                                                value_1003 = local_t2p_l594_2eb9e74e20_993
                                                value_1004 = value_1003
                                            return value_1004
                                        value_1005 = _roots.keep(value_991())
                                        value_1006 = value_1005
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
                    value_1007 = local_t2p_l591_f4ccb114d8_968
                    if value_1007:
                        _stmt_stack.append([])
                        try:
                            value_1008 = local_t2p_l491_126243e8fb_3.get()
                            _stmt_stack[-1].append(value_1008)
                            value_1009 = _Cell(value_1008)
                            _stmt_stack[-1].append(value_1009)
                            value_1010 = _Cell("target")
                            _stmt_stack[-1].append(value_1010)
                            value_1011 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1009, value_1010)
                            _stmt_stack[-1].append(value_1011)
                            value_1012 = _Cell(value_1011)
                            _stmt_stack[-1].append(value_1012)
                            value_1013 = "draft-07"
                            value_1014 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1013,))
                            _stmt_stack[-1].append(value_1014)
                            value_1015 = _Cell(value_1014)
                            _stmt_stack[-1].append(value_1015)
                            value_1016 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1012, value_1015)
                            value_1017 = value_1016
                            value_1018 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1017,))
                            _stmt_stack[-1].append(value_1018)
                            value_1019 = _Cell(value_1018)
                            _stmt_stack[-1].append(value_1019)
                            value_1020 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1019)
                            if value_1020:
                                try:
                                    local_t2p_l591_f4ccb114d8_968 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_1021 = local_t2p_l495_67f356c5ec_16.get()
                                            _stmt_stack[-1].append(value_1021)
                                            value_1022 = _Cell(value_1021)
                                            _stmt_stack[-1].append(value_1022)
                                            value_1023 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1022)
                                            _stmt_stack[-1].append(value_1023)
                                            local_t2p_l595_702cd2a90c_1023 = _roots.bind(_Cell(value_1023))
                                        try:
                                            value_1025 = "$schema"
                                            value_1026 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1025,))
                                            local_t2p_l596_a29b823e1a_1026 = _roots.bind(_Cell(value_1026))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_1028():
                                            nonlocal local_t2p_l591_f4ccb114d8_968
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_1029 = "http://json-schema.org/draft-07/schema#"
                                                    value_1030 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1029,))
                                                    local_t2p_l597_1c17ea01e4_1030 = value_1030
                                                    _roots.scopes[-1].append(local_t2p_l597_1c17ea01e4_1030)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_1032 = local_t2p_l595_702cd2a90c_1023.get()
                                                    _stmt_stack[-1].append(value_1032)
                                                    value_1033 = _Cell(value_1032)
                                                    _stmt_stack[-1].append(value_1033)
                                                    value_1034 = local_t2p_l596_a29b823e1a_1026.get()
                                                    _stmt_stack[-1].append(value_1034)
                                                    value_1035 = _Cell(value_1034)
                                                    _stmt_stack[-1].append(value_1035)
                                                    value_1036 = local_t2p_l597_1c17ea01e4_1030
                                                    value_1037 = _Cell(value_1036)
                                                    _stmt_stack[-1].append(value_1037)
                                                    value_1038 = _Cell(True)
                                                    _stmt_stack[-1].append(value_1038)
                                                    value_1039 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1033, value_1035, value_1037, value_1038)
                                                value_1040 = local_t2p_l597_1c17ea01e4_1030
                                                value_1041 = value_1040
                                            return value_1041
                                        value_1042 = _roots.keep(value_1028())
                                        value_1043 = value_1042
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
                    value_1044 = local_t2p_l591_f4ccb114d8_968
                    if value_1044:
                        _stmt_stack.append([])
                        try:
                            value_1045 = local_t2p_l491_126243e8fb_3.get()
                            _stmt_stack[-1].append(value_1045)
                            value_1046 = _Cell(value_1045)
                            _stmt_stack[-1].append(value_1046)
                            value_1047 = _Cell("target")
                            _stmt_stack[-1].append(value_1047)
                            value_1048 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1046, value_1047)
                            _stmt_stack[-1].append(value_1048)
                            value_1049 = _Cell(value_1048)
                            _stmt_stack[-1].append(value_1049)
                            value_1050 = "draft-04"
                            value_1051 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1050,))
                            _stmt_stack[-1].append(value_1051)
                            value_1052 = _Cell(value_1051)
                            _stmt_stack[-1].append(value_1052)
                            value_1053 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1049, value_1052)
                            value_1054 = value_1053
                            value_1055 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1054,))
                            _stmt_stack[-1].append(value_1055)
                            value_1056 = _Cell(value_1055)
                            _stmt_stack[-1].append(value_1056)
                            value_1057 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1056)
                            if value_1057:
                                try:
                                    local_t2p_l591_f4ccb114d8_968 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_1058 = local_t2p_l495_67f356c5ec_16.get()
                                            _stmt_stack[-1].append(value_1058)
                                            value_1059 = _Cell(value_1058)
                                            _stmt_stack[-1].append(value_1059)
                                            value_1060 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1059)
                                            _stmt_stack[-1].append(value_1060)
                                            local_t2p_l598_9c43c683aa_1060 = _roots.bind(_Cell(value_1060))
                                        try:
                                            value_1062 = "$schema"
                                            value_1063 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1062,))
                                            local_t2p_l599_5709d435a3_1063 = _roots.bind(_Cell(value_1063))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_1065():
                                            nonlocal local_t2p_l591_f4ccb114d8_968
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_1066 = "http://json-schema.org/draft-04/schema#"
                                                    value_1067 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1066,))
                                                    local_t2p_l600_fe6a3b0fe8_1067 = value_1067
                                                    _roots.scopes[-1].append(local_t2p_l600_fe6a3b0fe8_1067)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_1069 = local_t2p_l598_9c43c683aa_1060.get()
                                                    _stmt_stack[-1].append(value_1069)
                                                    value_1070 = _Cell(value_1069)
                                                    _stmt_stack[-1].append(value_1070)
                                                    value_1071 = local_t2p_l599_5709d435a3_1063.get()
                                                    _stmt_stack[-1].append(value_1071)
                                                    value_1072 = _Cell(value_1071)
                                                    _stmt_stack[-1].append(value_1072)
                                                    value_1073 = local_t2p_l600_fe6a3b0fe8_1067
                                                    value_1074 = _Cell(value_1073)
                                                    _stmt_stack[-1].append(value_1074)
                                                    value_1075 = _Cell(True)
                                                    _stmt_stack[-1].append(value_1075)
                                                    value_1076 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1070, value_1072, value_1074, value_1075)
                                                value_1077 = local_t2p_l600_fe6a3b0fe8_1067
                                                value_1078 = value_1077
                                            return value_1078
                                        value_1079 = _roots.keep(value_1065())
                                        value_1080 = value_1079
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
                    value_1081 = local_t2p_l591_f4ccb114d8_968
                    if value_1081:
                        _stmt_stack.append([])
                        try:
                            value_1082 = local_t2p_l491_126243e8fb_3.get()
                            _stmt_stack[-1].append(value_1082)
                            value_1083 = _Cell(value_1082)
                            _stmt_stack[-1].append(value_1083)
                            value_1084 = _Cell("target")
                            _stmt_stack[-1].append(value_1084)
                            value_1085 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1083, value_1084)
                            _stmt_stack[-1].append(value_1085)
                            value_1086 = _Cell(value_1085)
                            _stmt_stack[-1].append(value_1086)
                            value_1087 = "openapi-3.0"
                            value_1088 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1087,))
                            _stmt_stack[-1].append(value_1088)
                            value_1089 = _Cell(value_1088)
                            _stmt_stack[-1].append(value_1089)
                            value_1090 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1086, value_1089)
                            value_1091 = value_1090
                            value_1092 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1091,))
                            _stmt_stack[-1].append(value_1092)
                            value_1093 = _Cell(value_1092)
                            _stmt_stack[-1].append(value_1093)
                            value_1094 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1093)
                            if value_1094:
                                try:
                                    local_t2p_l591_f4ccb114d8_968 = False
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
                    value_1095 = local_t2p_l591_f4ccb114d8_968
                    if value_1095:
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
                        value_1096 = local_t2p_l491_126243e8fb_3.get()
                        _stmt_stack[-1].append(value_1096)
                        value_1097 = _Cell(value_1096)
                        _stmt_stack[-1].append(value_1097)
                        value_1098 = _Cell("external")
                        _stmt_stack[-1].append(value_1098)
                        value_1099 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1097, value_1098)
                        _stmt_stack[-1].append(value_1099)
                        local_t2p_l601_17bd24895f_1099 = value_1099
                        _roots.scopes[-1].append(local_t2p_l601_17bd24895f_1099)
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
                    value_1101 = local_t2p_l601_17bd24895f_1099
                    value_1102 = value_1101.tag
                    value_1103 = value_1102 == 0
                    value_1104 = value_1103
                    if not value_1103:
                        value_1105 = local_t2p_l601_17bd24895f_1099
                        value_1106 = value_1105.tag
                        value_1107 = value_1106 == 1
                        value_1104 = value_1107
                    if value_1104:
                        value_1109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_1109)
                        value_1108 = value_1109
                    else:
                        value_1110 = local_t2p_l601_17bd24895f_1099
                        value_1111 = _Cell(value_1110)
                        _stmt_stack[-1].append(value_1111)
                        value_1112 = _Cell("uri")
                        _stmt_stack[-1].append(value_1112)
                        value_1113 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1111, value_1112)
                        _stmt_stack[-1].append(value_1113)
                        value_1108 = value_1113
                    value_1114 = _roots.keep(value_1108)
                value_1115 = _Cell(value_1114)
                _stmt_stack[-1].append(value_1115)
                value_1116 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1115)
                if value_1116:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1117 = _Cell("id")
                            _stmt_stack[-1].append(value_1117)
                            value_1118 = _Cell(False)
                            _stmt_stack[-1].append(value_1118)
                            value_1119 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1117, value_1118)
                            _stmt_stack[-1].append(value_1119)
                            local_t2p_l602_35ad8f350d_1119 = _roots.bind(_Cell(value_1119))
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
                            value_1121 = local_t2p_l602_35ad8f350d_1119.get()
                            _stmt_stack[-1].append(value_1121)
                            value_1122 = _Cell(value_1121)
                            _stmt_stack[-1].append(value_1122)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_1123 = local_t2p_l491_126243e8fb_3.get()
                                            _stmt_stack[-1].append(value_1123)
                                            value_1124 = _Cell(value_1123)
                                            _stmt_stack[-1].append(value_1124)
                                            value_1125 = _Cell("external")
                                            _stmt_stack[-1].append(value_1125)
                                            value_1126 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1124, value_1125)
                                            _stmt_stack[-1].append(value_1126)
                                            value_1127 = _Cell(value_1126)
                                            _stmt_stack[-1].append(value_1127)
                                            value_1128 = _Cell("registry")
                                            _stmt_stack[-1].append(value_1128)
                                            value_1129 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1127, value_1128)
                                            _stmt_stack[-1].append(value_1129)
                                            local_t2p_l603_659002e41b_1129 = value_1129
                                            _roots.scopes[-1].append(local_t2p_l603_659002e41b_1129)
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
                                            value_1131 = local_t2p_l603_659002e41b_1129
                                            value_1132 = _Cell(value_1131)
                                            _stmt_stack[-1].append(value_1132)
                                            value_1133 = "get"
                                            value_1134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1133,))
                                            _stmt_stack[-1].append(value_1134)
                                            value_1135 = _Cell(value_1134)
                                            _stmt_stack[-1].append(value_1135)
                                            value_1136 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1132, value_1135)
                                            _stmt_stack[-1].append(value_1136)
                                            local_t2p_l604_5c73495b6a_1136 = value_1136
                                            _roots.scopes[-1].append(local_t2p_l604_5c73495b6a_1136)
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
                                            value_1138 = local_t2p_l603_659002e41b_1129
                                            value_1139 = _Cell(value_1138)
                                            _stmt_stack[-1].append(value_1139)
                                            value_1140 = local_t2p_l604_5c73495b6a_1136
                                            value_1141 = _Cell(value_1140)
                                            _stmt_stack[-1].append(value_1141)
                                            value_1142 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1139, value_1141)
                                            _stmt_stack[-1].append(value_1142)
                                            local_t2p_l605_f3210bc4db_1142 = value_1142
                                            _roots.scopes[-1].append(local_t2p_l605_f3210bc4db_1142)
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
                                        value_1144 = local_t2p_l605_f3210bc4db_1142
                                        value_1145 = _Cell(value_1144)
                                        _stmt_stack[-1].append(value_1145)
                                        value_1146 = local_t2p_l603_659002e41b_1129
                                        value_1147 = _Cell(value_1146)
                                        _stmt_stack[-1].append(value_1147)
                                        value_1148 = local_t2p_l604_5c73495b6a_1136
                                        value_1149 = _Cell(value_1148)
                                        _stmt_stack[-1].append(value_1149)
                                        def value_1150():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_1151 = local_t2p_l492_e3178678e3_4.get()
                                                    value_1152 = _Cell(value_1151)
                                                    value_1153 = _Vector([value_1152], 1)
                                                    local_t2p_l606_548bfca67e_1153 = _roots.bind(_Cell(value_1153))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_1155 = _roots.keep(local_t2p_l606_548bfca67e_1153)
                                                value_1156 = value_1155
                                            return value_1156
                                        value_1157 = _roots.keep(value_1150())
                                        value_1158 = _Cell(value_1157)
                                        _stmt_stack[-1].append(value_1158)
                                        value_1159 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1145, value_1147, value_1149, value_1158)
                                        _stmt_stack[-1].append(value_1159)
                                        value_1160 = value_1159
                                    local_t2p_l607_d1388aeabe_1160 = value_1160
                                    _roots.scopes[-1].append(local_t2p_l607_d1388aeabe_1160)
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
                                value_1162 = local_t2p_l607_d1388aeabe_1160
                                value_1163 = value_1162.tag
                                value_1164 = value_1163 == 0
                                value_1165 = value_1164
                                if not value_1164:
                                    value_1166 = local_t2p_l607_d1388aeabe_1160
                                    value_1167 = value_1166.tag
                                    value_1168 = value_1167 == 1
                                    value_1165 = value_1168
                                if value_1165:
                                    value_1170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_1170)
                                    value_1169 = value_1170
                                else:
                                    value_1171 = local_t2p_l607_d1388aeabe_1160
                                    value_1172 = _Cell(value_1171)
                                    _stmt_stack[-1].append(value_1172)
                                    value_1173 = _Cell("id")
                                    _stmt_stack[-1].append(value_1173)
                                    value_1174 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1172, value_1173)
                                    _stmt_stack[-1].append(value_1174)
                                    value_1169 = value_1174
                                value_1175 = _roots.keep(value_1169)
                            value_1176 = _Cell(value_1175)
                            _stmt_stack[-1].append(value_1176)
                            value_1177 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1122, value_1176)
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
                            value_1178 = local_t2p_l602_35ad8f350d_1119.get()
                            _stmt_stack[-1].append(value_1178)
                            value_1179 = _Cell(value_1178)
                            _stmt_stack[-1].append(value_1179)
                            value_1180 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1179)
                            _stmt_stack[-1].append(value_1180)
                            value_1181 = _Cell(value_1180)
                            _stmt_stack[-1].append(value_1181)
                            value_1182 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1181)
                            value_1183 = not (value_1182)
                            value_1184 = value_1183
                            value_1185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1184,))
                            _stmt_stack[-1].append(value_1185)
                            value_1186 = _Cell(value_1185)
                            _stmt_stack[-1].append(value_1186)
                            value_1187 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1186)
                            if value_1187:
                                _stmt_stack.append([])
                                try:
                                    value_1188 = _Cell("Error")
                                    _stmt_stack[-1].append(value_1188)
                                    value_1189 = _Cell(True)
                                    _stmt_stack[-1].append(value_1189)
                                    value_1190 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1188, value_1189)
                                    _stmt_stack[-1].append(value_1190)
                                    value_1191 = _Cell(value_1190)
                                    _stmt_stack[-1].append(value_1191)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_1192 = "Schema is missing an `id` property"
                                            value_1193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1192,))
                                            value_1194 = _Cell(value_1193)
                                            value_1195 = _Vector([value_1194], 1)
                                            local_t2p_l608_0813a5c274_1195 = _roots.bind(_Cell(value_1195))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_1197 = _roots.keep(local_t2p_l608_0813a5c274_1195)
                                        value_1198 = value_1197
                                    value_1199 = _Cell(value_1198)
                                    _stmt_stack[-1].append(value_1199)
                                    value_1200 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_1191, value_1199)
                                    _stmt_stack[-1].append(value_1200)
                                    raise _Thrown("_exception_e18b50ad06c684", value_1200, True)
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
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1201 = local_t2p_l495_67f356c5ec_16.get()
                                    _stmt_stack[-1].append(value_1201)
                                    value_1202 = _Cell(value_1201)
                                    _stmt_stack[-1].append(value_1202)
                                    value_1203 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1202)
                                    _stmt_stack[-1].append(value_1203)
                                    local_t2p_l609_8eb6f84026_1203 = value_1203
                                    _roots.scopes[-1].append(local_t2p_l609_8eb6f84026_1203)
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
                                    value_1205 = "$id"
                                    value_1206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1205,))
                                    local_t2p_l610_8fcb7e5587_1206 = value_1206
                                    _roots.scopes[-1].append(local_t2p_l610_8fcb7e5587_1206)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_1208():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_1209 = local_t2p_l491_126243e8fb_3.get()
                                                    _stmt_stack[-1].append(value_1209)
                                                    value_1210 = _Cell(value_1209)
                                                    _stmt_stack[-1].append(value_1210)
                                                    value_1211 = _Cell("external")
                                                    _stmt_stack[-1].append(value_1211)
                                                    value_1212 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1210, value_1211)
                                                    _stmt_stack[-1].append(value_1212)
                                                    local_t2p_l611_023b6f0a0f_1212 = value_1212
                                                    _roots.scopes[-1].append(local_t2p_l611_023b6f0a0f_1212)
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
                                                    value_1214 = local_t2p_l611_023b6f0a0f_1212
                                                    value_1215 = _Cell(value_1214)
                                                    _stmt_stack[-1].append(value_1215)
                                                    value_1216 = "uri"
                                                    value_1217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1216,))
                                                    _stmt_stack[-1].append(value_1217)
                                                    value_1218 = _Cell(value_1217)
                                                    _stmt_stack[-1].append(value_1218)
                                                    value_1219 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1215, value_1218)
                                                    _stmt_stack[-1].append(value_1219)
                                                    local_t2p_l612_762577214f_1219 = value_1219
                                                    _roots.scopes[-1].append(local_t2p_l612_762577214f_1219)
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
                                                    value_1221 = local_t2p_l611_023b6f0a0f_1212
                                                    value_1222 = _Cell(value_1221)
                                                    _stmt_stack[-1].append(value_1222)
                                                    value_1223 = local_t2p_l612_762577214f_1219
                                                    value_1224 = _Cell(value_1223)
                                                    _stmt_stack[-1].append(value_1224)
                                                    value_1225 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1222, value_1224)
                                                    _stmt_stack[-1].append(value_1225)
                                                    local_t2p_l613_d8b1291d46_1225 = value_1225
                                                    _roots.scopes[-1].append(local_t2p_l613_d8b1291d46_1225)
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
                                                value_1227 = local_t2p_l613_d8b1291d46_1225
                                                value_1228 = _Cell(value_1227)
                                                _stmt_stack[-1].append(value_1228)
                                                value_1229 = local_t2p_l611_023b6f0a0f_1212
                                                value_1230 = _Cell(value_1229)
                                                _stmt_stack[-1].append(value_1230)
                                                value_1231 = local_t2p_l612_762577214f_1219
                                                value_1232 = _Cell(value_1231)
                                                _stmt_stack[-1].append(value_1232)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1233 = local_t2p_l602_35ad8f350d_1119.get()
                                                        _stmt_stack[-1].append(value_1233)
                                                        value_1234 = _Cell(value_1233)
                                                        _stmt_stack[-1].append(value_1234)
                                                        value_1235 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1234)
                                                        _stmt_stack[-1].append(value_1235)
                                                        value_1236 = _Cell(value_1235)
                                                        _stmt_stack[-1].append(value_1236)
                                                        value_1237 = _roots.keep(_Vector([value_1236], 1))
                                                        local_t2p_l614_a15f3c9119_1237 = _roots.bind(_Cell(value_1237))
                                                    value_1239 = _roots.keep(local_t2p_l614_a15f3c9119_1237)
                                                    value_1240 = value_1239
                                                value_1241 = _Cell(value_1240)
                                                _stmt_stack[-1].append(value_1241)
                                                value_1242 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1228, value_1230, value_1232, value_1241)
                                                _stmt_stack[-1].append(value_1242)
                                                value_1243 = value_1242
                                            return value_1243
                                        value_1244 = _roots.keep(value_1208())
                                        local_t2p_l615_35d3ad9da5_1244 = value_1244
                                        _roots.scopes[-1].append(local_t2p_l615_35d3ad9da5_1244)
                                    _stmt_stack.append([])
                                    try:
                                        value_1246 = local_t2p_l609_8eb6f84026_1203
                                        value_1247 = _Cell(value_1246)
                                        _stmt_stack[-1].append(value_1247)
                                        value_1248 = local_t2p_l610_8fcb7e5587_1206
                                        value_1249 = _Cell(value_1248)
                                        _stmt_stack[-1].append(value_1249)
                                        value_1250 = local_t2p_l615_35d3ad9da5_1244
                                        value_1251 = _Cell(value_1250)
                                        _stmt_stack[-1].append(value_1251)
                                        value_1252 = _Cell(True)
                                        _stmt_stack[-1].append(value_1252)
                                        value_1253 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1247, value_1249, value_1251, value_1252)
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
                                    value_1254 = local_t2p_l615_35d3ad9da5_1244
                                    value_1255 = value_1254
                                value_1256 = _roots.keep(value_1255)
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_1257 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:99")
                _stmt_stack[-1].append(value_1257)
                value_1258 = _Cell("assignProps")
                _stmt_stack[-1].append(value_1258)
                value_1259 = _Cell(1.0)
                _stmt_stack[-1].append(value_1259)
                value_1260 = _Cell("function assignProps(target, ...sources) {\n    for (const source of sources) {\n        for (const key of Reflect.ownKeys(source)) {\n            if (Object.prototype.propertyIsEnumerable.call(source, key)) {\n                assignProp(target, key, source[key]);\n            }\n        }\n    }\n    return target;\n}")
                _stmt_stack[-1].append(value_1260)
                value_1261 = _Cell(True)
                _stmt_stack[-1].append(value_1261)
                value_1262 = _Cell(True)
                _stmt_stack[-1].append(value_1262)
                def value_1263():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1263()
                    return _Function(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b, invoke, clone, state._function_code(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b), (state, ))
                value_1264 = _roots.keep(value_1263())
                value_1265 = _Cell(value_1264)
                _stmt_stack[-1].append(value_1265)
                value_1266 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1257, value_1258, value_1259, value_1260, value_1261, value_1262, value_1265)
                _stmt_stack[-1].append(value_1266)
                value_1267 = _Cell(value_1266)
                _stmt_stack[-1].append(value_1267)
                value_1268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1268)
                value_1269 = _Cell(value_1268)
                _stmt_stack[-1].append(value_1269)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1270 = local_t2p_l495_67f356c5ec_16.get()
                        _stmt_stack[-1].append(value_1270)
                        value_1271 = _Cell(value_1270)
                        _stmt_stack[-1].append(value_1271)
                        value_1272 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1271)
                        _stmt_stack[-1].append(value_1272)
                        value_1273 = _Cell(value_1272)
                        _stmt_stack[-1].append(value_1273)
                        value_1274 = local_t2p_l493_fa8f39ed4f_8
                        value_1275 = _Cell(value_1274)
                        _stmt_stack[-1].append(value_1275)
                        value_1276 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1275)
                        _stmt_stack[-1].append(value_1276)
                        value_1277 = _Cell(value_1276)
                        _stmt_stack[-1].append(value_1277)
                        value_1278 = _Cell("defId")
                        _stmt_stack[-1].append(value_1278)
                        value_1279 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1277, value_1278)
                        _stmt_stack[-1].append(value_1279)
                        value_1280 = _Cell(value_1279)
                        _stmt_stack[-1].append(value_1280)
                        value_1281 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1280)
                        if value_1281:
                            value_1283 = local_t2p_l493_fa8f39ed4f_8
                            value_1284 = _Cell(value_1283)
                            _stmt_stack[-1].append(value_1284)
                            value_1285 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1284)
                            _stmt_stack[-1].append(value_1285)
                            value_1286 = _Cell(value_1285)
                            _stmt_stack[-1].append(value_1286)
                            value_1287 = _Cell("schema")
                            _stmt_stack[-1].append(value_1287)
                            value_1288 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1286, value_1287)
                            _stmt_stack[-1].append(value_1288)
                            value_1282 = value_1288
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1289 = local_t2p_l493_fa8f39ed4f_8
                                    value_1290 = _Cell(value_1289)
                                    _stmt_stack[-1].append(value_1290)
                                    value_1291 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1290)
                                    _stmt_stack[-1].append(value_1291)
                                    value_1292 = _Cell(value_1291)
                                    _stmt_stack[-1].append(value_1292)
                                    value_1293 = _Cell("def")
                                    _stmt_stack[-1].append(value_1293)
                                    value_1294 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1292, value_1293)
                                    _stmt_stack[-1].append(value_1294)
                                    local_t2p_l616_95e6760c10_1294 = value_1294
                                    _roots.scopes[-1].append(local_t2p_l616_95e6760c10_1294)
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
                                value_1296 = local_t2p_l616_95e6760c10_1294
                                value_1297 = value_1296.tag
                                value_1298 = value_1297 == 0
                                value_1299 = value_1298
                                if not value_1298:
                                    value_1300 = local_t2p_l616_95e6760c10_1294
                                    value_1301 = value_1300.tag
                                    value_1302 = value_1301 == 1
                                    value_1299 = value_1302
                                if value_1299:
                                    value_1304 = local_t2p_l493_fa8f39ed4f_8
                                    value_1305 = _Cell(value_1304)
                                    _stmt_stack[-1].append(value_1305)
                                    value_1306 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1305)
                                    _stmt_stack[-1].append(value_1306)
                                    value_1307 = _Cell(value_1306)
                                    _stmt_stack[-1].append(value_1307)
                                    value_1308 = _Cell("schema")
                                    _stmt_stack[-1].append(value_1308)
                                    value_1309 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1307, value_1308)
                                    _stmt_stack[-1].append(value_1309)
                                    value_1303 = value_1309
                                else:
                                    value_1310 = local_t2p_l616_95e6760c10_1294
                                    value_1303 = value_1310
                                value_1311 = _roots.keep(value_1303)
                            value_1282 = value_1311
                        value_1312 = _Cell(value_1282)
                        _stmt_stack[-1].append(value_1312)
                        value_1313 = _roots.keep(_Vector([value_1273, value_1312], 2))
                        local_t2p_l617_d121c3d9aa_1313 = _roots.bind(_Cell(value_1313))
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
                    value_1315 = _roots.keep(local_t2p_l617_d121c3d9aa_1313)
                    value_1316 = value_1315
                value_1317 = _Cell(value_1316)
                _stmt_stack[-1].append(value_1317)
                value_1318 = _Cell("assignProps")
                _stmt_stack[-1].append(value_1318)
                value_1319 = _Cell(True)
                _stmt_stack[-1].append(value_1319)
                value_1320 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1267, value_1269, value_1317, value_1318, value_1319)
                _stmt_stack[-1].append(value_1320)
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
                value_1321 = local_t2p_l496_5b2a6fdfe1_20
                value_1322 = _Cell(value_1321)
                _stmt_stack[-1].append(value_1322)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_1323 = local_t2p_l491_126243e8fb_3.get()
                                _stmt_stack[-1].append(value_1323)
                                value_1324 = _Cell(value_1323)
                                _stmt_stack[-1].append(value_1324)
                                value_1325 = _Cell("metadataRegistry")
                                _stmt_stack[-1].append(value_1325)
                                value_1326 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1324, value_1325)
                                _stmt_stack[-1].append(value_1326)
                                local_t2p_l618_d76d2823e2_1326 = value_1326
                                _roots.scopes[-1].append(local_t2p_l618_d76d2823e2_1326)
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
                                value_1328 = local_t2p_l618_d76d2823e2_1326
                                value_1329 = _Cell(value_1328)
                                _stmt_stack[-1].append(value_1329)
                                value_1330 = "get"
                                value_1331 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1330,))
                                _stmt_stack[-1].append(value_1331)
                                value_1332 = _Cell(value_1331)
                                _stmt_stack[-1].append(value_1332)
                                value_1333 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1329, value_1332)
                                _stmt_stack[-1].append(value_1333)
                                local_t2p_l619_1075a75d17_1333 = value_1333
                                _roots.scopes[-1].append(local_t2p_l619_1075a75d17_1333)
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
                                value_1335 = local_t2p_l618_d76d2823e2_1326
                                value_1336 = _Cell(value_1335)
                                _stmt_stack[-1].append(value_1336)
                                value_1337 = local_t2p_l619_1075a75d17_1333
                                value_1338 = _Cell(value_1337)
                                _stmt_stack[-1].append(value_1338)
                                value_1339 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1336, value_1338)
                                _stmt_stack[-1].append(value_1339)
                                local_t2p_l620_e3a4465859_1339 = value_1339
                                _roots.scopes[-1].append(local_t2p_l620_e3a4465859_1339)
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
                            value_1341 = local_t2p_l620_e3a4465859_1339
                            value_1342 = _Cell(value_1341)
                            _stmt_stack[-1].append(value_1342)
                            value_1343 = local_t2p_l618_d76d2823e2_1326
                            value_1344 = _Cell(value_1343)
                            _stmt_stack[-1].append(value_1344)
                            value_1345 = local_t2p_l619_1075a75d17_1333
                            value_1346 = _Cell(value_1345)
                            _stmt_stack[-1].append(value_1346)
                            with _roots.heap.scope_context:
                                try:
                                    value_1347 = local_t2p_l492_e3178678e3_4.get()
                                    value_1348 = _Cell(value_1347)
                                    value_1349 = _Vector([value_1348], 1)
                                    local_t2p_l621_978a7447ec_1349 = _roots.bind(_Cell(value_1349))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1351 = _roots.keep(local_t2p_l621_978a7447ec_1349)
                                value_1352 = value_1351
                            value_1353 = _Cell(value_1352)
                            _stmt_stack[-1].append(value_1353)
                            value_1354 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1342, value_1344, value_1346, value_1353)
                            _stmt_stack[-1].append(value_1354)
                            value_1355 = value_1354
                        local_t2p_l622_45ac3b43a3_1355 = value_1355
                        _roots.scopes[-1].append(local_t2p_l622_45ac3b43a3_1355)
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
                    value_1357 = local_t2p_l622_45ac3b43a3_1355
                    value_1358 = value_1357.tag
                    value_1359 = value_1358 == 0
                    value_1360 = value_1359
                    if not value_1359:
                        value_1361 = local_t2p_l622_45ac3b43a3_1355
                        value_1362 = value_1361.tag
                        value_1363 = value_1362 == 1
                        value_1360 = value_1363
                    if value_1360:
                        value_1365 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_1365)
                        value_1364 = value_1365
                    else:
                        value_1366 = local_t2p_l622_45ac3b43a3_1355
                        value_1367 = _Cell(value_1366)
                        _stmt_stack[-1].append(value_1367)
                        value_1368 = _Cell("id")
                        _stmt_stack[-1].append(value_1368)
                        value_1369 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1367, value_1368)
                        _stmt_stack[-1].append(value_1369)
                        value_1364 = value_1369
                    value_1370 = _roots.keep(value_1364)
                value_1371 = _Cell(value_1370)
                _stmt_stack[-1].append(value_1371)
                value_1372 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1322, value_1371)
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
                        value_1373 = local_t2p_l496_5b2a6fdfe1_20
                        value_1374 = _Cell(value_1373)
                        _stmt_stack[-1].append(value_1374)
                        value_1375 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1374)
                        _stmt_stack[-1].append(value_1375)
                        value_1376 = _Cell(value_1375)
                        _stmt_stack[-1].append(value_1376)
                        value_1377 = _Cell("undefined")
                        _stmt_stack[-1].append(value_1377)
                        value_1378 = _Cell(True)
                        _stmt_stack[-1].append(value_1378)
                        value_1379 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1377, value_1378)
                        _stmt_stack[-1].append(value_1379)
                        value_1380 = _Cell(value_1379)
                        _stmt_stack[-1].append(value_1380)
                        value_1381 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1376, value_1380)
                        value_1382 = not (value_1381)
                        value_1383 = value_1382
                        value_1384 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1383,))
                        _stmt_stack[-1].append(value_1384)
                        local_t2p_l623_9ee99d117b_1384 = value_1384
                        _roots.scopes[-1].append(local_t2p_l623_9ee99d117b_1384)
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
                    value_1386 = local_t2p_l623_9ee99d117b_1384
                    value_1387 = _Cell(value_1386)
                    _stmt_stack[-1].append(value_1387)
                    value_1388 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1387)
                    if value_1388:
                        value_1390 = local_t2p_l495_67f356c5ec_16.get()
                        _stmt_stack[-1].append(value_1390)
                        value_1391 = _Cell(value_1390)
                        _stmt_stack[-1].append(value_1391)
                        value_1392 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1391)
                        _stmt_stack[-1].append(value_1392)
                        value_1393 = _Cell(value_1392)
                        _stmt_stack[-1].append(value_1393)
                        value_1394 = _Cell("id")
                        _stmt_stack[-1].append(value_1394)
                        value_1395 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1393, value_1394)
                        _stmt_stack[-1].append(value_1395)
                        value_1396 = _Cell(value_1395)
                        _stmt_stack[-1].append(value_1396)
                        value_1397 = local_t2p_l496_5b2a6fdfe1_20
                        value_1398 = _Cell(value_1397)
                        _stmt_stack[-1].append(value_1398)
                        value_1399 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1398)
                        _stmt_stack[-1].append(value_1399)
                        value_1400 = _Cell(value_1399)
                        _stmt_stack[-1].append(value_1400)
                        value_1401 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1396, value_1400)
                        value_1402 = value_1401
                        value_1403 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1402,))
                        _stmt_stack[-1].append(value_1403)
                        value_1389 = value_1403
                    else:
                        value_1404 = local_t2p_l623_9ee99d117b_1384
                        value_1389 = value_1404
                    value_1405 = _roots.keep(value_1389)
                value_1406 = _Cell(value_1405)
                _stmt_stack[-1].append(value_1406)
                value_1407 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1406)
                if value_1407:
                    _stmt_stack.append([])
                    try:
                        value_1408 = local_t2p_l495_67f356c5ec_16.get()
                        _stmt_stack[-1].append(value_1408)
                        value_1409 = _Cell(value_1408)
                        _stmt_stack[-1].append(value_1409)
                        value_1410 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1409)
                        _stmt_stack[-1].append(value_1410)
                        value_1411 = _Cell(value_1410)
                        _stmt_stack[-1].append(value_1411)
                        value_1412 = "id"
                        value_1413 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1412,))
                        _stmt_stack[-1].append(value_1413)
                        value_1414 = _Cell(value_1413)
                        _stmt_stack[-1].append(value_1414)
                        value_1415 = _Cell(True)
                        _stmt_stack[-1].append(value_1415)
                        value_1416 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_1411, value_1414, value_1415)
                        value_1417 = value_1416
                        value_1418 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1417,))
                        _stmt_stack[-1].append(value_1418)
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
                value_1419 = local_t2p_l497_ae6655a79d_24.get()
                _stmt_stack[-1].append(value_1419)
                value_1420 = _Cell(value_1419)
                _stmt_stack[-1].append(value_1420)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_1421 = local_t2p_l491_126243e8fb_3.get()
                                _stmt_stack[-1].append(value_1421)
                                value_1422 = _Cell(value_1421)
                                _stmt_stack[-1].append(value_1422)
                                value_1423 = _Cell("external")
                                _stmt_stack[-1].append(value_1423)
                                value_1424 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1422, value_1423)
                                _stmt_stack[-1].append(value_1424)
                                local_t2p_l624_a8286437f2_1424 = value_1424
                                _roots.scopes[-1].append(local_t2p_l624_a8286437f2_1424)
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
                            value_1426 = local_t2p_l624_a8286437f2_1424
                            value_1427 = value_1426.tag
                            value_1428 = value_1427 == 0
                            value_1429 = value_1428
                            if not value_1428:
                                value_1430 = local_t2p_l624_a8286437f2_1424
                                value_1431 = value_1430.tag
                                value_1432 = value_1431 == 1
                                value_1429 = value_1432
                            if value_1429:
                                value_1434 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_1434)
                                value_1433 = value_1434
                            else:
                                value_1435 = local_t2p_l624_a8286437f2_1424
                                value_1436 = _Cell(value_1435)
                                _stmt_stack[-1].append(value_1436)
                                value_1437 = _Cell("defs")
                                _stmt_stack[-1].append(value_1437)
                                value_1438 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1436, value_1437)
                                _stmt_stack[-1].append(value_1438)
                                value_1433 = value_1438
                            value_1439 = _roots.keep(value_1433)
                        local_t2p_l625_0c37b66775_1439 = value_1439
                        _roots.scopes[-1].append(local_t2p_l625_0c37b66775_1439)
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
                    value_1441 = local_t2p_l625_0c37b66775_1439
                    value_1442 = value_1441.tag
                    value_1443 = value_1442 == 0
                    value_1444 = value_1443
                    if not value_1443:
                        value_1445 = local_t2p_l625_0c37b66775_1439
                        value_1446 = value_1445.tag
                        value_1447 = value_1446 == 1
                        value_1444 = value_1447
                    if value_1444:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_1449 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_1449)
                                local_t2p_l626_61cc1c48af_1449 = value_1449
                                _roots.scopes[-1].append(local_t2p_l626_61cc1c48af_1449)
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
                            value_1451 = local_t2p_l626_61cc1c48af_1449
                            value_1452 = value_1451
                        value_1448 = value_1452
                    else:
                        value_1453 = local_t2p_l625_0c37b66775_1439
                        value_1448 = value_1453
                    value_1454 = _roots.keep(value_1448)
                value_1455 = _Cell(value_1454)
                _stmt_stack[-1].append(value_1455)
                value_1456 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1420, value_1455)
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
                        value_1457 = local_t2p_l491_126243e8fb_3.get()
                        _stmt_stack[-1].append(value_1457)
                        value_1458 = _Cell(value_1457)
                        _stmt_stack[-1].append(value_1458)
                        value_1459 = _Cell("external")
                        _stmt_stack[-1].append(value_1459)
                        value_1460 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1458, value_1459)
                        _stmt_stack[-1].append(value_1460)
                        value_1461 = _Cell(value_1460)
                        _stmt_stack[-1].append(value_1461)
                        value_1462 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1461)
                        value_1463 = not (value_1462)
                        value_1464 = value_1463
                        value_1465 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1464,))
                        _stmt_stack[-1].append(value_1465)
                        local_t2p_l627_ec02110cf1_1465 = value_1465
                        _roots.scopes[-1].append(local_t2p_l627_ec02110cf1_1465)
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
                    value_1467 = local_t2p_l627_ec02110cf1_1465
                    value_1468 = _Cell(value_1467)
                    _stmt_stack[-1].append(value_1468)
                    value_1469 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1468)
                    if value_1469:
                        value_1471 = local_t2p_l627_ec02110cf1_1465
                        value_1470 = value_1471
                    else:
                        value_1472 = local_t2p_l491_126243e8fb_3.get()
                        _stmt_stack[-1].append(value_1472)
                        value_1473 = _Cell(value_1472)
                        _stmt_stack[-1].append(value_1473)
                        value_1474 = _Cell("sharedEmitDoneFor")
                        _stmt_stack[-1].append(value_1474)
                        value_1475 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1473, value_1474)
                        _stmt_stack[-1].append(value_1475)
                        value_1476 = _Cell(value_1475)
                        _stmt_stack[-1].append(value_1476)
                        value_1477 = local_t2p_l491_126243e8fb_3.get()
                        _stmt_stack[-1].append(value_1477)
                        value_1478 = _Cell(value_1477)
                        _stmt_stack[-1].append(value_1478)
                        value_1479 = _Cell("external")
                        _stmt_stack[-1].append(value_1479)
                        value_1480 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1478, value_1479)
                        _stmt_stack[-1].append(value_1480)
                        value_1481 = _Cell(value_1480)
                        _stmt_stack[-1].append(value_1481)
                        value_1482 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1476, value_1481)
                        value_1483 = not (value_1482)
                        value_1484 = value_1483
                        value_1485 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1484,))
                        _stmt_stack[-1].append(value_1485)
                        value_1470 = value_1485
                    value_1486 = _roots.keep(value_1470)
                value_1487 = _Cell(value_1486)
                _stmt_stack[-1].append(value_1487)
                value_1488 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1487)
                if value_1488:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_1489 = local_t2p_l491_126243e8fb_3.get()
                                        _stmt_stack[-1].append(value_1489)
                                        value_1490 = _Cell(value_1489)
                                        _stmt_stack[-1].append(value_1490)
                                        value_1491 = _Cell("seen")
                                        _stmt_stack[-1].append(value_1491)
                                        value_1492 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1490, value_1491)
                                        _stmt_stack[-1].append(value_1492)
                                        local_t2p_l628_7e537a3793_1492 = value_1492
                                        _roots.scopes[-1].append(local_t2p_l628_7e537a3793_1492)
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
                                        value_1494 = local_t2p_l628_7e537a3793_1492
                                        value_1495 = _Cell(value_1494)
                                        _stmt_stack[-1].append(value_1495)
                                        value_1496 = "entries"
                                        value_1497 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1496,))
                                        _stmt_stack[-1].append(value_1497)
                                        value_1498 = _Cell(value_1497)
                                        _stmt_stack[-1].append(value_1498)
                                        value_1499 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1495, value_1498)
                                        _stmt_stack[-1].append(value_1499)
                                        local_t2p_l629_84820646ce_1499 = value_1499
                                        _roots.scopes[-1].append(local_t2p_l629_84820646ce_1499)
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
                                        value_1501 = local_t2p_l628_7e537a3793_1492
                                        value_1502 = _Cell(value_1501)
                                        _stmt_stack[-1].append(value_1502)
                                        value_1503 = local_t2p_l629_84820646ce_1499
                                        value_1504 = _Cell(value_1503)
                                        _stmt_stack[-1].append(value_1504)
                                        value_1505 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1502, value_1504)
                                        _stmt_stack[-1].append(value_1505)
                                        local_t2p_l630_3cf3c6f06c_1505 = value_1505
                                        _roots.scopes[-1].append(local_t2p_l630_3cf3c6f06c_1505)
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
                                    value_1507 = local_t2p_l630_3cf3c6f06c_1505
                                    value_1508 = _Cell(value_1507)
                                    _stmt_stack[-1].append(value_1508)
                                    value_1509 = local_t2p_l628_7e537a3793_1492
                                    value_1510 = _Cell(value_1509)
                                    _stmt_stack[-1].append(value_1510)
                                    value_1511 = local_t2p_l629_84820646ce_1499
                                    value_1512 = _Cell(value_1511)
                                    _stmt_stack[-1].append(value_1512)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_1513 = _Vector([], 0)
                                            local_t2p_l631_a651988f89_1513 = _roots.bind(_Cell(value_1513))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_1515 = _roots.keep(local_t2p_l631_a651988f89_1513)
                                        value_1516 = value_1515
                                    value_1517 = _Cell(value_1516)
                                    _stmt_stack[-1].append(value_1517)
                                    value_1518 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1508, value_1510, value_1512, value_1517)
                                    _stmt_stack[-1].append(value_1518)
                                    value_1519 = value_1518
                                value_1520 = _Cell(value_1519)
                                _stmt_stack[-1].append(value_1520)
                                value_1521 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_1520)
                                _stmt_stack[-1].append(value_1521)
                                local_t2p_l632_8be0073996_1521 = _roots.bind(_Cell(value_1521))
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
                                value_1523 = local_t2p_l632_8be0073996_1521.get()
                                _stmt_stack[-1].append(value_1523)
                                value_1524 = _Cell(value_1523)
                                _stmt_stack[-1].append(value_1524)
                                value_1525 = _Cell(0.0)
                                _stmt_stack[-1].append(value_1525)
                                value_1526 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_1524, value_1525)
                                local_t2p_l633_e0a42c7c9f_1526 = value_1526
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
                                value_1528 = None
                                try:
                                    try:
                                        def value_1530():
                                            nonlocal local_t2p_l633_e0a42c7c9f_1526
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_1531 = local_t2p_l633_e0a42c7c9f_1526
                                                        value_1532 = value_1531 >= 0.0
                                                        value_1533 = value_1532
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_1533:
                                                        break
                                                    try:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1534 = local_t2p_l632_8be0073996_1521.get()
                                                                _stmt_stack[-1].append(value_1534)
                                                                value_1535 = _Cell(value_1534)
                                                                _stmt_stack[-1].append(value_1535)
                                                                value_1536 = local_t2p_l633_e0a42c7c9f_1526
                                                                value_1537 = _Cell(value_1536)
                                                                _stmt_stack[-1].append(value_1537)
                                                                value_1538 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_1535, value_1537)
                                                                _stmt_stack[-1].append(value_1538)
                                                                local_t2p_l634_a026369f9e_1538 = value_1538
                                                                _roots.scopes[-1].append(local_t2p_l634_a026369f9e_1538)
                                                            with _roots.heap.statement_context:
                                                                value_1540 = _Cell("seen")
                                                                _stmt_stack[-1].append(value_1540)
                                                                value_1541 = _Cell(False)
                                                                _stmt_stack[-1].append(value_1541)
                                                                value_1542 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1540, value_1541)
                                                                _stmt_stack[-1].append(value_1542)
                                                                local_t2p_l635_82f0ee5a18_1542 = value_1542
                                                                _roots.scopes[-1].append(local_t2p_l635_82f0ee5a18_1542)
                                                            with _roots.heap.statement_context:
                                                                value_1544 = local_t2p_l635_82f0ee5a18_1542
                                                                value_1545 = _Cell(value_1544)
                                                                _stmt_stack[-1].append(value_1545)
                                                                value_1546 = local_t2p_l634_a026369f9e_1538
                                                                value_1547 = _Cell(value_1546)
                                                                _stmt_stack[-1].append(value_1547)
                                                                value_1548 = 1.0
                                                                value_1549 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1548,))
                                                                _stmt_stack[-1].append(value_1549)
                                                                value_1550 = _Cell(value_1549)
                                                                _stmt_stack[-1].append(value_1550)
                                                                value_1551 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1547, value_1550)
                                                                _stmt_stack[-1].append(value_1551)
                                                                value_1552 = _Cell(value_1551)
                                                                _stmt_stack[-1].append(value_1552)
                                                                value_1553 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1545, value_1552)
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_1554 = local_t2p_l635_82f0ee5a18_1542
                                                                        value_1555 = _Cell(value_1554)
                                                                        _stmt_stack[-1].append(value_1555)
                                                                        value_1556 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1555)
                                                                        _stmt_stack[-1].append(value_1556)
                                                                        value_1557 = _Cell(value_1556)
                                                                        _stmt_stack[-1].append(value_1557)
                                                                        value_1558 = _Cell("def")
                                                                        _stmt_stack[-1].append(value_1558)
                                                                        value_1559 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1557, value_1558)
                                                                        _stmt_stack[-1].append(value_1559)
                                                                        local_t2p_l636_6650c94c34_1559 = value_1559
                                                                        _roots.scopes[-1].append(local_t2p_l636_6650c94c34_1559)
                                                                    value_1561 = local_t2p_l636_6650c94c34_1559
                                                                    value_1562 = _Cell(value_1561)
                                                                    _stmt_stack[-1].append(value_1562)
                                                                    value_1563 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1562)
                                                                    if value_1563:
                                                                        value_1565 = local_t2p_l635_82f0ee5a18_1542
                                                                        value_1566 = _Cell(value_1565)
                                                                        _stmt_stack[-1].append(value_1566)
                                                                        value_1567 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1566)
                                                                        _stmt_stack[-1].append(value_1567)
                                                                        value_1568 = _Cell(value_1567)
                                                                        _stmt_stack[-1].append(value_1568)
                                                                        value_1569 = _Cell("defId")
                                                                        _stmt_stack[-1].append(value_1569)
                                                                        value_1570 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1568, value_1569)
                                                                        _stmt_stack[-1].append(value_1570)
                                                                        value_1564 = value_1570
                                                                    else:
                                                                        value_1571 = local_t2p_l636_6650c94c34_1559
                                                                        value_1564 = value_1571
                                                                    value_1572 = _roots.keep(value_1564)
                                                                value_1573 = _Cell(value_1572)
                                                                _stmt_stack[-1].append(value_1573)
                                                                value_1574 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1573)
                                                                if value_1574:
                                                                    with _roots.heap.statement_context:
                                                                        value_1575 = local_t2p_l635_82f0ee5a18_1542
                                                                        value_1576 = _Cell(value_1575)
                                                                        _stmt_stack[-1].append(value_1576)
                                                                        value_1577 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1576)
                                                                        _stmt_stack[-1].append(value_1577)
                                                                        value_1578 = _Cell(value_1577)
                                                                        _stmt_stack[-1].append(value_1578)
                                                                        value_1579 = _Cell("def")
                                                                        _stmt_stack[-1].append(value_1579)
                                                                        value_1580 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1578, value_1579)
                                                                        _stmt_stack[-1].append(value_1580)
                                                                        value_1581 = _Cell(value_1580)
                                                                        _stmt_stack[-1].append(value_1581)
                                                                        value_1582 = _Cell("id")
                                                                        _stmt_stack[-1].append(value_1582)
                                                                        value_1583 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1581, value_1582)
                                                                        _stmt_stack[-1].append(value_1583)
                                                                        value_1584 = _Cell(value_1583)
                                                                        _stmt_stack[-1].append(value_1584)
                                                                        value_1585 = local_t2p_l635_82f0ee5a18_1542
                                                                        value_1586 = _Cell(value_1585)
                                                                        _stmt_stack[-1].append(value_1586)
                                                                        value_1587 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1586)
                                                                        _stmt_stack[-1].append(value_1587)
                                                                        value_1588 = _Cell(value_1587)
                                                                        _stmt_stack[-1].append(value_1588)
                                                                        value_1589 = _Cell("defId")
                                                                        _stmt_stack[-1].append(value_1589)
                                                                        value_1590 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1588, value_1589)
                                                                        _stmt_stack[-1].append(value_1590)
                                                                        value_1591 = _Cell(value_1590)
                                                                        _stmt_stack[-1].append(value_1591)
                                                                        value_1592 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1584, value_1591)
                                                                        value_1593 = value_1592
                                                                        value_1594 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1593,))
                                                                        _stmt_stack[-1].append(value_1594)
                                                                        value_1595 = _Cell(value_1594)
                                                                        _stmt_stack[-1].append(value_1595)
                                                                        value_1596 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1595)
                                                                        if value_1596:
                                                                            with _roots.heap.statement_context:
                                                                                value_1597 = local_t2p_l635_82f0ee5a18_1542
                                                                                value_1598 = _Cell(value_1597)
                                                                                _stmt_stack[-1].append(value_1598)
                                                                                value_1599 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1598)
                                                                                _stmt_stack[-1].append(value_1599)
                                                                                value_1600 = _Cell(value_1599)
                                                                                _stmt_stack[-1].append(value_1600)
                                                                                value_1601 = _Cell("def")
                                                                                _stmt_stack[-1].append(value_1601)
                                                                                value_1602 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1600, value_1601)
                                                                                _stmt_stack[-1].append(value_1602)
                                                                                value_1603 = _Cell(value_1602)
                                                                                _stmt_stack[-1].append(value_1603)
                                                                                value_1604 = "id"
                                                                                value_1605 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1604,))
                                                                                _stmt_stack[-1].append(value_1605)
                                                                                value_1606 = _Cell(value_1605)
                                                                                _stmt_stack[-1].append(value_1606)
                                                                                value_1607 = _Cell(True)
                                                                                _stmt_stack[-1].append(value_1607)
                                                                                value_1608 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_1603, value_1606, value_1607)
                                                                                value_1609 = value_1608
                                                                                value_1610 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1609,))
                                                                                _stmt_stack[-1].append(value_1610)
                                                                        else:
                                                                            pass
                                                                    with _roots.heap.statement_context:
                                                                        value_1611 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                        _stmt_stack[-1].append(value_1611)
                                                                        value_1612 = _Cell(value_1611)
                                                                        _stmt_stack[-1].append(value_1612)
                                                                        value_1613 = _Cell("assignProp")
                                                                        _stmt_stack[-1].append(value_1613)
                                                                        value_1614 = _Cell("assignProp")
                                                                        _stmt_stack[-1].append(value_1614)
                                                                        value_1615 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_1612, value_1613, value_1614)
                                                                        _stmt_stack[-1].append(value_1615)
                                                                        value_1616 = _Cell(value_1615)
                                                                        _stmt_stack[-1].append(value_1616)
                                                                        value_1617 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                        _stmt_stack[-1].append(value_1617)
                                                                        value_1618 = _Cell(value_1617)
                                                                        _stmt_stack[-1].append(value_1618)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_1619 = local_t2p_l497_ae6655a79d_24.get()
                                                                                _stmt_stack[-1].append(value_1619)
                                                                                value_1620 = _Cell(value_1619)
                                                                                _stmt_stack[-1].append(value_1620)
                                                                                value_1621 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1620)
                                                                                _stmt_stack[-1].append(value_1621)
                                                                                value_1622 = _Cell(value_1621)
                                                                                _stmt_stack[-1].append(value_1622)
                                                                                value_1623 = local_t2p_l635_82f0ee5a18_1542
                                                                                value_1624 = _Cell(value_1623)
                                                                                _stmt_stack[-1].append(value_1624)
                                                                                value_1625 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1624)
                                                                                _stmt_stack[-1].append(value_1625)
                                                                                value_1626 = _Cell(value_1625)
                                                                                _stmt_stack[-1].append(value_1626)
                                                                                value_1627 = _Cell("defId")
                                                                                _stmt_stack[-1].append(value_1627)
                                                                                value_1628 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1626, value_1627)
                                                                                _stmt_stack[-1].append(value_1628)
                                                                                value_1629 = _Cell(value_1628)
                                                                                _stmt_stack[-1].append(value_1629)
                                                                                value_1630 = local_t2p_l635_82f0ee5a18_1542
                                                                                value_1631 = _Cell(value_1630)
                                                                                _stmt_stack[-1].append(value_1631)
                                                                                value_1632 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1631)
                                                                                _stmt_stack[-1].append(value_1632)
                                                                                value_1633 = _Cell(value_1632)
                                                                                _stmt_stack[-1].append(value_1633)
                                                                                value_1634 = _Cell("def")
                                                                                _stmt_stack[-1].append(value_1634)
                                                                                value_1635 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1633, value_1634)
                                                                                _stmt_stack[-1].append(value_1635)
                                                                                value_1636 = _Cell(value_1635)
                                                                                _stmt_stack[-1].append(value_1636)
                                                                                value_1637 = _roots.keep(_Vector([value_1622, value_1629, value_1636], 3))
                                                                                local_t2p_l637_47b830c661_1637 = _roots.bind(_Cell(value_1637))
                                                                            value_1639 = _roots.keep(local_t2p_l637_47b830c661_1637)
                                                                            value_1640 = value_1639
                                                                        value_1641 = _Cell(value_1640)
                                                                        _stmt_stack[-1].append(value_1641)
                                                                        value_1642 = _Cell("assignProp")
                                                                        _stmt_stack[-1].append(value_1642)
                                                                        value_1643 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_1643)
                                                                        value_1644 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1616, value_1618, value_1641, value_1642, value_1643)
                                                                        _stmt_stack[-1].append(value_1644)
                                                                else:
                                                                    pass
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_1645 = local_t2p_l632_8be0073996_1521.get()
                                                            _stmt_stack[-1].append(value_1645)
                                                            value_1646 = _Cell(value_1645)
                                                            _stmt_stack[-1].append(value_1646)
                                                            value_1647 = local_t2p_l633_e0a42c7c9f_1526
                                                            value_1648 = value_1647 + 1.0
                                                            value_1649 = _Cell(value_1648)
                                                            _stmt_stack[-1].append(value_1649)
                                                            value_1650 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_1646, value_1649)
                                                            local_t2p_l633_e0a42c7c9f_1526 = value_1650
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_1530()
                                    except _Thrown as value_1529:
                                        if value_1529.type_key == "_exception_e18b50ad06c684":
                                            with _roots.heap.scope_context:
                                                local_t2p_l638_6444e06f1d_1650 = _roots.bind(_Cell(value_1529.value))
                                                with _roots.heap.statement_context:
                                                    value_1652 = None
                                                    try:
                                                        try:
                                                            def value_1654():
                                                                nonlocal local_t2p_l633_e0a42c7c9f_1526
                                                                with _roots.heap.statement_context:
                                                                    value_1655 = local_t2p_l632_8be0073996_1521.get()
                                                                    _stmt_stack[-1].append(value_1655)
                                                                    value_1656 = _Cell(value_1655)
                                                                    _stmt_stack[-1].append(value_1656)
                                                                    value_1657 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_1656)
                                                            value_1654()
                                                        except _Thrown as value_1653:
                                                            if value_1653.type_key == "_exception_e18b50ad06c684":
                                                                with _roots.heap.scope_context:
                                                                    local_t2p_l639_d53044111a_1657 = _roots.bind(_Cell(value_1653.value))
                                                            else:
                                                                raise
                                                    except BaseException as value_1653:
                                                        value_1652 = value_1653
                                                    if not isinstance(value_1652, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_1652):
                                                                pass
                                                        except BaseException as value_1653:
                                                            value_1652 = value_1653
                                                    if value_1652 is not None:
                                                        raise value_1652
                                                _stmt_stack.append([])
                                                try:
                                                    value_1659 = local_t2p_l638_6444e06f1d_1650.get()
                                                    _stmt_stack[-1].append(value_1659)
                                                    raise _Thrown("_exception_e18b50ad06c684", value_1659, True)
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
                                except BaseException as value_1529:
                                    value_1528 = value_1529
                                if not isinstance(value_1528, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_1528):
                                            def value_1660():
                                                nonlocal local_t2p_l633_e0a42c7c9f_1526
                                                _stmt_stack.append([])
                                                try:
                                                    value_1661 = local_t2p_l632_8be0073996_1521.get()
                                                    _stmt_stack[-1].append(value_1661)
                                                    value_1662 = _Cell(value_1661)
                                                    _stmt_stack[-1].append(value_1662)
                                                    value_1663 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_1662)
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
                                            value_1660()
                                    except BaseException as value_1529:
                                        value_1528 = value_1529
                                if value_1528 is not None:
                                    raise value_1528
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_1664 = local_t2p_l491_126243e8fb_3.get()
                _stmt_stack[-1].append(value_1664)
                value_1665 = _Cell(value_1664)
                _stmt_stack[-1].append(value_1665)
                value_1666 = _Cell("external")
                _stmt_stack[-1].append(value_1666)
                value_1667 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1665, value_1666)
                _stmt_stack[-1].append(value_1667)
                value_1668 = _Cell(value_1667)
                _stmt_stack[-1].append(value_1668)
                value_1669 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1668)
                if value_1669:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_1670 = local_t2p_l491_126243e8fb_3.get()
                                local_t2p_l640_85f8367caa_1670 = value_1670
                                _roots.scopes[-1].append(local_t2p_l640_85f8367caa_1670)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_1672 = "sharedEmitDoneFor"
                                value_1673 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1672,))
                                local_t2p_l641_85da2fe7a1_1673 = value_1673
                                _roots.scopes[-1].append(local_t2p_l641_85da2fe7a1_1673)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1675 = local_t2p_l491_126243e8fb_3.get()
                                    _stmt_stack[-1].append(value_1675)
                                    value_1676 = _Cell(value_1675)
                                    _stmt_stack[-1].append(value_1676)
                                    value_1677 = _Cell("external")
                                    _stmt_stack[-1].append(value_1677)
                                    value_1678 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1676, value_1677)
                                    _stmt_stack[-1].append(value_1678)
                                    local_t2p_l642_998f1173c8_1678 = value_1678
                                    _roots.scopes[-1].append(local_t2p_l642_998f1173c8_1678)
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
                                    value_1680 = local_t2p_l640_85f8367caa_1670
                                    value_1681 = _Cell(value_1680)
                                    _stmt_stack[-1].append(value_1681)
                                    value_1682 = local_t2p_l641_85da2fe7a1_1673
                                    value_1683 = _Cell(value_1682)
                                    _stmt_stack[-1].append(value_1683)
                                    value_1684 = local_t2p_l642_998f1173c8_1678
                                    value_1685 = _Cell(value_1684)
                                    _stmt_stack[-1].append(value_1685)
                                    value_1686 = _Cell(True)
                                    _stmt_stack[-1].append(value_1686)
                                    value_1687 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1681, value_1683, value_1685, value_1686)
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
                                value_1688 = local_t2p_l642_998f1173c8_1678
                                value_1689 = value_1688
                            value_1690 = _roots.keep(value_1689)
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
            with _roots.heap.statement_context:
                value_1691 = local_t2p_l491_126243e8fb_3.get()
                _stmt_stack[-1].append(value_1691)
                value_1692 = _Cell(value_1691)
                _stmt_stack[-1].append(value_1692)
                value_1693 = _Cell("external")
                _stmt_stack[-1].append(value_1693)
                value_1694 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1692, value_1693)
                _stmt_stack[-1].append(value_1694)
                value_1695 = _Cell(value_1694)
                _stmt_stack[-1].append(value_1695)
                value_1696 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1695)
                if value_1696:
                    pass
                else:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_1697 = _Cell("Object")
                                _stmt_stack[-1].append(value_1697)
                                value_1698 = _Cell(True)
                                _stmt_stack[-1].append(value_1698)
                                value_1699 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1697, value_1698)
                                _stmt_stack[-1].append(value_1699)
                                local_t2p_l643_9b82357b6d_1699 = value_1699
                                _roots.scopes[-1].append(local_t2p_l643_9b82357b6d_1699)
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
                                value_1701 = local_t2p_l643_9b82357b6d_1699
                                value_1702 = _Cell(value_1701)
                                _stmt_stack[-1].append(value_1702)
                                value_1703 = "keys"
                                value_1704 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1703,))
                                _stmt_stack[-1].append(value_1704)
                                value_1705 = _Cell(value_1704)
                                _stmt_stack[-1].append(value_1705)
                                value_1706 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1702, value_1705)
                                _stmt_stack[-1].append(value_1706)
                                local_t2p_l644_1fb6468999_1706 = value_1706
                                _roots.scopes[-1].append(local_t2p_l644_1fb6468999_1706)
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
                                value_1708 = local_t2p_l643_9b82357b6d_1699
                                value_1709 = _Cell(value_1708)
                                _stmt_stack[-1].append(value_1709)
                                value_1710 = local_t2p_l644_1fb6468999_1706
                                value_1711 = _Cell(value_1710)
                                _stmt_stack[-1].append(value_1711)
                                value_1712 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1709, value_1711)
                                _stmt_stack[-1].append(value_1712)
                                local_t2p_l645_e74e9d1d11_1712 = value_1712
                                _roots.scopes[-1].append(local_t2p_l645_e74e9d1d11_1712)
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
                            value_1714 = local_t2p_l645_e74e9d1d11_1712
                            value_1715 = _Cell(value_1714)
                            _stmt_stack[-1].append(value_1715)
                            value_1716 = local_t2p_l643_9b82357b6d_1699
                            value_1717 = _Cell(value_1716)
                            _stmt_stack[-1].append(value_1717)
                            value_1718 = local_t2p_l644_1fb6468999_1706
                            value_1719 = _Cell(value_1718)
                            _stmt_stack[-1].append(value_1719)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1720 = local_t2p_l497_ae6655a79d_24.get()
                                    _stmt_stack[-1].append(value_1720)
                                    value_1721 = _Cell(value_1720)
                                    _stmt_stack[-1].append(value_1721)
                                    value_1722 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1721)
                                    _stmt_stack[-1].append(value_1722)
                                    value_1723 = _Cell(value_1722)
                                    _stmt_stack[-1].append(value_1723)
                                    value_1724 = _roots.keep(_Vector([value_1723], 1))
                                    local_t2p_l646_9f9576e58c_1724 = _roots.bind(_Cell(value_1724))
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
                                value_1726 = _roots.keep(local_t2p_l646_9f9576e58c_1724)
                                value_1727 = value_1726
                            value_1728 = _Cell(value_1727)
                            _stmt_stack[-1].append(value_1728)
                            value_1729 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1715, value_1717, value_1719, value_1728)
                            _stmt_stack[-1].append(value_1729)
                            value_1730 = value_1729
                        value_1731 = _Cell(value_1730)
                        _stmt_stack[-1].append(value_1731)
                        value_1732 = _Cell("length")
                        _stmt_stack[-1].append(value_1732)
                        value_1733 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1731, value_1732)
                        _stmt_stack[-1].append(value_1733)
                        value_1734 = _Cell(value_1733)
                        _stmt_stack[-1].append(value_1734)
                        value_1735 = 0.0
                        value_1736 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1735,))
                        _stmt_stack[-1].append(value_1736)
                        value_1737 = _Cell(value_1736)
                        _stmt_stack[-1].append(value_1737)
                        value_1738 = _Cell("Gt")
                        _stmt_stack[-1].append(value_1738)
                        value_1739 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_1734, value_1737, value_1738)
                        value_1740 = value_1739
                        value_1741 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1740,))
                        _stmt_stack[-1].append(value_1741)
                        value_1742 = _Cell(value_1741)
                        _stmt_stack[-1].append(value_1742)
                        value_1743 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1742)
                        if value_1743:
                            with _roots.heap.statement_context:
                                value_1744 = local_t2p_l491_126243e8fb_3.get()
                                _stmt_stack[-1].append(value_1744)
                                value_1745 = _Cell(value_1744)
                                _stmt_stack[-1].append(value_1745)
                                value_1746 = _Cell("target")
                                _stmt_stack[-1].append(value_1746)
                                value_1747 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1745, value_1746)
                                _stmt_stack[-1].append(value_1747)
                                value_1748 = _Cell(value_1747)
                                _stmt_stack[-1].append(value_1748)
                                value_1749 = "draft-2020-12"
                                value_1750 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1749,))
                                _stmt_stack[-1].append(value_1750)
                                value_1751 = _Cell(value_1750)
                                _stmt_stack[-1].append(value_1751)
                                value_1752 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1748, value_1751)
                                value_1753 = value_1752
                                value_1754 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1753,))
                                _stmt_stack[-1].append(value_1754)
                                value_1755 = _Cell(value_1754)
                                _stmt_stack[-1].append(value_1755)
                                value_1756 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1755)
                                if value_1756:
                                    with _roots.heap.statement_context:
                                        def value_1757():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_1758 = local_t2p_l495_67f356c5ec_16.get()
                                                    _stmt_stack[-1].append(value_1758)
                                                    value_1759 = _Cell(value_1758)
                                                    _stmt_stack[-1].append(value_1759)
                                                    value_1760 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1759)
                                                    _stmt_stack[-1].append(value_1760)
                                                    local_t2p_l647_f7fab69391_1760 = value_1760
                                                    _roots.scopes[-1].append(local_t2p_l647_f7fab69391_1760)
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
                                                    value_1762 = "$defs"
                                                    value_1763 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1762,))
                                                    local_t2p_l648_ad779565a6_1763 = value_1763
                                                    _roots.scopes[-1].append(local_t2p_l648_ad779565a6_1763)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1765 = local_t2p_l497_ae6655a79d_24.get()
                                                        _stmt_stack[-1].append(value_1765)
                                                        value_1766 = _Cell(value_1765)
                                                        _stmt_stack[-1].append(value_1766)
                                                        value_1767 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1766)
                                                        _stmt_stack[-1].append(value_1767)
                                                        local_t2p_l649_05842a0753_1767 = value_1767
                                                        _roots.scopes[-1].append(local_t2p_l649_05842a0753_1767)
                                                    with _roots.heap.statement_context:
                                                        value_1769 = local_t2p_l647_f7fab69391_1760
                                                        value_1770 = _Cell(value_1769)
                                                        _stmt_stack[-1].append(value_1770)
                                                        value_1771 = local_t2p_l648_ad779565a6_1763
                                                        value_1772 = _Cell(value_1771)
                                                        _stmt_stack[-1].append(value_1772)
                                                        value_1773 = local_t2p_l649_05842a0753_1767
                                                        value_1774 = _Cell(value_1773)
                                                        _stmt_stack[-1].append(value_1774)
                                                        value_1775 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1775)
                                                        value_1776 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1770, value_1772, value_1774, value_1775)
                                                    value_1777 = local_t2p_l649_05842a0753_1767
                                                    value_1778 = value_1777
                                                value_1779 = _roots.keep(value_1778)
                                            return value_1779
                                        value_1780 = _roots.keep(value_1757())
                                else:
                                    with _roots.heap.statement_context:
                                        def value_1781():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_1782 = local_t2p_l495_67f356c5ec_16.get()
                                                    _stmt_stack[-1].append(value_1782)
                                                    value_1783 = _Cell(value_1782)
                                                    _stmt_stack[-1].append(value_1783)
                                                    value_1784 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1783)
                                                    _stmt_stack[-1].append(value_1784)
                                                    local_t2p_l650_18d74559bc_1784 = value_1784
                                                    _roots.scopes[-1].append(local_t2p_l650_18d74559bc_1784)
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
                                                    value_1786 = "definitions"
                                                    value_1787 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1786,))
                                                    local_t2p_l651_34cfb1359f_1787 = value_1787
                                                    _roots.scopes[-1].append(local_t2p_l651_34cfb1359f_1787)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1789 = local_t2p_l497_ae6655a79d_24.get()
                                                        _stmt_stack[-1].append(value_1789)
                                                        value_1790 = _Cell(value_1789)
                                                        _stmt_stack[-1].append(value_1790)
                                                        value_1791 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1790)
                                                        _stmt_stack[-1].append(value_1791)
                                                        local_t2p_l652_5894f26a25_1791 = value_1791
                                                        _roots.scopes[-1].append(local_t2p_l652_5894f26a25_1791)
                                                    with _roots.heap.statement_context:
                                                        value_1793 = local_t2p_l650_18d74559bc_1784
                                                        value_1794 = _Cell(value_1793)
                                                        _stmt_stack[-1].append(value_1794)
                                                        value_1795 = local_t2p_l651_34cfb1359f_1787
                                                        value_1796 = _Cell(value_1795)
                                                        _stmt_stack[-1].append(value_1796)
                                                        value_1797 = local_t2p_l652_5894f26a25_1791
                                                        value_1798 = _Cell(value_1797)
                                                        _stmt_stack[-1].append(value_1798)
                                                        value_1799 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1799)
                                                        value_1800 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1794, value_1796, value_1798, value_1799)
                                                    value_1801 = local_t2p_l652_5894f26a25_1791
                                                    value_1802 = value_1801
                                                value_1803 = _roots.keep(value_1802)
                                            return value_1803
                                        value_1804 = _roots.keep(value_1781())
                        else:
                            pass
            with _roots.heap.statement_context:
                value_1805 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_1807 = _Cell("finalized")
                                _stmt_stack[-1].append(value_1807)
                                value_1808 = _Cell(False)
                                _stmt_stack[-1].append(value_1808)
                                value_1809 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1807, value_1808)
                                _stmt_stack[-1].append(value_1809)
                                local_t2p_l653_07b27e793e_1809 = value_1809
                                _roots.scopes[-1].append(local_t2p_l653_07b27e793e_1809)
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
                                value_1811 = local_t2p_l653_07b27e793e_1809
                                value_1812 = _Cell(value_1811)
                                _stmt_stack[-1].append(value_1812)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_1813 = _Cell("JSON")
                                        _stmt_stack[-1].append(value_1813)
                                        value_1814 = _Cell(True)
                                        _stmt_stack[-1].append(value_1814)
                                        value_1815 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1813, value_1814)
                                        _stmt_stack[-1].append(value_1815)
                                        local_t2p_l654_678a640f03_1815 = value_1815
                                        _roots.scopes[-1].append(local_t2p_l654_678a640f03_1815)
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
                                        value_1817 = local_t2p_l654_678a640f03_1815
                                        value_1818 = _Cell(value_1817)
                                        _stmt_stack[-1].append(value_1818)
                                        value_1819 = "parse"
                                        value_1820 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1819,))
                                        _stmt_stack[-1].append(value_1820)
                                        value_1821 = _Cell(value_1820)
                                        _stmt_stack[-1].append(value_1821)
                                        value_1822 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1818, value_1821)
                                        _stmt_stack[-1].append(value_1822)
                                        local_t2p_l655_353af15445_1822 = value_1822
                                        _roots.scopes[-1].append(local_t2p_l655_353af15445_1822)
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
                                        value_1824 = local_t2p_l654_678a640f03_1815
                                        value_1825 = _Cell(value_1824)
                                        _stmt_stack[-1].append(value_1825)
                                        value_1826 = local_t2p_l655_353af15445_1822
                                        value_1827 = _Cell(value_1826)
                                        _stmt_stack[-1].append(value_1827)
                                        value_1828 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1825, value_1827)
                                        _stmt_stack[-1].append(value_1828)
                                        local_t2p_l656_cd98ff9fb5_1828 = value_1828
                                        _roots.scopes[-1].append(local_t2p_l656_cd98ff9fb5_1828)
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
                                    value_1830 = local_t2p_l656_cd98ff9fb5_1828
                                    value_1831 = _Cell(value_1830)
                                    _stmt_stack[-1].append(value_1831)
                                    value_1832 = local_t2p_l654_678a640f03_1815
                                    value_1833 = _Cell(value_1832)
                                    _stmt_stack[-1].append(value_1833)
                                    value_1834 = local_t2p_l655_353af15445_1822
                                    value_1835 = _Cell(value_1834)
                                    _stmt_stack[-1].append(value_1835)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_1836():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1837 = _Cell("JSON")
                                                        _stmt_stack[-1].append(value_1837)
                                                        value_1838 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1838)
                                                        value_1839 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1837, value_1838)
                                                        _stmt_stack[-1].append(value_1839)
                                                        local_t2p_l657_7d4f4a1a81_1839 = value_1839
                                                        _roots.scopes[-1].append(local_t2p_l657_7d4f4a1a81_1839)
                                                    with _roots.heap.statement_context:
                                                        value_1841 = local_t2p_l657_7d4f4a1a81_1839
                                                        value_1842 = _Cell(value_1841)
                                                        _stmt_stack[-1].append(value_1842)
                                                        value_1843 = "stringify"
                                                        value_1844 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1843,))
                                                        _stmt_stack[-1].append(value_1844)
                                                        value_1845 = _Cell(value_1844)
                                                        _stmt_stack[-1].append(value_1845)
                                                        value_1846 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1842, value_1845)
                                                        _stmt_stack[-1].append(value_1846)
                                                        local_t2p_l658_63d3135f75_1846 = value_1846
                                                        _roots.scopes[-1].append(local_t2p_l658_63d3135f75_1846)
                                                    with _roots.heap.statement_context:
                                                        value_1848 = local_t2p_l657_7d4f4a1a81_1839
                                                        value_1849 = _Cell(value_1848)
                                                        _stmt_stack[-1].append(value_1849)
                                                        value_1850 = local_t2p_l658_63d3135f75_1846
                                                        value_1851 = _Cell(value_1850)
                                                        _stmt_stack[-1].append(value_1851)
                                                        value_1852 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1849, value_1851)
                                                        _stmt_stack[-1].append(value_1852)
                                                        local_t2p_l659_baca5b472a_1852 = value_1852
                                                        _roots.scopes[-1].append(local_t2p_l659_baca5b472a_1852)
                                                    value_1854 = local_t2p_l659_baca5b472a_1852
                                                    value_1855 = _Cell(value_1854)
                                                    _stmt_stack[-1].append(value_1855)
                                                    value_1856 = local_t2p_l657_7d4f4a1a81_1839
                                                    value_1857 = _Cell(value_1856)
                                                    _stmt_stack[-1].append(value_1857)
                                                    value_1858 = local_t2p_l658_63d3135f75_1846
                                                    value_1859 = _Cell(value_1858)
                                                    _stmt_stack[-1].append(value_1859)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1860 = local_t2p_l495_67f356c5ec_16.get()
                                                            _stmt_stack[-1].append(value_1860)
                                                            value_1861 = _Cell(value_1860)
                                                            _stmt_stack[-1].append(value_1861)
                                                            value_1862 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1861)
                                                            _stmt_stack[-1].append(value_1862)
                                                            value_1863 = _Cell(value_1862)
                                                            _stmt_stack[-1].append(value_1863)
                                                            value_1864 = _roots.keep(_Vector([value_1863], 1))
                                                            local_t2p_l660_4f8a1c8e3f_1864 = _roots.bind(_Cell(value_1864))
                                                        value_1866 = _roots.keep(local_t2p_l660_4f8a1c8e3f_1864)
                                                        value_1867 = value_1866
                                                    value_1868 = _Cell(value_1867)
                                                    _stmt_stack[-1].append(value_1868)
                                                    value_1869 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1855, value_1857, value_1859, value_1868)
                                                    _stmt_stack[-1].append(value_1869)
                                                    value_1870 = value_1869
                                                return value_1870
                                            value_1871 = _roots.keep(value_1836())
                                            value_1872 = _Cell(value_1871)
                                            _stmt_stack[-1].append(value_1872)
                                            value_1873 = _roots.keep(_Vector([value_1872], 1))
                                            local_t2p_l661_e945fede9b_1873 = _roots.bind(_Cell(value_1873))
                                        value_1875 = _roots.keep(local_t2p_l661_e945fede9b_1873)
                                        value_1876 = value_1875
                                    value_1877 = _Cell(value_1876)
                                    _stmt_stack[-1].append(value_1877)
                                    value_1878 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1831, value_1833, value_1835, value_1877)
                                    _stmt_stack[-1].append(value_1878)
                                    value_1879 = value_1878
                                value_1880 = _Cell(value_1879)
                                _stmt_stack[-1].append(value_1880)
                                value_1881 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1812, value_1880)
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_1882 = _Cell("Object")
                                        _stmt_stack[-1].append(value_1882)
                                        value_1883 = _Cell(True)
                                        _stmt_stack[-1].append(value_1883)
                                        value_1884 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1882, value_1883)
                                        _stmt_stack[-1].append(value_1884)
                                        local_t2p_l662_a458eb8ed8_1884 = value_1884
                                        _roots.scopes[-1].append(local_t2p_l662_a458eb8ed8_1884)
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
                                        value_1886 = local_t2p_l662_a458eb8ed8_1884
                                        value_1887 = _Cell(value_1886)
                                        _stmt_stack[-1].append(value_1887)
                                        value_1888 = "defineProperty"
                                        value_1889 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1888,))
                                        _stmt_stack[-1].append(value_1889)
                                        value_1890 = _Cell(value_1889)
                                        _stmt_stack[-1].append(value_1890)
                                        value_1891 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1887, value_1890)
                                        _stmt_stack[-1].append(value_1891)
                                        local_t2p_l663_97fcd78a94_1891 = value_1891
                                        _roots.scopes[-1].append(local_t2p_l663_97fcd78a94_1891)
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
                                        value_1893 = local_t2p_l662_a458eb8ed8_1884
                                        value_1894 = _Cell(value_1893)
                                        _stmt_stack[-1].append(value_1894)
                                        value_1895 = local_t2p_l663_97fcd78a94_1891
                                        value_1896 = _Cell(value_1895)
                                        _stmt_stack[-1].append(value_1896)
                                        value_1897 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1894, value_1896)
                                        _stmt_stack[-1].append(value_1897)
                                        local_t2p_l664_0e5f0726fa_1897 = value_1897
                                        _roots.scopes[-1].append(local_t2p_l664_0e5f0726fa_1897)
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
                                    value_1899 = local_t2p_l664_0e5f0726fa_1897
                                    value_1900 = _Cell(value_1899)
                                    _stmt_stack[-1].append(value_1900)
                                    value_1901 = local_t2p_l662_a458eb8ed8_1884
                                    value_1902 = _Cell(value_1901)
                                    _stmt_stack[-1].append(value_1902)
                                    value_1903 = local_t2p_l663_97fcd78a94_1891
                                    value_1904 = _Cell(value_1903)
                                    _stmt_stack[-1].append(value_1904)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_1905 = local_t2p_l653_07b27e793e_1809
                                            value_1906 = _Cell(value_1905)
                                            _stmt_stack[-1].append(value_1906)
                                            value_1907 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1906)
                                            _stmt_stack[-1].append(value_1907)
                                            value_1908 = _Cell(value_1907)
                                            _stmt_stack[-1].append(value_1908)
                                            value_1909 = "~standard"
                                            value_1910 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1909,))
                                            _stmt_stack[-1].append(value_1910)
                                            value_1911 = _Cell(value_1910)
                                            _stmt_stack[-1].append(value_1911)
                                            def value_1912():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1913 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                        _stmt_stack[-1].append(value_1913)
                                                        local_t2p_l665_f03452befc_1913 = value_1913
                                                        _roots.scopes[-1].append(local_t2p_l665_f03452befc_1913)
                                                    with _roots.heap.statement_context:
                                                        value_1915 = local_t2p_l665_f03452befc_1913
                                                        value_1916 = _Cell(value_1915)
                                                        _stmt_stack[-1].append(value_1916)
                                                        value_1917 = _Cell("value")
                                                        _stmt_stack[-1].append(value_1917)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1918 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                _stmt_stack[-1].append(value_1918)
                                                                local_t2p_l666_e16dd55cc3_1918 = value_1918
                                                                _roots.scopes[-1].append(local_t2p_l666_e16dd55cc3_1918)
                                                            with _roots.heap.statement_context:
                                                                value_1920 = local_t2p_l666_e16dd55cc3_1918
                                                                value_1921 = _Cell(value_1920)
                                                                _stmt_stack[-1].append(value_1921)
                                                                value_1922 = local_t2p_l492_e3178678e3_4.get()
                                                                _stmt_stack[-1].append(value_1922)
                                                                value_1923 = _Cell(value_1922)
                                                                _stmt_stack[-1].append(value_1923)
                                                                value_1924 = "~standard"
                                                                value_1925 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1924,))
                                                                _stmt_stack[-1].append(value_1925)
                                                                value_1926 = _Cell(value_1925)
                                                                _stmt_stack[-1].append(value_1926)
                                                                value_1927 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1923, value_1926)
                                                                _stmt_stack[-1].append(value_1927)
                                                                value_1928 = _Cell(value_1927)
                                                                _stmt_stack[-1].append(value_1928)
                                                                value_1929 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_1921, value_1928)
                                                            with _roots.heap.statement_context:
                                                                value_1930 = local_t2p_l666_e16dd55cc3_1918
                                                                value_1931 = _Cell(value_1930)
                                                                _stmt_stack[-1].append(value_1931)
                                                                value_1932 = _Cell("jsonSchema")
                                                                _stmt_stack[-1].append(value_1932)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_1933 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                        _stmt_stack[-1].append(value_1933)
                                                                        local_t2p_l667_78a377b956_1933 = value_1933
                                                                        _roots.scopes[-1].append(local_t2p_l667_78a377b956_1933)
                                                                    with _roots.heap.statement_context:
                                                                        value_1935 = local_t2p_l667_78a377b956_1933
                                                                        value_1936 = _Cell(value_1935)
                                                                        _stmt_stack[-1].append(value_1936)
                                                                        value_1937 = _Cell("input")
                                                                        _stmt_stack[-1].append(value_1937)
                                                                        value_1938 = state.global____npm_cache_packages_e149b34141797f1bdf_9fe5025e50.get()
                                                                        _stmt_stack[-1].append(value_1938)
                                                                        value_1939 = _Cell(value_1938)
                                                                        _stmt_stack[-1].append(value_1939)
                                                                        value_1940 = _Cell("createStandardJSONSchemaMethod")
                                                                        _stmt_stack[-1].append(value_1940)
                                                                        value_1941 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1939, value_1940)
                                                                        _stmt_stack[-1].append(value_1941)
                                                                        value_1942 = _Cell(value_1941)
                                                                        _stmt_stack[-1].append(value_1942)
                                                                        value_1943 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                        _stmt_stack[-1].append(value_1943)
                                                                        value_1944 = _Cell(value_1943)
                                                                        _stmt_stack[-1].append(value_1944)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_1945 = local_t2p_l492_e3178678e3_4.get()
                                                                                _stmt_stack[-1].append(value_1945)
                                                                                value_1946 = _Cell(value_1945)
                                                                                _stmt_stack[-1].append(value_1946)
                                                                                value_1947 = "input"
                                                                                value_1948 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1947,))
                                                                                _stmt_stack[-1].append(value_1948)
                                                                                value_1949 = _Cell(value_1948)
                                                                                _stmt_stack[-1].append(value_1949)
                                                                                value_1950 = local_t2p_l491_126243e8fb_3.get()
                                                                                _stmt_stack[-1].append(value_1950)
                                                                                value_1951 = _Cell(value_1950)
                                                                                _stmt_stack[-1].append(value_1951)
                                                                                value_1952 = _Cell("processors")
                                                                                _stmt_stack[-1].append(value_1952)
                                                                                value_1953 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1951, value_1952)
                                                                                _stmt_stack[-1].append(value_1953)
                                                                                value_1954 = _Cell(value_1953)
                                                                                _stmt_stack[-1].append(value_1954)
                                                                                value_1955 = _roots.keep(_Vector([value_1946, value_1949, value_1954], 3))
                                                                                local_t2p_l668_105b601752_1955 = _roots.bind(_Cell(value_1955))
                                                                            value_1957 = _roots.keep(local_t2p_l668_105b601752_1955)
                                                                            value_1958 = value_1957
                                                                        value_1959 = _Cell(value_1958)
                                                                        _stmt_stack[-1].append(value_1959)
                                                                        value_1960 = _Cell("createStandardJSONSchemaMethod")
                                                                        _stmt_stack[-1].append(value_1960)
                                                                        value_1961 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_1961)
                                                                        value_1962 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1942, value_1944, value_1959, value_1960, value_1961)
                                                                        _stmt_stack[-1].append(value_1962)
                                                                        value_1963 = _Cell(value_1962)
                                                                        _stmt_stack[-1].append(value_1963)
                                                                        value_1964 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1936, value_1937, value_1963)
                                                                    with _roots.heap.statement_context:
                                                                        value_1965 = local_t2p_l667_78a377b956_1933
                                                                        value_1966 = _Cell(value_1965)
                                                                        _stmt_stack[-1].append(value_1966)
                                                                        value_1967 = _Cell("output")
                                                                        _stmt_stack[-1].append(value_1967)
                                                                        value_1968 = state.global____npm_cache_packages_e149b34141797f1bdf_9fe5025e50.get()
                                                                        _stmt_stack[-1].append(value_1968)
                                                                        value_1969 = _Cell(value_1968)
                                                                        _stmt_stack[-1].append(value_1969)
                                                                        value_1970 = _Cell("createStandardJSONSchemaMethod")
                                                                        _stmt_stack[-1].append(value_1970)
                                                                        value_1971 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1969, value_1970)
                                                                        _stmt_stack[-1].append(value_1971)
                                                                        value_1972 = _Cell(value_1971)
                                                                        _stmt_stack[-1].append(value_1972)
                                                                        value_1973 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                        _stmt_stack[-1].append(value_1973)
                                                                        value_1974 = _Cell(value_1973)
                                                                        _stmt_stack[-1].append(value_1974)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_1975 = local_t2p_l492_e3178678e3_4.get()
                                                                                _stmt_stack[-1].append(value_1975)
                                                                                value_1976 = _Cell(value_1975)
                                                                                _stmt_stack[-1].append(value_1976)
                                                                                value_1977 = "output"
                                                                                value_1978 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1977,))
                                                                                _stmt_stack[-1].append(value_1978)
                                                                                value_1979 = _Cell(value_1978)
                                                                                _stmt_stack[-1].append(value_1979)
                                                                                value_1980 = local_t2p_l491_126243e8fb_3.get()
                                                                                _stmt_stack[-1].append(value_1980)
                                                                                value_1981 = _Cell(value_1980)
                                                                                _stmt_stack[-1].append(value_1981)
                                                                                value_1982 = _Cell("processors")
                                                                                _stmt_stack[-1].append(value_1982)
                                                                                value_1983 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1981, value_1982)
                                                                                _stmt_stack[-1].append(value_1983)
                                                                                value_1984 = _Cell(value_1983)
                                                                                _stmt_stack[-1].append(value_1984)
                                                                                value_1985 = _roots.keep(_Vector([value_1976, value_1979, value_1984], 3))
                                                                                local_t2p_l669_b5eb9cb06d_1985 = _roots.bind(_Cell(value_1985))
                                                                            value_1987 = _roots.keep(local_t2p_l669_b5eb9cb06d_1985)
                                                                            value_1988 = value_1987
                                                                        value_1989 = _Cell(value_1988)
                                                                        _stmt_stack[-1].append(value_1989)
                                                                        value_1990 = _Cell("createStandardJSONSchemaMethod")
                                                                        _stmt_stack[-1].append(value_1990)
                                                                        value_1991 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_1991)
                                                                        value_1992 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1972, value_1974, value_1989, value_1990, value_1991)
                                                                        _stmt_stack[-1].append(value_1992)
                                                                        value_1993 = _Cell(value_1992)
                                                                        _stmt_stack[-1].append(value_1993)
                                                                        value_1994 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1966, value_1967, value_1993)
                                                                    value_1995 = local_t2p_l667_78a377b956_1933
                                                                    value_1996 = value_1995
                                                                value_1997 = _Cell(value_1996)
                                                                _stmt_stack[-1].append(value_1997)
                                                                value_1998 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1931, value_1932, value_1997)
                                                            value_1999 = local_t2p_l666_e16dd55cc3_1918
                                                            value_2000 = value_1999
                                                        value_2001 = _Cell(value_2000)
                                                        _stmt_stack[-1].append(value_2001)
                                                        value_2002 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1916, value_1917, value_2001)
                                                    with _roots.heap.statement_context:
                                                        value_2003 = local_t2p_l665_f03452befc_1913
                                                        value_2004 = _Cell(value_2003)
                                                        _stmt_stack[-1].append(value_2004)
                                                        value_2005 = _Cell("enumerable")
                                                        _stmt_stack[-1].append(value_2005)
                                                        value_2006 = False
                                                        value_2007 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_2006,))
                                                        _stmt_stack[-1].append(value_2007)
                                                        value_2008 = _Cell(value_2007)
                                                        _stmt_stack[-1].append(value_2008)
                                                        value_2009 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_2004, value_2005, value_2008)
                                                    with _roots.heap.statement_context:
                                                        value_2010 = local_t2p_l665_f03452befc_1913
                                                        value_2011 = _Cell(value_2010)
                                                        _stmt_stack[-1].append(value_2011)
                                                        value_2012 = _Cell("writable")
                                                        _stmt_stack[-1].append(value_2012)
                                                        value_2013 = False
                                                        value_2014 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_2013,))
                                                        _stmt_stack[-1].append(value_2014)
                                                        value_2015 = _Cell(value_2014)
                                                        _stmt_stack[-1].append(value_2015)
                                                        value_2016 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_2011, value_2012, value_2015)
                                                    value_2017 = local_t2p_l665_f03452befc_1913
                                                    value_2018 = value_2017
                                                return value_2018
                                            value_2019 = _roots.keep(value_1912())
                                            value_2020 = _Cell(value_2019)
                                            _stmt_stack[-1].append(value_2020)
                                            value_2021 = _roots.keep(_Vector([value_1908, value_1911, value_2020], 3))
                                            local_t2p_l670_82db0306ec_2021 = _roots.bind(_Cell(value_2021))
                                        value_2023 = _roots.keep(local_t2p_l670_82db0306ec_2021)
                                        value_2024 = value_2023
                                    value_2025 = _Cell(value_2024)
                                    _stmt_stack[-1].append(value_2025)
                                    value_2026 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1900, value_1902, value_1904, value_2025)
                                    _stmt_stack[-1].append(value_2026)
                                    value_2027 = value_2026
                            _stmt_stack.append([])
                            try:
                                value_2028 = local_t2p_l653_07b27e793e_1809
                                value_2029 = _Cell(value_2028)
                                _stmt_stack[-1].append(value_2029)
                                value_2030 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2029)
                                _stmt_stack[-1].append(value_2030)
                                raise _Return(value_2030)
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
                    except _Thrown as value_1806:
                        if value_1806.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l671_de96e09137_2030 = _roots.bind(_Cell(value_1806.value))
                                _stmt_stack.append([])
                                try:
                                    value_2032 = _Cell("Error")
                                    _stmt_stack[-1].append(value_2032)
                                    value_2033 = _Cell(True)
                                    _stmt_stack[-1].append(value_2033)
                                    value_2034 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_2032, value_2033)
                                    _stmt_stack[-1].append(value_2034)
                                    value_2035 = _Cell(value_2034)
                                    _stmt_stack[-1].append(value_2035)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_2036 = "Error converting schema to JSON."
                                            value_2037 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2036,))
                                            value_2038 = _Cell(value_2037)
                                            value_2039 = _Vector([value_2038], 1)
                                            local_t2p_l672_cebd02ed0f_2039 = _roots.bind(_Cell(value_2039))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_2041 = _roots.keep(local_t2p_l672_cebd02ed0f_2039)
                                        value_2042 = value_2041
                                    value_2043 = _Cell(value_2042)
                                    _stmt_stack[-1].append(value_2043)
                                    value_2044 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_2035, value_2043)
                                    _stmt_stack[-1].append(value_2044)
                                    raise _Thrown("_exception_e18b50ad06c684", value_2044, True)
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
                except BaseException as value_1806:
                    value_1805 = value_1806
                if not isinstance(value_1805, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_1805):
                            pass
                    except BaseException as value_1806:
                        value_1805 = value_1806
                if value_1805 is not None:
                    raise value_1805
            _stmt_stack.append([])
            try:
                value_2045 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_2045)
                raise _Return(value_2045)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_eb2b45e618 = False
def fn____npm_cache_packages_e149b34141797f1bdf_eb2b45e618(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_eb2b45e618"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb2b45e618, unit_1cd8e40752bf, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb2b45e618:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb2b45e618 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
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
                value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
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
                value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1b7fe99d5b = False
def fn____npm_cache_packages_e149b34141797f1bdf_1b7fe99d5b(state, local_t2p_l849_f06c4e3c00_0, local_t2p_l850_0b696ecda2_1, local_t2p_l851_e0ba5d4a20_2, local_t2p_l852_424eb2d74c_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1b7fe99d5b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b7fe99d5b, unit_8c3c7782337c, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b7fe99d5b:
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_4 as unit_8c3c7782337c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b7fe99d5b = True
    with state._heap.frame(state, (local_t2p_l849_f06c4e3c00_0, local_t2p_l850_0b696ecda2_1, local_t2p_l851_e0ba5d4a20_2, local_t2p_l852_424eb2d74c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l850_0b696ecda2_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l852_424eb2d74c_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l849_f06c4e3c00_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l852_424eb2d74c_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8c3c7782337c.fn____npm_cache_packages_e149b34141797f1bdf_907acd20c4(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ce024ea04b = False
def fn____npm_cache_packages_e149b34141797f1bdf_ce024ea04b(state, local_t2p_l875_a1e9e482e6_0, local_t2p_l876_47a0f54ff9_1, local_t2p_l877_419d30831f_2, local_t2p_l878_8a378dbd45_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ce024ea04b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ce024ea04b, unit_232313f05355, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ce024ea04b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ce024ea04b = True
    with state._heap.frame(state, (local_t2p_l875_a1e9e482e6_0, local_t2p_l876_47a0f54ff9_1, local_t2p_l877_419d30831f_2, local_t2p_l878_8a378dbd45_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l878_8a378dbd45_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("additionalProperties")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = False
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_9, value_12)
                value_14 = value_13
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
                _stmt_stack[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_67909b23bb = False
def fn____npm_cache_packages_e149b34141797f1bdf_67909b23bb(state, local_t2p_l946_98d75d0a2a_0, local_t2p_l947_dfaeb78d22_1, local_t2p_l948_6a49b6293e_2, local_t2p_l949_8b2ab5495f_3, local_t2p_l950_7de07bd2bf_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_67909b23bb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_67909b23bb, unit_c5fed1039dd5, unit_d9bcd139abe3
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_67909b23bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_c as unit_d9bcd139abe3
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_67909b23bb = True
    with state._heap.frame(state, (local_t2p_l946_98d75d0a2a_0, local_t2p_l947_dfaeb78d22_1, local_t2p_l948_6a49b6293e_2, local_t2p_l949_8b2ab5495f_3, local_t2p_l950_7de07bd2bf_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l946_98d75d0a2a_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l950_7de07bd2bf_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l947_dfaeb78d22_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l948_6a49b6293e_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l950_7de07bd2bf_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_d9bcd139abe3.fn____npm_cache_packages_e149b34141797f1bdf_f90dcafe7a(state, value_7, value_9, value_11, value_13, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ed25a5cb6b = False
def fn____npm_cache_packages_e149b34141797f1bdf_ed25a5cb6b(state, local_t2p_l958_98f1915cd5_0, local_t2p_l959_2bb5b029e5_1, local_t2p_l960_822107ecc4_2, local_t2p_l961_2d46d8b4ae_3, local_t2p_l962_0bd80b9ec5_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ed25a5cb6b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed25a5cb6b, unit_32323df03657, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed25a5cb6b:
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_8 as unit_32323df03657
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed25a5cb6b = True
    with state._heap.frame(state, (local_t2p_l958_98f1915cd5_0, local_t2p_l959_2bb5b029e5_1, local_t2p_l960_822107ecc4_2, local_t2p_l961_2d46d8b4ae_3, local_t2p_l962_0bd80b9ec5_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l958_98f1915cd5_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l962_0bd80b9ec5_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l959_2bb5b029e5_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l960_822107ecc4_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l962_0bd80b9ec5_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_199ea70827(state, value_7, value_9, value_11, value_13, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0419676b5d = False
def fn____npm_cache_packages_e149b34141797f1bdf_0419676b5d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0419676b5d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0419676b5d, unit_1cd8e40752bf
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0419676b5d:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0419676b5d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
