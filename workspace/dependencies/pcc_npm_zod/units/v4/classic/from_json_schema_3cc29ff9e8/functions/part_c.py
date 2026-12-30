# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_bf24811ae5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bf24811ae5(state, local_t2p_l942_ac09700e8a_0, local_t2p_l943_4bfd2f2df0_1, local_t2p_l944_216d3a158f_2, local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bf24811ae5"
    if not _by_value:
        local_t2p_l945_8ae1cd3c16_3 = local_t2p_l945_8ae1cd3c16_3._value if not local_t2p_l945_8ae1cd3c16_3._state else local_t2p_l945_8ae1cd3c16_3.get()
        local_t2p_l946_98d75d0a2a_4 = local_t2p_l946_98d75d0a2a_4._value if not local_t2p_l946_98d75d0a2a_4._state else local_t2p_l946_98d75d0a2a_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf24811ae5, unit_168f5efb5441, unit_232313f05355, unit_27fa1200fdb8, unit_2b3d16df7014, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_7295bc8043cf, unit_73e301235121, unit_7b3fe7ddb961, unit_84a57eab5fce, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a30dd35574e2, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e027055a89dc, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf24811ae5:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_4 as unit_168f5efb5441
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.classic import from_json_schema_3cc29ff9e8 as unit_2b3d16df7014
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_f as unit_7295bc8043cf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_d as unit_84a57eab5fce
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_e as unit_a30dd35574e2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_1 as unit_e027055a89dc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf24811ae5 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "baseSchema", True, True)
        local_t2p_l947_dfaeb78d22_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "hasExplicitType", False, True)
        local_t2p_l948_6a49b6293e_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "extraMeta", False, True)
        local_t2p_l949_8b2ab5495f_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "coreMetadataKeys", False, True)
        local_t2p_l950_7de07bd2bf_12 = value_12
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "contentMetadataKeys", False, True)
        local_t2p_l951_11288e5c97_14 = value_14
        value_16 = local_t2p_l945_8ae1cd3c16_3
        value_17 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_16, True)
        value_18 = value_17
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = "boolean"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_19, value_21, True)
        value_23 = value_22
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_24, True)
        if value_25:
            value_26 = local_t2p_l945_8ae1cd3c16_3
            value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
            if value_27:
                value_29 = state.global____npm_cache_packages_e149b34141797f1bdf_d538e77588
                value_29 = value_29._value if not value_29._state else value_29.get()
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_29, "z", True)
                local_t2p_l952_472874aa9d_30 = value_30
                value_32 = local_t2p_l952_472874aa9d_30
                value_33 = "any"
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_32, value_34, True)
                local_t2p_l953_200146000a_35 = value_35
                value_37 = local_t2p_l952_472874aa9d_30
                value_38 = local_t2p_l953_200146000a_35
                value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_37, value_38, True)
                local_t2p_l954_f29885f9c6_39 = value_39
                value_41 = local_t2p_l954_f29885f9c6_39
                value_42 = local_t2p_l952_472874aa9d_30
                value_43 = local_t2p_l953_200146000a_35
                value_44 = _Vector([], 0)
                local_t2p_l955_ed4038ec66_44 = _Cell(value_44)
                value_46 = local_t2p_l955_ed4038ec66_44
                value_47 = value_46
                value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_41, value_42, value_43, value_47, True)
                value_49 = value_48
                value_28 = value_49
            else:
                value_50 = state.global____npm_cache_packages_e149b34141797f1bdf_d538e77588
                value_50 = value_50._value if not value_50._state else value_50.get()
                value_51 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_50, "z", True)
                local_t2p_l956_b36f784e82_51 = value_51
                value_53 = local_t2p_l956_b36f784e82_51
                value_54 = "never"
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
                value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_53, value_55, True)
                local_t2p_l957_c869e195b8_56 = value_56
                value_58 = local_t2p_l956_b36f784e82_51
                value_59 = local_t2p_l957_c869e195b8_56
                value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_58, value_59, True)
                local_t2p_l958_98f1915cd5_60 = value_60
                value_62 = local_t2p_l958_98f1915cd5_60
                value_63 = local_t2p_l956_b36f784e82_51
                value_64 = local_t2p_l957_c869e195b8_56
                value_65 = _Vector([], 0)
                local_t2p_l959_2bb5b029e5_65 = _Cell(value_65)
                value_67 = local_t2p_l959_2bb5b029e5_65
                value_68 = value_67
                value_69 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_62, value_63, value_64, value_68, True)
                value_70 = value_69
                value_28 = value_70
            raise _Return(value_28)
        else:
            pass
        value_71 = local_t2p_l947_dfaeb78d22_6
        def value_72():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_168f5efb5441.fn____npm_cache_packages_e149b34141797f1bdf_2f805a52c3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_72()
            return _Function(unit_168f5efb5441.fn____npm_cache_packages_e149b34141797f1bdf_2f805a52c3, invoke, clone, state._function_code(unit_168f5efb5441.fn____npm_cache_packages_e149b34141797f1bdf_2f805a52c3), (state, ))
        value_73 = value_72()
        value_74 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:12322", "convertBaseSchema", 2.0, "function convertBaseSchema(schema, ctx) {\n    // Handle unsupported features\n    if (schema.not !== undefined) {\n        // Special case: { not: {} } represents never\n        if (typeof schema.not === \"object\" && Object.keys(schema.not).length === 0) {\n            return z.never();\n        }\n        throw new Error(\"not is not supported in Zod (except { not: {} } for never)\");\n    }\n    if (schema.unevaluatedItems !== undefined) {\n        throw new Error(\"unevaluatedItems is not supported\");\n    }\n    if (schema.unevaluatedProperties !== undefined) {\n        throw new Error(\"unevaluatedProperties is not supported\");\n    }\n    if (schema.if !== undefined || schema.then !== undefined || schema.else !== undefined) {\n        throw new Error(\"Conditional schemas (if/then/else) are not supported\");\n    }\n    if (schema.dependentSchemas !== undefined || schema.dependentRequired !== undefined) {\n        throw new Error(\"dependentSchemas and dependentRequired are not supported\");\n    }\n    // Handle $ref\n    if (schema.$ref) {\n        const refPath = schema.$ref;\n        if (ctx.refs.has(refPath)) {\n            return ctx.refs.get(refPath);\n        }\n        if (ctx.processing.has(refPath)) {\n            // Circular reference - use lazy\n            return z.lazy(() => {\n                if (!ctx.refs.has(refPath)) {\n                    throw new Error(`Circular reference not resolved: ${refPath}`);\n                }\n                return ctx.refs.get(refPath);\n            });\n        }\n        ctx.processing.add(refPath);\n        const resolved = resolveRef(refPath, ctx);\n        const zodSchema = convertSchema(resolved, ctx);\n        ctx.refs.set(refPath, zodSchema);\n        ctx.processing.delete(refPath);\n        return zodSchema;\n    }\n    // Handle enum\n    if (schema.enum !== undefined) {\n        const enumValues = schema.enum;\n        // Special case: OpenAPI 3.0 null representation { type: \"string\", nullable: true, enum: [null] }\n        if (ctx.version === \"openapi-3.0\" &&\n            schema.nullable === true &&\n            enumValues.length === 1 &&\n            enumValues[0] === null) {\n            return z.null();\n        }\n        if (enumValues.length === 0) {\n            return z.never();\n        }\n        if (enumValues.length === 1) {\n            return z.literal(enumValues[0]);\n        }\n        // Check if all values are strings\n        if (enumValues.every((v) => typeof v === \"string\")) {\n            return z.enum(enumValues);\n        }\n        // Mixed types - use union of literals\n        const literalSchemas = enumValues.map((v) => z.literal(v));\n        if (literalSchemas.length < 2) {\n            return literalSchemas[0];\n        }\n        return z.union([literalSchemas[0], literalSchemas[1], ...literalSchemas.slice(2)]);\n    }\n    // Handle const\n    if (schema.const !== undefined) {\n        return z.literal(schema.const);\n    }\n    // Handle type\n    const type = schema.type;\n    if (Array.isArray(type)) {\n        // Expand type array into anyOf union\n        const typeSchemas = type.map((t) => {\n            const typeSchema = { ...schema, type: t };\n            return convertBaseSchema(typeSchema, ctx);\n        });\n        if (typeSchemas.length === 0) {\n            return z.never();\n        }\n        if (typeSchemas.length === 1) {\n            return typeSchemas[0];\n        }\n        return z.union(typeSchemas);\n    }\n    if (!type) {\n        // No type specified - empty schema (any)\n        return z.any();\n    }\n    let zodSchema;\n    switch (type) {\n        case \"string\": {\n            let stringSchema = z.string();\n            // Apply format using .check() with Zod format functions\n            if (schema.format) {\n                const format = schema.format;\n                // Map common formats to Zod check functions\n                if (format === \"email\") {\n                    stringSchema = stringSchema.check(z.email());\n                }\n                else if (format === \"uri\" || format === \"uri-reference\") {\n                    stringSchema = stringSchema.check(z.url());\n                }\n                else if (format === \"uuid\" || format === \"guid\") {\n                    stringSchema = stringSchema.check(z.uuid());\n                }\n                else if (format === \"date-time\") {\n                    stringSchema = stringSchema.check(z.iso.datetime({ offset: true }));\n                }\n                else if (format === \"date\") {\n                    stringSchema = stringSchema.check(z.iso.date());\n                }\n                else if (format === \"time\") {\n                    stringSchema = stringSchema.check(z.regex(fullTime));\n                }\n                else if (format === \"duration\") {\n                    stringSchema = stringSchema.check(z.iso.duration());\n                }\n                else if (format === \"hostname\") {\n                    stringSchema = stringSchema.check(z.hostname());\n                }\n                else if (format === \"ipv4\") {\n                    stringSchema = stringSchema.check(z.ipv4());\n                }\n                else if (format === \"ipv6\") {\n                    stringSchema = stringSchema.check(z.ipv6());\n                }\n                else if (format === \"mac\") {\n                    stringSchema = stringSchema.check(z.mac());\n                }\n                else if (format === \"cidr\") {\n                    stringSchema = stringSchema.check(z.cidrv4());\n                }\n                else if (format === \"cidr-v6\") {\n                    stringSchema = stringSchema.check(z.cidrv6());\n                }\n                else if (format === \"base64\") {\n                    stringSchema = stringSchema.check(z.base64());\n                }\n                else if (format === \"base64url\") {\n                    stringSchema = stringSchema.check(z.base64url());\n                }\n                else if (format === \"e164\") {\n                    stringSchema = stringSchema.check(z.e164());\n                }\n                else if (format === \"credit_card\") {\n                    stringSchema = stringSchema.check(z.creditCard());\n                }\n                else if (format === \"iban\") {\n                    stringSchema = stringSchema.check(z.iban());\n                }\n                else if (format === \"jwt\") {\n                    stringSchema = stringSchema.check(z.jwt());\n                }\n                else if (format === \"emoji\") {\n                    stringSchema = stringSchema.check(z.emoji());\n                }\n                else if (format === \"nanoid\") {\n                    stringSchema = stringSchema.check(z.nanoid());\n                }\n                else if (format === \"cuid\") {\n                    stringSchema = stringSchema.check(z.cuid());\n                }\n                else if (format === \"cuid2\") {\n                    stringSchema = stringSchema.check(z.cuid2());\n                }\n                else if (format === \"ulid\") {\n                    stringSchema = stringSchema.check(z.ulid());\n                }\n                else if (format === \"xid\") {\n                    stringSchema = stringSchema.check(z.xid());\n                }\n                else if (format === \"ksuid\") {\n                    stringSchema = stringSchema.check(z.ksuid());\n                }\n                // Note: json-string format is not currently supported by Zod\n                // Custom formats are ignored - keep as plain string\n            }\n            // Apply constraints\n            if (typeof schema.minLength === \"number\") {\n                stringSchema = stringSchema.min(schema.minLength);\n            }\n            if (typeof schema.maxLength === \"number\") {\n                stringSchema = stringSchema.max(schema.maxLength);\n            }\n            if (schema.pattern) {\n                // JSON Schema patterns are not implicitly anchored (match anywhere in string)\n                stringSchema = stringSchema.regex(new RegExp(schema.pattern));\n            }\n            zodSchema = stringSchema;\n            break;\n        }\n        case \"number\":\n        case \"integer\": {\n            let numberSchema = type === \"integer\" ? z.number().int() : z.number();\n            // Apply constraints\n            // In draft-04, `exclusiveMinimum: true` makes the sibling `minimum` exclusive rather than an independent bound, so the inclusive `.min()` is skipped; emitting it too would be dominated by the exclusive check and report a second, weaker issue.\n            if (typeof schema.minimum === \"number\" && schema.exclusiveMinimum !== true) {\n                numberSchema = numberSchema.min(schema.minimum);\n            }\n            if (typeof schema.maximum === \"number\" && schema.exclusiveMaximum !== true) {\n                numberSchema = numberSchema.max(schema.maximum);\n            }\n            if (typeof schema.exclusiveMinimum === \"number\") {\n                numberSchema = numberSchema.gt(schema.exclusiveMinimum);\n            }\n            else if (schema.exclusiveMinimum === true && typeof schema.minimum === \"number\") {\n                numberSchema = numberSchema.gt(schema.minimum);\n            }\n            if (typeof schema.exclusiveMaximum === \"number\") {\n                numberSchema = numberSchema.lt(schema.exclusiveMaximum);\n            }\n            else if (schema.exclusiveMaximum === true && typeof schema.maximum === \"number\") {\n                numberSchema = numberSchema.lt(schema.maximum);\n            }\n            if (typeof schema.multipleOf === \"number\") {\n                numberSchema = numberSchema.multipleOf(schema.multipleOf);\n            }\n            zodSchema = numberSchema;\n            break;\n        }\n        case \"boolean\": {\n            zodSchema = z.boolean();\n            break;\n        }\n        case \"null\": {\n            zodSchema = z.null();\n            break;\n        }\n        case \"object\": {\n            const shape = {};\n            const properties = schema.properties || {};\n            const requiredSet = new Set(schema.required || []);\n            const additionalSchema = typeof schema.additionalProperties === \"object\"\n                ? convertSchema(schema.additionalProperties, ctx)\n                : undefined;\n            // Convert properties - mark optional ones\n            for (const [key, propSchema] of Object.entries(properties)) {\n                const propZodSchema = convertSchema(propSchema, ctx);\n                // If not in required array, make it optional. assignProp so a __proto__ key becomes an own property instead of hitting the inherited setter\n                assignProp(shape, key, requiredSet.has(key) ? propZodSchema : propZodSchema.optional());\n            }\n            // Handle patternProperties\n            if (schema.patternProperties) {\n                // patternProperties: keys matching pattern must satisfy corresponding schema. Use loose records so non-matching keys pass through\n                const patternProps = schema.patternProperties;\n                const patternKeys = Object.keys(patternProps);\n                const looseRecords = [];\n                for (const pattern of patternKeys) {\n                    const patternValue = convertSchema(patternProps[pattern], ctx);\n                    const keySchema = z.string().regex(new RegExp(pattern));\n                    looseRecords.push(z.looseRecord(keySchema, patternValue));\n                }\n                // Build intersection: object schema + all pattern property records\n                const schemasToIntersect = [];\n                if (Object.keys(shape).length > 0) {\n                    // Use passthrough so patternProperties can validate additional keys\n                    schemasToIntersect.push(z.object(shape).passthrough());\n                }\n                schemasToIntersect.push(...looseRecords);\n                if (schemasToIntersect.length === 0) {\n                    zodSchema = z.object({}).passthrough();\n                }\n                else if (schemasToIntersect.length === 1) {\n                    zodSchema = schemasToIntersect[0];\n                }\n                else {\n                    // Chain intersections: (A & B) & C & D ...\n                    let result = z.intersection(schemasToIntersect[0], schemasToIntersect[1]);\n                    for (let i = 2; i < schemasToIntersect.length; i++) {\n                        result = z.intersection(result, schemasToIntersect[i]);\n                    }\n                    zodSchema = result;\n                }\n                // When additionalProperties is false, reject keys that are neither defined in properties nor matched by any patternProperty.\n                if (schema.additionalProperties === false) {\n                    const propertyKeys = Object.keys(shape);\n                    const patterns = patternKeys.map((p) => new RegExp(p));\n                    const basePatternSchema = zodSchema;\n                    zodSchema = zodSchema.check((payload) => {\n                        if (!isPlainObject(payload.value))\n                            return;\n                        const unrecognized = [];\n                        for (const key of Object.keys(payload.value)) {\n                            if (propertyKeys.includes(key))\n                                continue;\n                            if (patterns.some((regex) => regex.test(key)))\n                                continue;\n                            unrecognized.push(key);\n                        }\n                        if (unrecognized.length) {\n                            payload.issues.push({\n                                code: \"unrecognized_keys\",\n                                keys: unrecognized,\n                                input: payload.value,\n                                inst: basePatternSchema,\n                            });\n                        }\n                    });\n                }\n            }\n            else {\n                // Handle additionalProperties. In JSON Schema, additionalProperties defaults to true (allow any extra properties). In Zod, objects strip unknown keys by default, so we need to handle this explicitly\n                const objectSchema = z.object(shape);\n                if (schema.additionalProperties === false) {\n                    // Strict mode - no extra properties allowed\n                    zodSchema = objectSchema.strict();\n                }\n                else if (additionalSchema) {\n                    // Extra properties must match the specified schema\n                    zodSchema = objectSchema.catchall(additionalSchema);\n                }\n                else {\n                    // additionalProperties is true or undefined - allow any extra properties (passthrough)\n                    zodSchema = objectSchema.passthrough();\n                }\n            }\n            // propertyNames constrains key *names* only, and says nothing about which keys are required or how their values validate. Layering it on top of the result keeps properties/patternProperties/additionalProperties composing underneath. `true` allows every name, so it needs no guard.\n            const hasKeyGuard = schema.propertyNames !== undefined && schema.propertyNames !== true;\n            const minProperties = typeof schema.minProperties === \"number\" ? schema.minProperties : undefined;\n            const maxProperties = typeof schema.maxProperties === \"number\" ? schema.maxProperties : undefined;\n            if (hasKeyGuard || minProperties !== undefined || maxProperties !== undefined) {\n                let keySchema;\n                if (hasKeyGuard) {\n                    // Keys are always strings, so a propertyNames subschema that omits `type` still constrains them — without this it would convert to z.any().\n                    const keyJSONSchema = typeof schema.propertyNames === \"object\" && schema.propertyNames.type === undefined\n                        ? { type: \"string\", ...schema.propertyNames }\n                        : schema.propertyNames;\n                    keySchema = convertSchema(keyJSONSchema, ctx);\n                }\n                zodSchema = checkObjectGuards(zodSchema, { keySchema, minProperties, maxProperties });\n            }\n            break;\n        }\n        case \"array\": {\n            // Check if this is a tuple (prefixItems or items as array)\n            const prefixItems = schema.prefixItems;\n            const items = schema.items;\n            if (prefixItems && Array.isArray(prefixItems)) {\n                // Tuple with prefixItems (draft-2020-12)\n                const minItems = typeof schema.minItems === \"number\" ? schema.minItems : 0;\n                const tupleItems = prefixItems.map((item) => convertSchema(item, ctx));\n                const positionalItems = applyMinItems(tupleItems, minItems);\n                const rest = !Array.isArray(items) ? getTupleRest(items, ctx) : undefined;\n                const tupleSchema = z.tuple(positionalItems);\n                zodSchema = rest ? tupleSchema.rest(rest) : tupleSchema;\n                // Apply minItems/maxItems constraints to tuples\n                if (typeof schema.minItems === \"number\") {\n                    zodSchema = zodSchema.check(z.minLength(schema.minItems));\n                }\n                if (typeof schema.maxItems === \"number\") {\n                    zodSchema = zodSchema.check(z.maxLength(schema.maxItems));\n                }\n            }\n            else if (Array.isArray(items)) {\n                // Tuple with items array (draft-7)\n                const minItems = typeof schema.minItems === \"number\" ? schema.minItems : 0;\n                const tupleItems = items.map((item) => convertSchema(item, ctx));\n                const positionalItems = applyMinItems(tupleItems, minItems);\n                const rest = getTupleRest(schema.additionalItems, ctx);\n                const tupleSchema = z.tuple(positionalItems);\n                zodSchema = rest ? tupleSchema.rest(rest) : tupleSchema;\n                // Apply minItems/maxItems constraints to tuples\n                if (typeof schema.minItems === \"number\") {\n                    zodSchema = zodSchema.check(z.minLength(schema.minItems));\n                }\n                if (typeof schema.maxItems === \"number\") {\n                    zodSchema = zodSchema.check(z.maxLength(schema.maxItems));\n                }\n            }\n            else if (items !== undefined) {\n                // Regular array\n                const element = convertSchema(items, ctx);\n                let arraySchema = z.array(element);\n                // Apply constraints\n                if (typeof schema.minItems === \"number\") {\n                    arraySchema = arraySchema.min(schema.minItems);\n                }\n                if (typeof schema.maxItems === \"number\") {\n                    arraySchema = arraySchema.max(schema.maxItems);\n                }\n                zodSchema = arraySchema;\n            }\n            else {\n                // No items specified - array of any\n                zodSchema = z.array(z.any());\n            }\n            // minContains/maxContains only constrain anything when `contains` itself is present\n            if (schema.uniqueItems === true || schema.contains !== undefined) {\n                zodSchema = checkArrayGuards(zodSchema, {\n                    uniqueItems: schema.uniqueItems === true,\n                    containsSchema: schema.contains !== undefined ? convertSchema(schema.contains, ctx) : undefined,\n                    minContains: typeof schema.minContains === \"number\" ? schema.minContains : undefined,\n                    maxContains: typeof schema.maxContains === \"number\" ? schema.maxContains : undefined,\n                });\n            }\n            break;\n        }\n        default:\n            throw new Error(`Unsupported type: ${type}`);\n    }\n    return zodSchema;\n}", True, True, value_73, True)
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_76 = local_t2p_l945_8ae1cd3c16_3
        value_77 = _Cell(value_76)
        value_78 = local_t2p_l946_98d75d0a2a_4
        value_79 = _Cell(value_78)
        value_80 = _Vector([value_77, value_79], 2)
        local_t2p_l960_822107ecc4_80 = _Cell(value_80)
        value_82 = local_t2p_l960_822107ecc4_80
        value_83 = value_82
        value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_74, value_75, value_83, "convertBaseSchema", True, True)
        value_85 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_71, value_84, True)
        value_86 = local_t2p_l948_6a49b6293e_8
        value_87 = local_t2p_l945_8ae1cd3c16_3
        value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_87, "type", True)
        local_t2p_l961_2d46d8b4ae_88 = _Cell(value_88)
        while True:
            value_90 = True
            if not value_90:
                break
            try:
                value_91 = local_t2p_l961_2d46d8b4ae_88._value if not local_t2p_l961_2d46d8b4ae_88._state else local_t2p_l961_2d46d8b4ae_88.get()
                value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_91, True)
                value_93 = not (value_92)
                if value_93:
                    def value_94():
                        nonlocal local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                        value_95 = local_t2p_l945_8ae1cd3c16_3
                        value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_95, "enum", True)
                        value_97 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
                        value_98 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_96, value_97, True)
                        value_99 = not (value_98)
                        value_100 = value_99
                        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_100,))
                        local_t2p_l961_2d46d8b4ae_88._value = value_101
                        local_t2p_l961_2d46d8b4ae_88._state = 0
                    value_94()
                else:
                    def value_102():
                        nonlocal local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                        raise _Break()
                    value_102()
                value_103 = local_t2p_l961_2d46d8b4ae_88._value if not local_t2p_l961_2d46d8b4ae_88._state else local_t2p_l961_2d46d8b4ae_88.get()
                value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_103, True)
                value_105 = not (value_104)
                if value_105:
                    def value_106():
                        nonlocal local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                        value_107 = local_t2p_l945_8ae1cd3c16_3
                        value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_107, "const", True)
                        value_109 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
                        value_110 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_108, value_109, True)
                        value_111 = not (value_110)
                        value_112 = value_111
                        value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_112,))
                        local_t2p_l961_2d46d8b4ae_88._value = value_113
                        local_t2p_l961_2d46d8b4ae_88._state = 0
                    value_106()
                else:
                    def value_114():
                        nonlocal local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                        raise _Break()
                    value_114()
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
        value_115 = local_t2p_l961_2d46d8b4ae_88._value if not local_t2p_l961_2d46d8b4ae_88._state else local_t2p_l961_2d46d8b4ae_88.get()
        value_116 = value_115
        value_117 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_86, value_116, True)
        value_118 = local_t2p_l945_8ae1cd3c16_3
        value_119 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_118, "anyOf", True)
        local_t2p_l962_0bd80b9ec5_119 = value_119
        value_121 = local_t2p_l962_0bd80b9ec5_119
        value_122 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_121, True)
        if value_122:
            value_124 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
            local_t2p_l963_56f6105e34_124 = value_124
            value_126 = local_t2p_l963_56f6105e34_124
            value_127 = "isArray"
            value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
            value_129 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_126, value_128, True)
            local_t2p_l964_7a71a6f838_129 = value_129
            value_131 = local_t2p_l963_56f6105e34_124
            value_132 = local_t2p_l964_7a71a6f838_129
            value_133 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_131, value_132, True)
            local_t2p_l965_1be1a4cd78_133 = value_133
            value_135 = local_t2p_l965_1be1a4cd78_133
            value_136 = local_t2p_l963_56f6105e34_124
            value_137 = local_t2p_l964_7a71a6f838_129
            value_138 = local_t2p_l945_8ae1cd3c16_3
            value_139 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_138, "anyOf", True)
            value_140 = _Cell(value_139)
            value_141 = _Vector([value_140], 1)
            local_t2p_l966_8e3c83d514_141 = _Cell(value_141)
            value_143 = local_t2p_l966_8e3c83d514_141
            value_144 = value_143
            value_145 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_135, value_136, value_137, value_144, True)
            value_146 = value_145
            value_123 = value_146
        else:
            value_147 = local_t2p_l962_0bd80b9ec5_119
            value_123 = value_147
        value_148 = value_123
        value_149 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_148, True)
        if value_149:
            value_150 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "options", False, True)
            local_t2p_l967_d5ebaad8cd_150 = value_150
            value_152 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "anyOfUnion", False, True)
            local_t2p_l968_65a52202e9_152 = value_152
            value_154 = local_t2p_l967_d5ebaad8cd_150
            value_155 = local_t2p_l945_8ae1cd3c16_3
            value_156 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_155, "anyOf", True)
            local_t2p_l969_1e297a988f_156 = value_156
            value_158 = local_t2p_l969_1e297a988f_156
            value_159 = "map"
            value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_159,))
            value_161 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_158, value_160, True)
            local_t2p_l970_28eefd140d_161 = value_161
            value_163 = local_t2p_l969_1e297a988f_156
            value_164 = local_t2p_l970_28eefd140d_161
            value_165 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_163, value_164, True)
            local_t2p_l971_7d5ffef7e2_165 = value_165
            value_167 = local_t2p_l971_7d5ffef7e2_165
            value_168 = local_t2p_l969_1e297a988f_156
            value_169 = local_t2p_l970_28eefd140d_161
            value_170 = local_t2p_l946_98d75d0a2a_4
            value_171 = _Cell(value_170)
            def value_172(capture0):
                def invoke(argument1, argument2, argument3, argument4):
                    return unit_e027055a89dc.fn____npm_cache_packages_e149b34141797f1bdf_77cef8c982(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                def clone():
                    value_173 = capture0._value if not capture0._state else capture0.get()
                    value_174 = _storage._copy_e18b50ad06c684(value_173, True)
                    value_175 = _Cell(value_174)
                    return value_172(value_175)
                return _Function(unit_e027055a89dc.fn____npm_cache_packages_e149b34141797f1bdf_77cef8c982, invoke, clone, state._function_code(unit_e027055a89dc.fn____npm_cache_packages_e149b34141797f1bdf_77cef8c982), (state, capture0,))
            value_176 = value_172(value_171)
            value_177 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(s) => convertSchema(s, ctx)", False, True, value_176, True)
            value_178 = _Cell(value_177)
            value_179 = _Vector([value_178], 1)
            local_t2p_l972_aad8dd7193_179 = _Cell(value_179)
            value_181 = local_t2p_l972_aad8dd7193_179
            value_182 = value_181
            value_183 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_167, value_168, value_169, value_182, True)
            value_184 = value_183
            value_185 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_154, value_184, True)
            value_186 = local_t2p_l968_65a52202e9_152
            value_187 = state.global____npm_cache_packages_e149b34141797f1bdf_d538e77588
            value_187 = value_187._value if not value_187._state else value_187.get()
            value_188 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_187, "z", True)
            local_t2p_l973_88efa1536a_188 = value_188
            value_190 = local_t2p_l973_88efa1536a_188
            value_191 = "union"
            value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_191,))
            value_193 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_190, value_192, True)
            local_t2p_l974_6c445a6902_193 = value_193
            value_195 = local_t2p_l973_88efa1536a_188
            value_196 = local_t2p_l974_6c445a6902_193
            value_197 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_195, value_196, True)
            local_t2p_l975_343ca477a0_197 = value_197
            value_199 = local_t2p_l975_343ca477a0_197
            value_200 = local_t2p_l973_88efa1536a_188
            value_201 = local_t2p_l974_6c445a6902_193
            value_202 = local_t2p_l967_d5ebaad8cd_150
            value_203 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_202, True)
            value_204 = _Cell(value_203)
            value_205 = _Vector([value_204], 1)
            local_t2p_l976_f1addb610b_205 = _Cell(value_205)
            value_207 = local_t2p_l976_f1addb610b_205
            value_208 = value_207
            value_209 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_199, value_200, value_201, value_208, True)
            value_210 = value_209
            value_211 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_186, value_210, True)
            value_212 = local_t2p_l948_6a49b6293e_8
            value_213 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_212, True)
            value_214 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_213, True)
            if value_214:
                def value_216():
                    nonlocal local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                    value_217 = state.global____npm_cache_packages_e149b34141797f1bdf_d538e77588
                    value_217 = value_217._value if not value_217._state else value_217.get()
                    value_218 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_217, "z", True)
                    local_t2p_l977_5ddcbbd744_218 = value_218
                    value_220 = local_t2p_l977_5ddcbbd744_218
                    value_221 = "intersection"
                    value_222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_221,))
                    value_223 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_220, value_222, True)
                    local_t2p_l978_83591d0c96_223 = value_223
                    value_225 = local_t2p_l977_5ddcbbd744_218
                    value_226 = local_t2p_l978_83591d0c96_223
                    value_227 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_225, value_226, True)
                    local_t2p_l979_34bd622c05_227 = value_227
                    value_229 = local_t2p_l979_34bd622c05_227
                    value_230 = local_t2p_l977_5ddcbbd744_218
                    value_231 = local_t2p_l978_83591d0c96_223
                    value_232 = local_t2p_l947_dfaeb78d22_6
                    value_233 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_232, True)
                    value_234 = _Cell(value_233)
                    value_235 = local_t2p_l968_65a52202e9_152
                    value_236 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_235, True)
                    value_237 = _Cell(value_236)
                    value_238 = _Vector([value_234, value_237], 2)
                    local_t2p_l980_a8ab78fe8b_238 = _Cell(value_238)
                    value_240 = local_t2p_l980_a8ab78fe8b_238
                    value_241 = value_240
                    value_242 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_229, value_230, value_231, value_241, True)
                    value_243 = value_242
                    return value_243
                value_244 = value_216()
                value_215 = value_244
            else:
                value_245 = local_t2p_l968_65a52202e9_152
                value_246 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_245, True)
                value_215 = value_246
            local_t2p_l981_fdcc19d9fb_246 = value_215
            value_248 = local_t2p_l947_dfaeb78d22_6
            value_249 = local_t2p_l981_fdcc19d9fb_246
            value_250 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_248, value_249, True)
            value_251 = local_t2p_l981_fdcc19d9fb_246
            value_252 = value_251
            value_253 = value_252
        else:
            pass
        value_254 = local_t2p_l945_8ae1cd3c16_3
        value_255 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_254, "oneOf", True)
        local_t2p_l982_9f3ce3e41f_255 = value_255
        value_257 = local_t2p_l982_9f3ce3e41f_255
        value_258 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_257, True)
        if value_258:
            value_260 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
            local_t2p_l983_a39571ced0_260 = value_260
            value_262 = local_t2p_l983_a39571ced0_260
            value_263 = "isArray"
            value_264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_263,))
            value_265 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_262, value_264, True)
            local_t2p_l984_4cbc439eff_265 = value_265
            value_267 = local_t2p_l983_a39571ced0_260
            value_268 = local_t2p_l984_4cbc439eff_265
            value_269 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_267, value_268, True)
            local_t2p_l985_b7ab385b8e_269 = value_269
            value_271 = local_t2p_l985_b7ab385b8e_269
            value_272 = local_t2p_l983_a39571ced0_260
            value_273 = local_t2p_l984_4cbc439eff_265
            value_274 = local_t2p_l945_8ae1cd3c16_3
            value_275 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_274, "oneOf", True)
            value_276 = _Cell(value_275)
            value_277 = _Vector([value_276], 1)
            local_t2p_l986_7abf4359b2_277 = _Cell(value_277)
            value_279 = local_t2p_l986_7abf4359b2_277
            value_280 = value_279
            value_281 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_271, value_272, value_273, value_280, True)
            value_282 = value_281
            value_259 = value_282
        else:
            value_283 = local_t2p_l982_9f3ce3e41f_255
            value_259 = value_283
        value_284 = value_259
        value_285 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_284, True)
        if value_285:
            value_286 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "options", False, True)
            local_t2p_l987_128bf4d0e4_286 = value_286
            value_288 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "oneOfUnion", False, True)
            local_t2p_l988_22dce53925_288 = value_288
            value_290 = local_t2p_l987_128bf4d0e4_286
            value_291 = local_t2p_l945_8ae1cd3c16_3
            value_292 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_291, "oneOf", True)
            local_t2p_l989_7163d6439f_292 = value_292
            value_294 = local_t2p_l989_7163d6439f_292
            value_295 = "map"
            value_296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_295,))
            value_297 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_294, value_296, True)
            local_t2p_l990_71e5d6f3a1_297 = value_297
            value_299 = local_t2p_l989_7163d6439f_292
            value_300 = local_t2p_l990_71e5d6f3a1_297
            value_301 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_299, value_300, True)
            local_t2p_l991_c63456b38a_301 = value_301
            value_303 = local_t2p_l991_c63456b38a_301
            value_304 = local_t2p_l989_7163d6439f_292
            value_305 = local_t2p_l990_71e5d6f3a1_297
            value_306 = local_t2p_l946_98d75d0a2a_4
            value_307 = _Cell(value_306)
            def value_308(capture0):
                def invoke(argument1, argument2, argument3, argument4):
                    return unit_7295bc8043cf.fn____npm_cache_packages_e149b34141797f1bdf_1368ce8c6c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                def clone():
                    value_309 = capture0._value if not capture0._state else capture0.get()
                    value_310 = _storage._copy_e18b50ad06c684(value_309, True)
                    value_311 = _Cell(value_310)
                    return value_308(value_311)
                return _Function(unit_7295bc8043cf.fn____npm_cache_packages_e149b34141797f1bdf_1368ce8c6c, invoke, clone, state._function_code(unit_7295bc8043cf.fn____npm_cache_packages_e149b34141797f1bdf_1368ce8c6c), (state, capture0,))
            value_312 = value_308(value_307)
            value_313 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(s) => convertSchema(s, ctx)", False, True, value_312, True)
            value_314 = _Cell(value_313)
            value_315 = _Vector([value_314], 1)
            local_t2p_l992_84ffb169fd_315 = _Cell(value_315)
            value_317 = local_t2p_l992_84ffb169fd_315
            value_318 = value_317
            value_319 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_303, value_304, value_305, value_318, True)
            value_320 = value_319
            value_321 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_290, value_320, True)
            value_322 = local_t2p_l988_22dce53925_288
            value_323 = state.global____npm_cache_packages_e149b34141797f1bdf_d538e77588
            value_323 = value_323._value if not value_323._state else value_323.get()
            value_324 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_323, "z", True)
            local_t2p_l993_41c02d6681_324 = value_324
            value_326 = local_t2p_l993_41c02d6681_324
            value_327 = "xor"
            value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_327,))
            value_329 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_326, value_328, True)
            local_t2p_l994_e408dcbc06_329 = value_329
            value_331 = local_t2p_l993_41c02d6681_324
            value_332 = local_t2p_l994_e408dcbc06_329
            value_333 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_331, value_332, True)
            local_t2p_l995_e0740b51c7_333 = value_333
            value_335 = local_t2p_l995_e0740b51c7_333
            value_336 = local_t2p_l993_41c02d6681_324
            value_337 = local_t2p_l994_e408dcbc06_329
            value_338 = local_t2p_l987_128bf4d0e4_286
            value_339 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_338, True)
            value_340 = _Cell(value_339)
            value_341 = _Vector([value_340], 1)
            local_t2p_l996_fe74c5e2ac_341 = _Cell(value_341)
            value_343 = local_t2p_l996_fe74c5e2ac_341
            value_344 = value_343
            value_345 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_335, value_336, value_337, value_344, True)
            value_346 = value_345
            value_347 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_322, value_346, True)
            value_348 = local_t2p_l948_6a49b6293e_8
            value_349 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_348, True)
            value_350 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_349, True)
            if value_350:
                def value_352():
                    nonlocal local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                    value_353 = state.global____npm_cache_packages_e149b34141797f1bdf_d538e77588
                    value_353 = value_353._value if not value_353._state else value_353.get()
                    value_354 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_353, "z", True)
                    local_t2p_l997_2b492acdb8_354 = value_354
                    value_356 = local_t2p_l997_2b492acdb8_354
                    value_357 = "intersection"
                    value_358 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_357,))
                    value_359 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_356, value_358, True)
                    local_t2p_l998_cf72a4614e_359 = value_359
                    value_361 = local_t2p_l997_2b492acdb8_354
                    value_362 = local_t2p_l998_cf72a4614e_359
                    value_363 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_361, value_362, True)
                    local_t2p_l999_3cd42adecc_363 = value_363
                    value_365 = local_t2p_l999_3cd42adecc_363
                    value_366 = local_t2p_l997_2b492acdb8_354
                    value_367 = local_t2p_l998_cf72a4614e_359
                    value_368 = local_t2p_l947_dfaeb78d22_6
                    value_369 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_368, True)
                    value_370 = _Cell(value_369)
                    value_371 = local_t2p_l988_22dce53925_288
                    value_372 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_371, True)
                    value_373 = _Cell(value_372)
                    value_374 = _Vector([value_370, value_373], 2)
                    local_t2p_l1000_690feb8b54_374 = _Cell(value_374)
                    value_376 = local_t2p_l1000_690feb8b54_374
                    value_377 = value_376
                    value_378 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_365, value_366, value_367, value_377, True)
                    value_379 = value_378
                    return value_379
                value_380 = value_352()
                value_351 = value_380
            else:
                value_381 = local_t2p_l988_22dce53925_288
                value_382 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_381, True)
                value_351 = value_382
            local_t2p_l1001_6a48753693_382 = value_351
            value_384 = local_t2p_l947_dfaeb78d22_6
            value_385 = local_t2p_l1001_6a48753693_382
            value_386 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_384, value_385, True)
            value_387 = local_t2p_l1001_6a48753693_382
            value_388 = value_387
            value_389 = value_388
        else:
            pass
        value_390 = local_t2p_l945_8ae1cd3c16_3
        value_391 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_390, "allOf", True)
        local_t2p_l1002_a29de88e82_391 = value_391
        value_393 = local_t2p_l1002_a29de88e82_391
        value_394 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_393, True)
        if value_394:
            value_396 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
            local_t2p_l1003_db9667e87b_396 = value_396
            value_398 = local_t2p_l1003_db9667e87b_396
            value_399 = "isArray"
            value_400 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_399,))
            value_401 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_398, value_400, True)
            local_t2p_l1004_c427ada3bf_401 = value_401
            value_403 = local_t2p_l1003_db9667e87b_396
            value_404 = local_t2p_l1004_c427ada3bf_401
            value_405 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_403, value_404, True)
            local_t2p_l1005_b9cccd6e93_405 = value_405
            value_407 = local_t2p_l1005_b9cccd6e93_405
            value_408 = local_t2p_l1003_db9667e87b_396
            value_409 = local_t2p_l1004_c427ada3bf_401
            value_410 = local_t2p_l945_8ae1cd3c16_3
            value_411 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_410, "allOf", True)
            value_412 = _Cell(value_411)
            value_413 = _Vector([value_412], 1)
            local_t2p_l1006_14395d4aad_413 = _Cell(value_413)
            value_415 = local_t2p_l1006_14395d4aad_413
            value_416 = value_415
            value_417 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_407, value_408, value_409, value_416, True)
            value_418 = value_417
            value_395 = value_418
        else:
            value_419 = local_t2p_l1002_a29de88e82_391
            value_395 = value_419
        value_420 = value_395
        value_421 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_420, True)
        if value_421:
            value_422 = local_t2p_l945_8ae1cd3c16_3
            value_423 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_422, "allOf", True)
            value_424 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_423, "length", True)
            value_425 = 0.0
            value_426 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_425,))
            value_427 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_424, value_426, True)
            value_428 = value_427
            value_429 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_428,))
            value_430 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_429, True)
            if value_430:
                value_431 = local_t2p_l948_6a49b6293e_8
                value_432 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_431, True)
                value_433 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_432, True)
                if value_433:
                    value_435 = local_t2p_l947_dfaeb78d22_6
                    value_436 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_435, True)
                    value_434 = value_436
                else:
                    def value_437():
                        nonlocal local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                        value_438 = state.global____npm_cache_packages_e149b34141797f1bdf_d538e77588
                        value_438 = value_438._value if not value_438._state else value_438.get()
                        value_439 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_438, "z", True)
                        local_t2p_l1007_cf393ce8a8_439 = value_439
                        value_441 = local_t2p_l1007_cf393ce8a8_439
                        value_442 = "any"
                        value_443 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_442,))
                        value_444 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_441, value_443, True)
                        local_t2p_l1008_bf0a245b94_444 = value_444
                        value_446 = local_t2p_l1007_cf393ce8a8_439
                        value_447 = local_t2p_l1008_bf0a245b94_444
                        value_448 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_446, value_447, True)
                        local_t2p_l1009_59750beb02_448 = value_448
                        value_450 = local_t2p_l1009_59750beb02_448
                        value_451 = local_t2p_l1007_cf393ce8a8_439
                        value_452 = local_t2p_l1008_bf0a245b94_444
                        value_453 = _Vector([], 0)
                        local_t2p_l1010_9d06159309_453 = _Cell(value_453)
                        value_455 = local_t2p_l1010_9d06159309_453
                        value_456 = value_455
                        value_457 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_450, value_451, value_452, value_456, True)
                        value_458 = value_457
                        return value_458
                    value_459 = value_437()
                    value_434 = value_459
                local_t2p_l1011_0b8148a55f_459 = value_434
                value_461 = local_t2p_l947_dfaeb78d22_6
                value_462 = local_t2p_l1011_0b8148a55f_459
                value_463 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_461, value_462, True)
                value_464 = local_t2p_l1011_0b8148a55f_459
                value_465 = value_464
                value_466 = value_465
            else:
                value_467 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", True, True)
                local_t2p_l1012_d9641f60b9_467 = value_467
                value_469 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "startIdx", False, True)
                local_t2p_l1013_78f7c393d1_469 = value_469
                value_471 = local_t2p_l1012_d9641f60b9_467
                value_472 = local_t2p_l948_6a49b6293e_8
                value_473 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_472, True)
                value_474 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_473, True)
                if value_474:
                    value_476 = local_t2p_l947_dfaeb78d22_6
                    value_477 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_476, True)
                    value_475 = value_477
                else:
                    def value_478():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_478()
                        return _Function(unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee, invoke, clone, state._function_code(unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee), (state, ))
                    value_479 = value_478()
                    value_480 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:32198", "convertSchema", 2.0, "function convertSchema(schema, ctx) {\n    if (typeof schema === \"boolean\") {\n        return schema ? z.any() : z.never();\n    }\n    // Convert base schema first (ignoring composition keywords)\n    let baseSchema = convertBaseSchema(schema, ctx);\n    const hasExplicitType = schema.type || schema.enum !== undefined || schema.const !== undefined;\n    // Process composition keywords LAST (they can appear together)\n    // Handle anyOf - wrap base schema with union\n    if (schema.anyOf && Array.isArray(schema.anyOf)) {\n        const options = schema.anyOf.map((s) => convertSchema(s, ctx));\n        const anyOfUnion = z.union(options);\n        baseSchema = hasExplicitType ? z.intersection(baseSchema, anyOfUnion) : anyOfUnion;\n    }\n    // Handle oneOf - exclusive union (exactly one must match)\n    if (schema.oneOf && Array.isArray(schema.oneOf)) {\n        const options = schema.oneOf.map((s) => convertSchema(s, ctx));\n        const oneOfUnion = z.xor(options);\n        baseSchema = hasExplicitType ? z.intersection(baseSchema, oneOfUnion) : oneOfUnion;\n    }\n    // Handle allOf - wrap base schema with intersection\n    if (schema.allOf && Array.isArray(schema.allOf)) {\n        if (schema.allOf.length === 0) {\n            baseSchema = hasExplicitType ? baseSchema : z.any();\n        }\n        else {\n            let result = hasExplicitType ? baseSchema : convertSchema(schema.allOf[0], ctx);\n            const startIdx = hasExplicitType ? 0 : 1;\n            for (let i = startIdx; i < schema.allOf.length; i++) {\n                result = z.intersection(result, convertSchema(schema.allOf[i], ctx));\n            }\n            baseSchema = result;\n        }\n    }\n    // Handle nullable (OpenAPI 3.0)\n    if (schema.nullable === true && ctx.version === \"openapi-3.0\") {\n        baseSchema = z.nullable(baseSchema);\n    }\n    // Handle readOnly\n    if (schema.readOnly === true) {\n        baseSchema = z.readonly(baseSchema);\n    }\n    // Apply `default` so it wraps the fully-composed schema. This ensures `parse(undefined) -> default` works regardless of which branch of `convertBaseSchema` produced the inner schema (enum/const/not/typed/etc.).\n    if (schema.default !== undefined) {\n        baseSchema = baseSchema.default(schema.default);\n    }\n    // Collect non-description annotation metadata into the user-supplied registry. Description is handled separately below via `.describe()` to preserve the contract that `schema.description` reads from globalRegistry.\n    const extraMeta = {};\n    const coreMetadataKeys = [\"$id\", \"id\", \"$comment\", \"$anchor\", \"$vocabulary\", \"$dynamicRef\", \"$dynamicAnchor\"];\n    for (const key of coreMetadataKeys) {\n        if (key in schema) {\n            extraMeta[key] = schema[key];\n        }\n    }\n    const contentMetadataKeys = [\"contentEncoding\", \"contentMediaType\", \"contentSchema\"];\n    for (const key of contentMetadataKeys) {\n        if (key in schema) {\n            extraMeta[key] = schema[key];\n        }\n    }\n    // `propertyNames` and `contains` are enforced by a guard, which `toJSONSchema` cannot infer, so the original keyword is carried as metadata to keep the round-trip lossless. Only where it was actually applied: on any other type it is inert, and on a `$ref` the metadata would land on the target every reference shares. A carried subschema is copied verbatim while the root `$defs` stay behind, so one holding a `$ref` is dropped rather than emitted as a dangling reference.\n    if (schema.type === \"object\" && schema.$ref === undefined) {\n        if (schema.propertyNames !== undefined && !containsRef(schema.propertyNames)) {\n            extraMeta.propertyNames = schema.propertyNames;\n        }\n        for (const key of [\"minProperties\", \"maxProperties\"]) {\n            if (schema[key] !== undefined)\n                extraMeta[key] = schema[key];\n        }\n    }\n    if (schema.type === \"array\" && schema.$ref === undefined) {\n        if (schema.contains !== undefined && !containsRef(schema.contains)) {\n            extraMeta.contains = schema.contains;\n        }\n        for (const key of [\"uniqueItems\", \"minContains\", \"maxContains\"]) {\n            if (schema[key] !== undefined)\n                extraMeta[key] = schema[key];\n        }\n    }\n    for (const key of Object.keys(schema)) {\n        if (!RECOGNIZED_KEYS.has(key)) {\n            assignProp(extraMeta, key, schema[key]);\n        }\n    }\n    if (Object.keys(extraMeta).length > 0) {\n        ctx.registry.add(baseSchema, extraMeta);\n    }\n    // Apply description last. `.describe()` clones the schema and sets `_zod.parent` on the clone, so registry lookups on the returned reference still resolve `extraMeta` via parent inheritance.\n    if (schema.description) {\n        baseSchema = baseSchema.describe(schema.description);\n    }\n    return baseSchema;\n}", True, True, value_479, True)
                    value_481 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    def value_482():
                        nonlocal local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                        value_483 = local_t2p_l945_8ae1cd3c16_3
                        value_484 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_483, "allOf", True)
                        value_485 = 0.0
                        value_486 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_485,))
                        value_487 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_484, value_486, True)
                        value_488 = _Cell(value_487)
                        value_489 = local_t2p_l946_98d75d0a2a_4
                        value_490 = _Cell(value_489)
                        value_491 = _Vector([value_488, value_490], 2)
                        local_t2p_l1014_c613cca9a6_491 = _Cell(value_491)
                        value_493 = local_t2p_l1014_c613cca9a6_491
                        value_494 = value_493
                        return value_494
                    value_495 = value_482()
                    value_496 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_480, value_481, value_495, "convertSchema", True, True)
                    value_475 = value_496
                value_497 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_471, value_475, True)
                value_498 = local_t2p_l1013_78f7c393d1_469
                value_499 = local_t2p_l948_6a49b6293e_8
                value_500 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_499, True)
                value_501 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_500, True)
                if value_501:
                    value_503 = 0.0
                    value_504 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_503,))
                    value_502 = value_504
                else:
                    value_505 = 1.0
                    value_506 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_505,))
                    value_502 = value_506
                value_507 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_498, value_502, True)
                value_508 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", True, True)
                local_t2p_l1015_0e45ce844a_508 = _Cell(value_508)
                value_510 = local_t2p_l1015_0e45ce844a_508._value if not local_t2p_l1015_0e45ce844a_508._state else local_t2p_l1015_0e45ce844a_508.get()
                value_511 = local_t2p_l1013_78f7c393d1_469
                value_512 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_511, True)
                value_513 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_510, value_512, True)
                value_514 = local_t2p_l1015_0e45ce844a_508._value if not local_t2p_l1015_0e45ce844a_508._state else local_t2p_l1015_0e45ce844a_508.get()
                value_515 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_514, True)
                local_t2p_l1015_0e45ce844a_508._value = value_515
                local_t2p_l1015_0e45ce844a_508._state = 0
                while True:
                    value_516 = local_t2p_l1015_0e45ce844a_508._value if not local_t2p_l1015_0e45ce844a_508._state else local_t2p_l1015_0e45ce844a_508.get()
                    value_517 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_516, True)
                    value_518 = local_t2p_l945_8ae1cd3c16_3
                    value_519 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_518, "allOf", True)
                    value_520 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_519, "length", True)
                    value_521 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_517, value_520, "Lt", True)
                    value_522 = value_521
                    value_523 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_522,))
                    value_524 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_523, True)
                    value_525 = value_524
                    if not value_525:
                        break
                    try:
                        def value_526():
                            nonlocal local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                            value_527 = state.global____npm_cache_packages_e149b34141797f1bdf_d538e77588
                            value_527 = value_527._value if not value_527._state else value_527.get()
                            value_528 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_527, "z", True)
                            local_t2p_l1016_c31e294762_528 = value_528
                            value_530 = local_t2p_l1016_c31e294762_528
                            value_531 = "intersection"
                            value_532 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_531,))
                            value_533 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_530, value_532, True)
                            local_t2p_l1017_9476119c8e_533 = value_533
                            value_535 = local_t2p_l1016_c31e294762_528
                            value_536 = local_t2p_l1017_9476119c8e_533
                            value_537 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_535, value_536, True)
                            local_t2p_l1018_14cb2ba68c_537 = value_537
                            value_539 = local_t2p_l1018_14cb2ba68c_537
                            value_540 = local_t2p_l1016_c31e294762_528
                            value_541 = local_t2p_l1017_9476119c8e_533
                            value_542 = local_t2p_l1012_d9641f60b9_467
                            value_543 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_542, True)
                            value_544 = _Cell(value_543)
                            def value_545():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_545()
                                return _Function(unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee, invoke, clone, state._function_code(unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee), (state, ))
                            value_546 = value_545()
                            value_547 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:32198", "convertSchema", 2.0, "function convertSchema(schema, ctx) {\n    if (typeof schema === \"boolean\") {\n        return schema ? z.any() : z.never();\n    }\n    // Convert base schema first (ignoring composition keywords)\n    let baseSchema = convertBaseSchema(schema, ctx);\n    const hasExplicitType = schema.type || schema.enum !== undefined || schema.const !== undefined;\n    // Process composition keywords LAST (they can appear together)\n    // Handle anyOf - wrap base schema with union\n    if (schema.anyOf && Array.isArray(schema.anyOf)) {\n        const options = schema.anyOf.map((s) => convertSchema(s, ctx));\n        const anyOfUnion = z.union(options);\n        baseSchema = hasExplicitType ? z.intersection(baseSchema, anyOfUnion) : anyOfUnion;\n    }\n    // Handle oneOf - exclusive union (exactly one must match)\n    if (schema.oneOf && Array.isArray(schema.oneOf)) {\n        const options = schema.oneOf.map((s) => convertSchema(s, ctx));\n        const oneOfUnion = z.xor(options);\n        baseSchema = hasExplicitType ? z.intersection(baseSchema, oneOfUnion) : oneOfUnion;\n    }\n    // Handle allOf - wrap base schema with intersection\n    if (schema.allOf && Array.isArray(schema.allOf)) {\n        if (schema.allOf.length === 0) {\n            baseSchema = hasExplicitType ? baseSchema : z.any();\n        }\n        else {\n            let result = hasExplicitType ? baseSchema : convertSchema(schema.allOf[0], ctx);\n            const startIdx = hasExplicitType ? 0 : 1;\n            for (let i = startIdx; i < schema.allOf.length; i++) {\n                result = z.intersection(result, convertSchema(schema.allOf[i], ctx));\n            }\n            baseSchema = result;\n        }\n    }\n    // Handle nullable (OpenAPI 3.0)\n    if (schema.nullable === true && ctx.version === \"openapi-3.0\") {\n        baseSchema = z.nullable(baseSchema);\n    }\n    // Handle readOnly\n    if (schema.readOnly === true) {\n        baseSchema = z.readonly(baseSchema);\n    }\n    // Apply `default` so it wraps the fully-composed schema. This ensures `parse(undefined) -> default` works regardless of which branch of `convertBaseSchema` produced the inner schema (enum/const/not/typed/etc.).\n    if (schema.default !== undefined) {\n        baseSchema = baseSchema.default(schema.default);\n    }\n    // Collect non-description annotation metadata into the user-supplied registry. Description is handled separately below via `.describe()` to preserve the contract that `schema.description` reads from globalRegistry.\n    const extraMeta = {};\n    const coreMetadataKeys = [\"$id\", \"id\", \"$comment\", \"$anchor\", \"$vocabulary\", \"$dynamicRef\", \"$dynamicAnchor\"];\n    for (const key of coreMetadataKeys) {\n        if (key in schema) {\n            extraMeta[key] = schema[key];\n        }\n    }\n    const contentMetadataKeys = [\"contentEncoding\", \"contentMediaType\", \"contentSchema\"];\n    for (const key of contentMetadataKeys) {\n        if (key in schema) {\n            extraMeta[key] = schema[key];\n        }\n    }\n    // `propertyNames` and `contains` are enforced by a guard, which `toJSONSchema` cannot infer, so the original keyword is carried as metadata to keep the round-trip lossless. Only where it was actually applied: on any other type it is inert, and on a `$ref` the metadata would land on the target every reference shares. A carried subschema is copied verbatim while the root `$defs` stay behind, so one holding a `$ref` is dropped rather than emitted as a dangling reference.\n    if (schema.type === \"object\" && schema.$ref === undefined) {\n        if (schema.propertyNames !== undefined && !containsRef(schema.propertyNames)) {\n            extraMeta.propertyNames = schema.propertyNames;\n        }\n        for (const key of [\"minProperties\", \"maxProperties\"]) {\n            if (schema[key] !== undefined)\n                extraMeta[key] = schema[key];\n        }\n    }\n    if (schema.type === \"array\" && schema.$ref === undefined) {\n        if (schema.contains !== undefined && !containsRef(schema.contains)) {\n            extraMeta.contains = schema.contains;\n        }\n        for (const key of [\"uniqueItems\", \"minContains\", \"maxContains\"]) {\n            if (schema[key] !== undefined)\n                extraMeta[key] = schema[key];\n        }\n    }\n    for (const key of Object.keys(schema)) {\n        if (!RECOGNIZED_KEYS.has(key)) {\n            assignProp(extraMeta, key, schema[key]);\n        }\n    }\n    if (Object.keys(extraMeta).length > 0) {\n        ctx.registry.add(baseSchema, extraMeta);\n    }\n    // Apply description last. `.describe()` clones the schema and sets `_zod.parent` on the clone, so registry lookups on the returned reference still resolve `extraMeta` via parent inheritance.\n    if (schema.description) {\n        baseSchema = baseSchema.describe(schema.description);\n    }\n    return baseSchema;\n}", True, True, value_546, True)
                            value_548 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_549 = local_t2p_l945_8ae1cd3c16_3
                            value_550 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_549, "allOf", True)
                            value_551 = local_t2p_l1015_0e45ce844a_508._value if not local_t2p_l1015_0e45ce844a_508._state else local_t2p_l1015_0e45ce844a_508.get()
                            value_552 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_551, True)
                            value_553 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_550, value_552, True)
                            value_554 = _Cell(value_553)
                            value_555 = local_t2p_l946_98d75d0a2a_4
                            value_556 = _Cell(value_555)
                            value_557 = _Vector([value_554, value_556], 2)
                            local_t2p_l1019_ac9ed1027f_557 = _Cell(value_557)
                            value_559 = local_t2p_l1019_ac9ed1027f_557
                            value_560 = value_559
                            value_561 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_547, value_548, value_560, "convertSchema", True, True)
                            value_562 = _Cell(value_561)
                            value_563 = _Vector([value_544, value_562], 2)
                            local_t2p_l1020_1030a3f7bd_563 = _Cell(value_563)
                            value_565 = local_t2p_l1020_1030a3f7bd_563
                            value_566 = value_565
                            value_567 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_539, value_540, value_541, value_566, True)
                            value_568 = value_567
                            local_t2p_l1021_4bcb4f8976_568 = value_568
                            value_570 = local_t2p_l1012_d9641f60b9_467
                            value_571 = local_t2p_l1021_4bcb4f8976_568
                            value_572 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_570, value_571, True)
                            value_573 = local_t2p_l1021_4bcb4f8976_568
                            value_574 = value_573
                            value_575 = value_574
                        value_526()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_576():
                            nonlocal local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                            value_577 = local_t2p_l1015_0e45ce844a_508._value if not local_t2p_l1015_0e45ce844a_508._state else local_t2p_l1015_0e45ce844a_508.get()
                            value_578 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_577, True)
                            local_t2p_l1015_0e45ce844a_508._value = value_578
                            local_t2p_l1015_0e45ce844a_508._state = 0
                            value_579 = local_t2p_l1015_0e45ce844a_508._value if not local_t2p_l1015_0e45ce844a_508._state else local_t2p_l1015_0e45ce844a_508.get()
                            value_580 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_579, "i", True)
                            value_581 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_580, True)
                            local_t2p_l1022_a0269abee9_581 = value_581
                            value_583 = local_t2p_l1022_a0269abee9_581
                            value_584 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_583, 1.0, True)
                            local_t2p_l1023_c295018892_584 = value_584
                            value_586 = local_t2p_l1015_0e45ce844a_508._value if not local_t2p_l1015_0e45ce844a_508._state else local_t2p_l1015_0e45ce844a_508.get()
                            value_587 = local_t2p_l1023_c295018892_584
                            value_588 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_586, value_587, True)
                            value_589 = local_t2p_l1022_a0269abee9_581
                            value_590 = value_589
                        value_576()
                    except _Continue:
                        continue
                    except _Break:
                        break
                def value_591():
                    nonlocal local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                    value_592 = local_t2p_l1012_d9641f60b9_467
                    value_593 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_592, True)
                    local_t2p_l1024_b77f686448_593 = value_593
                    value_595 = local_t2p_l947_dfaeb78d22_6
                    value_596 = local_t2p_l1024_b77f686448_593
                    value_597 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_595, value_596, True)
                    value_598 = local_t2p_l1024_b77f686448_593
                    value_599 = value_598
                    return value_599
                value_600 = value_591()
                value_601 = value_600
        else:
            pass
        value_602 = local_t2p_l945_8ae1cd3c16_3
        value_603 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_602, "nullable", True)
        value_604 = True
        value_605 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_604,))
        value_606 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_603, value_605, True)
        value_607 = value_606
        value_608 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_607,))
        local_t2p_l1025_d9659c70bd_608 = value_608
        value_610 = local_t2p_l1025_d9659c70bd_608
        value_611 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_610, True)
        if value_611:
            value_613 = local_t2p_l946_98d75d0a2a_4
            value_614 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_613, "version", True)
            value_615 = "openapi-3.0"
            value_616 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_615,))
            value_617 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_614, value_616, True)
            value_618 = value_617
            value_619 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_618,))
            value_612 = value_619
        else:
            value_620 = local_t2p_l1025_d9659c70bd_608
            value_612 = value_620
        value_621 = value_612
        value_622 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_621, True)
        if value_622:
            value_623 = state.global____npm_cache_packages_e149b34141797f1bdf_d538e77588
            value_623 = value_623._value if not value_623._state else value_623.get()
            value_624 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_623, "z", True)
            local_t2p_l1026_e9986fd524_624 = value_624
            value_626 = local_t2p_l1026_e9986fd524_624
            value_627 = "nullable"
            value_628 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_627,))
            value_629 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_626, value_628, True)
            local_t2p_l1027_13f322c0dc_629 = value_629
            value_631 = local_t2p_l1026_e9986fd524_624
            value_632 = local_t2p_l1027_13f322c0dc_629
            value_633 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_631, value_632, True)
            local_t2p_l1028_479a90378c_633 = value_633
            value_635 = local_t2p_l1028_479a90378c_633
            value_636 = local_t2p_l1026_e9986fd524_624
            value_637 = local_t2p_l1027_13f322c0dc_629
            def value_638():
                nonlocal local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                value_639 = local_t2p_l947_dfaeb78d22_6
                value_640 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_639, True)
                value_641 = _Cell(value_640)
                value_642 = _Vector([value_641], 1)
                local_t2p_l1029_2426763fb3_642 = _Cell(value_642)
                value_644 = local_t2p_l1029_2426763fb3_642
                value_645 = value_644
                return value_645
            value_646 = value_638()
            value_647 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_635, value_636, value_637, value_646, True)
            value_648 = value_647
            local_t2p_l1030_27ce635381_648 = value_648
            value_650 = local_t2p_l947_dfaeb78d22_6
            value_651 = local_t2p_l1030_27ce635381_648
            value_652 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_650, value_651, True)
            value_653 = local_t2p_l1030_27ce635381_648
            value_654 = value_653
            value_655 = value_654
        else:
            pass
        value_656 = local_t2p_l945_8ae1cd3c16_3
        value_657 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_656, "readOnly", True)
        value_658 = True
        value_659 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_658,))
        value_660 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_657, value_659, True)
        value_661 = value_660
        value_662 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_661,))
        value_663 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_662, True)
        if value_663:
            value_664 = state.global____npm_cache_packages_e149b34141797f1bdf_d538e77588
            value_664 = value_664._value if not value_664._state else value_664.get()
            value_665 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_664, "z", True)
            local_t2p_l1031_6529ea265b_665 = value_665
            value_667 = local_t2p_l1031_6529ea265b_665
            value_668 = "readonly"
            value_669 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_668,))
            value_670 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_667, value_669, True)
            local_t2p_l1032_ef2c76b35d_670 = value_670
            value_672 = local_t2p_l1031_6529ea265b_665
            value_673 = local_t2p_l1032_ef2c76b35d_670
            value_674 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_672, value_673, True)
            local_t2p_l1033_2226c52d3e_674 = value_674
            value_676 = local_t2p_l1033_2226c52d3e_674
            value_677 = local_t2p_l1031_6529ea265b_665
            value_678 = local_t2p_l1032_ef2c76b35d_670
            def value_679():
                nonlocal local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                value_680 = local_t2p_l947_dfaeb78d22_6
                value_681 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_680, True)
                value_682 = _Cell(value_681)
                value_683 = _Vector([value_682], 1)
                local_t2p_l1034_89709077ed_683 = _Cell(value_683)
                value_685 = local_t2p_l1034_89709077ed_683
                value_686 = value_685
                return value_686
            value_687 = value_679()
            value_688 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_676, value_677, value_678, value_687, True)
            value_689 = value_688
            local_t2p_l1035_96afe2a29e_689 = value_689
            value_691 = local_t2p_l947_dfaeb78d22_6
            value_692 = local_t2p_l1035_96afe2a29e_689
            value_693 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_691, value_692, True)
            value_694 = local_t2p_l1035_96afe2a29e_689
            value_695 = value_694
            value_696 = value_695
        else:
            pass
        value_697 = local_t2p_l945_8ae1cd3c16_3
        value_698 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_697, "default", True)
        value_699 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_700 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_698, value_699, True)
        value_701 = not (value_700)
        value_702 = value_701
        value_703 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_702,))
        value_704 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_703, True)
        if value_704:
            value_705 = local_t2p_l947_dfaeb78d22_6
            value_706 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_705, True)
            local_t2p_l1036_fc230e2556_706 = value_706
            value_708 = local_t2p_l1036_fc230e2556_706
            value_709 = "default"
            value_710 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_709,))
            value_711 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_708, value_710, True)
            local_t2p_l1037_810c09e7d3_711 = value_711
            value_713 = local_t2p_l1036_fc230e2556_706
            value_714 = local_t2p_l1037_810c09e7d3_711
            value_715 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_713, value_714, True)
            local_t2p_l1038_e517f62b16_715 = value_715
            value_717 = local_t2p_l1038_e517f62b16_715
            value_718 = local_t2p_l1036_fc230e2556_706
            value_719 = local_t2p_l1037_810c09e7d3_711
            def value_720():
                nonlocal local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                value_721 = local_t2p_l945_8ae1cd3c16_3
                value_722 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_721, "default", True)
                value_723 = _Cell(value_722)
                value_724 = _Vector([value_723], 1)
                local_t2p_l1039_1785849b0e_724 = _Cell(value_724)
                value_726 = local_t2p_l1039_1785849b0e_724
                value_727 = value_726
                return value_727
            value_728 = value_720()
            value_729 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_717, value_718, value_719, value_728, True)
            value_730 = value_729
            local_t2p_l1040_4a3a623d6b_730 = value_730
            value_732 = local_t2p_l947_dfaeb78d22_6
            value_733 = local_t2p_l1040_4a3a623d6b_730
            value_734 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_732, value_733, True)
            value_735 = local_t2p_l1040_4a3a623d6b_730
            value_736 = value_735
            value_737 = value_736
        else:
            pass
        value_738 = local_t2p_l949_8b2ab5495f_10
        value_739 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1041_ac7d1b4b58_739 = value_739
        value_741 = local_t2p_l1041_ac7d1b4b58_739
        value_742 = value_741
        value_743 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_738, value_742, True)
        value_744 = local_t2p_l950_7de07bd2bf_12
        value_745 = "$id"
        value_746 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_745,))
        value_747 = _Cell(value_746)
        value_748 = "id"
        value_749 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_748,))
        value_750 = _Cell(value_749)
        value_751 = "$comment"
        value_752 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_751,))
        value_753 = _Cell(value_752)
        value_754 = "$anchor"
        value_755 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_754,))
        value_756 = _Cell(value_755)
        value_757 = "$vocabulary"
        value_758 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_757,))
        value_759 = _Cell(value_758)
        value_760 = "$dynamicRef"
        value_761 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_760,))
        value_762 = _Cell(value_761)
        value_763 = "$dynamicAnchor"
        value_764 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_763,))
        value_765 = _Cell(value_764)
        value_766 = _Vector([value_747, value_750, value_753, value_756, value_759, value_762, value_765], 7)
        local_t2p_l1042_a61ab5391d_766 = _Cell(value_766)
        value_768 = local_t2p_l1042_a61ab5391d_766
        value_769 = value_768
        value_770 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_769, True)
        value_771 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_744, value_770, True)
        value_772 = local_t2p_l950_7de07bd2bf_12
        value_773 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_772, True)
        value_774 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_773, True)
        local_t2p_l1043_5ebca06a31_774 = value_774
        value_776 = local_t2p_l1043_5ebca06a31_774
        value_777 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_776, 0.0, True)
        local_t2p_l1044_8a09be45bd_777 = value_777
        value_779 = None
        try:
            try:
                while True:
                    value_781 = local_t2p_l1044_8a09be45bd_777
                    value_782 = value_781 >= 0.0
                    value_783 = value_782
                    if not value_783:
                        break
                    try:
                        def value_784():
                            nonlocal local_t2p_l1044_8a09be45bd_777, local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                            value_785 = local_t2p_l1043_5ebca06a31_774
                            value_786 = local_t2p_l1044_8a09be45bd_777
                            value_787 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_785, value_786, True)
                            value_788 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, value_787, True)
                            local_t2p_l1045_ab2d5a769b_788 = value_788
                            value_790 = local_t2p_l945_8ae1cd3c16_3
                            value_791 = local_t2p_l1045_ab2d5a769b_788
                            value_792 = value_791
                            value_793 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_792,))
                            value_794 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_790, value_793, True)
                            value_795 = value_794
                            value_796 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_795,))
                            value_797 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_796, True)
                            if value_797:
                                value_798 = local_t2p_l949_8b2ab5495f_10
                                value_799 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_798, True)
                                local_t2p_l1046_8a5979f102_799 = value_799
                                value_801 = local_t2p_l1045_ab2d5a769b_788
                                value_802 = value_801
                                value_803 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_802,))
                                local_t2p_l1047_ebda1aa032_803 = value_803
                                value_805 = local_t2p_l945_8ae1cd3c16_3
                                value_806 = local_t2p_l1045_ab2d5a769b_788
                                value_807 = value_806
                                value_808 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_807,))
                                value_809 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_805, value_808, True)
                                local_t2p_l1048_766e164b27_809 = value_809
                                value_811 = local_t2p_l1046_8a5979f102_799
                                value_812 = local_t2p_l1047_ebda1aa032_803
                                value_813 = local_t2p_l1048_766e164b27_809
                                value_814 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_811, value_812, value_813, True, True)
                                value_815 = local_t2p_l1048_766e164b27_809
                                value_816 = value_815
                                value_817 = value_816
                            else:
                                pass
                        value_784()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_818():
                            nonlocal local_t2p_l1044_8a09be45bd_777, local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                            value_819 = local_t2p_l1043_5ebca06a31_774
                            value_820 = local_t2p_l1044_8a09be45bd_777
                            value_821 = value_820 + 1.0
                            value_822 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_819, value_821, True)
                            local_t2p_l1044_8a09be45bd_777 = value_822
                        value_818()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_780:
                if value_780.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1049_1a0bc7ea77_822 = _Cell(value_780.value)
                    value_824 = None
                    try:
                        try:
                            def value_826():
                                nonlocal local_t2p_l1044_8a09be45bd_777, local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                                value_827 = local_t2p_l1043_5ebca06a31_774
                                value_828 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_827, True)
                            value_826()
                        except _Thrown as value_825:
                            if value_825.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l1050_c6e972a369_828 = _Cell(value_825.value)
                            else:
                                raise
                    except BaseException as value_825:
                        value_824 = value_825
                    if not isinstance(value_824, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_824):
                                pass
                        except BaseException as value_825:
                            value_824 = value_825
                    if value_824 is not None:
                        raise value_824
                    value_830 = local_t2p_l1049_1a0bc7ea77_822._value if not local_t2p_l1049_1a0bc7ea77_822._state else local_t2p_l1049_1a0bc7ea77_822.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_830, True)
                else:
                    raise
        except BaseException as value_780:
            value_779 = value_780
        if not isinstance(value_779, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_779):
                    value_831 = local_t2p_l1043_5ebca06a31_774
                    value_832 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_831, True)
            except BaseException as value_780:
                value_779 = value_780
        if value_779 is not None:
            raise value_779
        value_833 = local_t2p_l951_11288e5c97_14
        value_834 = "contentEncoding"
        value_835 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_834,))
        value_836 = _Cell(value_835)
        value_837 = "contentMediaType"
        value_838 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_837,))
        value_839 = _Cell(value_838)
        value_840 = "contentSchema"
        value_841 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_840,))
        value_842 = _Cell(value_841)
        value_843 = _Vector([value_836, value_839, value_842], 3)
        local_t2p_l1051_c275c7fbfe_843 = _Cell(value_843)
        value_845 = local_t2p_l1051_c275c7fbfe_843
        value_846 = value_845
        value_847 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_846, True)
        value_848 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_833, value_847, True)
        value_849 = local_t2p_l951_11288e5c97_14
        value_850 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_849, True)
        value_851 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_850, True)
        local_t2p_l1052_78b45c0cec_851 = value_851
        value_853 = local_t2p_l1052_78b45c0cec_851
        value_854 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_853, 0.0, True)
        local_t2p_l1053_2918442e62_854 = value_854
        value_856 = None
        try:
            try:
                while True:
                    value_858 = local_t2p_l1053_2918442e62_854
                    value_859 = value_858 >= 0.0
                    value_860 = value_859
                    if not value_860:
                        break
                    try:
                        def value_861():
                            nonlocal local_t2p_l1053_2918442e62_854, local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                            value_862 = local_t2p_l1052_78b45c0cec_851
                            value_863 = local_t2p_l1053_2918442e62_854
                            value_864 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_862, value_863, True)
                            value_865 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, value_864, True)
                            local_t2p_l1054_6d22659b4b_865 = value_865
                            value_867 = local_t2p_l945_8ae1cd3c16_3
                            value_868 = local_t2p_l1054_6d22659b4b_865
                            value_869 = value_868
                            value_870 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_869,))
                            value_871 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_867, value_870, True)
                            value_872 = value_871
                            value_873 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_872,))
                            value_874 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_873, True)
                            if value_874:
                                value_875 = local_t2p_l949_8b2ab5495f_10
                                value_876 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_875, True)
                                local_t2p_l1055_c754651b30_876 = value_876
                                value_878 = local_t2p_l1054_6d22659b4b_865
                                value_879 = value_878
                                value_880 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_879,))
                                local_t2p_l1056_07a6cac437_880 = value_880
                                value_882 = local_t2p_l945_8ae1cd3c16_3
                                value_883 = local_t2p_l1054_6d22659b4b_865
                                value_884 = value_883
                                value_885 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_884,))
                                value_886 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_882, value_885, True)
                                local_t2p_l1057_38a370793d_886 = value_886
                                value_888 = local_t2p_l1055_c754651b30_876
                                value_889 = local_t2p_l1056_07a6cac437_880
                                value_890 = local_t2p_l1057_38a370793d_886
                                value_891 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_888, value_889, value_890, True, True)
                                value_892 = local_t2p_l1057_38a370793d_886
                                value_893 = value_892
                                value_894 = value_893
                            else:
                                pass
                        value_861()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_895():
                            nonlocal local_t2p_l1053_2918442e62_854, local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                            value_896 = local_t2p_l1052_78b45c0cec_851
                            value_897 = local_t2p_l1053_2918442e62_854
                            value_898 = value_897 + 1.0
                            value_899 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_896, value_898, True)
                            local_t2p_l1053_2918442e62_854 = value_899
                        value_895()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_857:
                if value_857.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1058_45c2ad1b1e_899 = _Cell(value_857.value)
                    value_901 = None
                    try:
                        try:
                            def value_903():
                                nonlocal local_t2p_l1053_2918442e62_854, local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                                value_904 = local_t2p_l1052_78b45c0cec_851
                                value_905 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_904, True)
                            value_903()
                        except _Thrown as value_902:
                            if value_902.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l1059_28710943fe_905 = _Cell(value_902.value)
                            else:
                                raise
                    except BaseException as value_902:
                        value_901 = value_902
                    if not isinstance(value_901, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_901):
                                pass
                        except BaseException as value_902:
                            value_901 = value_902
                    if value_901 is not None:
                        raise value_901
                    value_907 = local_t2p_l1058_45c2ad1b1e_899._value if not local_t2p_l1058_45c2ad1b1e_899._state else local_t2p_l1058_45c2ad1b1e_899.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_907, True)
                else:
                    raise
        except BaseException as value_857:
            value_856 = value_857
        if not isinstance(value_856, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_856):
                    value_908 = local_t2p_l1052_78b45c0cec_851
                    value_909 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_908, True)
            except BaseException as value_857:
                value_856 = value_857
        if value_856 is not None:
            raise value_856
        value_910 = local_t2p_l945_8ae1cd3c16_3
        value_911 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_910, "type", True)
        value_912 = "object"
        value_913 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_912,))
        value_914 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_911, value_913, True)
        value_915 = value_914
        value_916 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_915,))
        local_t2p_l1060_b52a25be5c_916 = value_916
        value_918 = local_t2p_l1060_b52a25be5c_916
        value_919 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_918, True)
        if value_919:
            value_921 = local_t2p_l945_8ae1cd3c16_3
            value_922 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_921, "$ref", True)
            value_923 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            value_924 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_922, value_923, True)
            value_925 = value_924
            value_926 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_925,))
            value_920 = value_926
        else:
            value_927 = local_t2p_l1060_b52a25be5c_916
            value_920 = value_927
        value_928 = value_920
        value_929 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_928, True)
        if value_929:
            value_930 = local_t2p_l945_8ae1cd3c16_3
            value_931 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_930, "propertyNames", True)
            value_932 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            value_933 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_931, value_932, True)
            value_934 = not (value_933)
            value_935 = value_934
            value_936 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_935,))
            local_t2p_l1061_5e89641294_936 = value_936
            value_938 = local_t2p_l1061_5e89641294_936
            value_939 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_938, True)
            if value_939:
                def value_941():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_941()
                    return _Function(unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4, invoke, clone, state._function_code(unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4), (state, ))
                value_942 = value_941()
                value_943 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:8247", "containsRef", 1.0, "function containsRef(value) {\n    if (typeof value !== \"object\" || value === null)\n        return false;\n    if (Array.isArray(value))\n        return value.some(containsRef);\n    if (typeof value.$ref === \"string\")\n        return true;\n    return Object.entries(value).some(([key, sub]) => {\n        if (SCHEMA_KEYWORDS.has(key))\n            return containsRef(sub);\n        if (!SCHEMA_MAP_KEYWORDS.has(key) || typeof sub !== \"object\" || sub === null)\n            return false;\n        return Object.values(sub).some(containsRef);\n    });\n}", True, True, value_942, True)
                value_944 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_945 = local_t2p_l945_8ae1cd3c16_3
                value_946 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_945, "propertyNames", True)
                value_947 = _Cell(value_946)
                value_948 = _Vector([value_947], 1)
                local_t2p_l1062_6b4fc901c6_948 = _Cell(value_948)
                value_950 = local_t2p_l1062_6b4fc901c6_948
                value_951 = value_950
                value_952 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_943, value_944, value_951, "containsRef", True, True)
                value_953 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_952, True)
                value_954 = not (value_953)
                value_955 = value_954
                value_956 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_955,))
                value_940 = value_956
            else:
                value_957 = local_t2p_l1061_5e89641294_936
                value_940 = value_957
            value_958 = value_940
            value_959 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_958, True)
            if value_959:
                value_960 = local_t2p_l949_8b2ab5495f_10
                value_961 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_960, True)
                local_t2p_l1063_0832bcb60b_961 = value_961
                value_963 = "propertyNames"
                value_964 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_963,))
                local_t2p_l1064_86bb99a3f7_964 = value_964
                value_966 = local_t2p_l945_8ae1cd3c16_3
                value_967 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_966, "propertyNames", True)
                local_t2p_l1065_b6437e2bdf_967 = value_967
                value_969 = local_t2p_l1063_0832bcb60b_961
                value_970 = local_t2p_l1064_86bb99a3f7_964
                value_971 = local_t2p_l1065_b6437e2bdf_967
                value_972 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_969, value_970, value_971, True, True)
                value_973 = local_t2p_l1065_b6437e2bdf_967
                value_974 = value_973
                value_975 = value_974
            else:
                pass
            value_976 = "minProperties"
            value_977 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_976,))
            value_978 = _Cell(value_977)
            value_979 = "maxProperties"
            value_980 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_979,))
            value_981 = _Cell(value_980)
            value_982 = _Vector([value_978, value_981], 2)
            local_t2p_l1066_a9cef2f0ee_982 = _Cell(value_982)
            value_984 = local_t2p_l1066_a9cef2f0ee_982
            value_985 = value_984
            value_986 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_985, True)
            value_987 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_986, True)
            local_t2p_l1067_c3e4b71e2a_987 = value_987
            value_989 = local_t2p_l1067_c3e4b71e2a_987
            value_990 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_989, 0.0, True)
            local_t2p_l1068_9c6f4a6a20_990 = value_990
            value_992 = None
            try:
                try:
                    def value_994():
                        nonlocal local_t2p_l1068_9c6f4a6a20_990, local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                        while True:
                            value_995 = local_t2p_l1068_9c6f4a6a20_990
                            value_996 = value_995 >= 0.0
                            value_997 = value_996
                            if not value_997:
                                break
                            try:
                                value_998 = local_t2p_l1067_c3e4b71e2a_987
                                value_999 = local_t2p_l1068_9c6f4a6a20_990
                                value_1000 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_998, value_999, True)
                                value_1001 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, value_1000, True)
                                local_t2p_l1069_35e641afb9_1001 = value_1001
                                value_1003 = local_t2p_l945_8ae1cd3c16_3
                                value_1004 = local_t2p_l1069_35e641afb9_1001
                                value_1005 = value_1004
                                value_1006 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1005,))
                                value_1007 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_1003, value_1006, True)
                                value_1008 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
                                value_1009 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_1007, value_1008, True)
                                value_1010 = not (value_1009)
                                value_1011 = value_1010
                                value_1012 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1011,))
                                value_1013 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1012, True)
                                if value_1013:
                                    value_1014 = local_t2p_l949_8b2ab5495f_10
                                    value_1015 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1014, True)
                                    local_t2p_l1070_222e61ecf2_1015 = value_1015
                                    value_1017 = local_t2p_l1069_35e641afb9_1001
                                    value_1018 = value_1017
                                    value_1019 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1018,))
                                    local_t2p_l1071_f0f9021633_1019 = value_1019
                                    value_1021 = local_t2p_l945_8ae1cd3c16_3
                                    value_1022 = local_t2p_l1069_35e641afb9_1001
                                    value_1023 = value_1022
                                    value_1024 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1023,))
                                    value_1025 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_1021, value_1024, True)
                                    local_t2p_l1072_381d99d455_1025 = value_1025
                                    value_1027 = local_t2p_l1070_222e61ecf2_1015
                                    value_1028 = local_t2p_l1071_f0f9021633_1019
                                    value_1029 = local_t2p_l1072_381d99d455_1025
                                    value_1030 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1027, value_1028, value_1029, True, True)
                                    value_1031 = local_t2p_l1072_381d99d455_1025
                                    value_1032 = value_1031
                                    value_1033 = value_1032
                                else:
                                    pass
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_1034 = local_t2p_l1067_c3e4b71e2a_987
                                value_1035 = local_t2p_l1068_9c6f4a6a20_990
                                value_1036 = value_1035 + 1.0
                                value_1037 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_1034, value_1036, True)
                                local_t2p_l1068_9c6f4a6a20_990 = value_1037
                            except _Continue:
                                continue
                            except _Break:
                                break
                    value_994()
                except _Thrown as value_993:
                    if value_993.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l1073_d3f4cd62d8_1037 = _Cell(value_993.value)
                        value_1039 = None
                        try:
                            try:
                                def value_1041():
                                    nonlocal local_t2p_l1068_9c6f4a6a20_990, local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                                    value_1042 = local_t2p_l1067_c3e4b71e2a_987
                                    value_1043 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_1042, True)
                                value_1041()
                            except _Thrown as value_1040:
                                if value_1040.type_key == "_exception_e18b50ad06c684":
                                    local_t2p_l1074_a84142884e_1043 = _Cell(value_1040.value)
                                else:
                                    raise
                        except BaseException as value_1040:
                            value_1039 = value_1040
                        if not isinstance(value_1039, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_1039):
                                    pass
                            except BaseException as value_1040:
                                value_1039 = value_1040
                        if value_1039 is not None:
                            raise value_1039
                        value_1045 = local_t2p_l1073_d3f4cd62d8_1037._value if not local_t2p_l1073_d3f4cd62d8_1037._state else local_t2p_l1073_d3f4cd62d8_1037.get()
                        raise _Thrown("_exception_e18b50ad06c684", value_1045, True)
                    else:
                        raise
            except BaseException as value_993:
                value_992 = value_993
            if not isinstance(value_992, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_992):
                        def value_1046():
                            nonlocal local_t2p_l1068_9c6f4a6a20_990, local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                            value_1047 = local_t2p_l1067_c3e4b71e2a_987
                            value_1048 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_1047, True)
                        value_1046()
                except BaseException as value_993:
                    value_992 = value_993
            if value_992 is not None:
                raise value_992
        else:
            pass
        value_1049 = local_t2p_l945_8ae1cd3c16_3
        value_1050 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1049, "type", True)
        value_1051 = "array"
        value_1052 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1051,))
        value_1053 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_1050, value_1052, True)
        value_1054 = value_1053
        value_1055 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1054,))
        local_t2p_l1075_ffeb29e619_1055 = value_1055
        value_1057 = local_t2p_l1075_ffeb29e619_1055
        value_1058 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1057, True)
        if value_1058:
            value_1060 = local_t2p_l945_8ae1cd3c16_3
            value_1061 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1060, "$ref", True)
            value_1062 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            value_1063 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_1061, value_1062, True)
            value_1064 = value_1063
            value_1065 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1064,))
            value_1059 = value_1065
        else:
            value_1066 = local_t2p_l1075_ffeb29e619_1055
            value_1059 = value_1066
        value_1067 = value_1059
        value_1068 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1067, True)
        if value_1068:
            value_1069 = local_t2p_l945_8ae1cd3c16_3
            value_1070 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1069, "contains", True)
            value_1071 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            value_1072 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_1070, value_1071, True)
            value_1073 = not (value_1072)
            value_1074 = value_1073
            value_1075 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1074,))
            local_t2p_l1076_f52cbb6b74_1075 = value_1075
            value_1077 = local_t2p_l1076_f52cbb6b74_1075
            value_1078 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1077, True)
            if value_1078:
                def value_1080():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1080()
                    return _Function(unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4, invoke, clone, state._function_code(unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4), (state, ))
                value_1081 = value_1080()
                value_1082 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:8247", "containsRef", 1.0, "function containsRef(value) {\n    if (typeof value !== \"object\" || value === null)\n        return false;\n    if (Array.isArray(value))\n        return value.some(containsRef);\n    if (typeof value.$ref === \"string\")\n        return true;\n    return Object.entries(value).some(([key, sub]) => {\n        if (SCHEMA_KEYWORDS.has(key))\n            return containsRef(sub);\n        if (!SCHEMA_MAP_KEYWORDS.has(key) || typeof sub !== \"object\" || sub === null)\n            return false;\n        return Object.values(sub).some(containsRef);\n    });\n}", True, True, value_1081, True)
                value_1083 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_1084 = local_t2p_l945_8ae1cd3c16_3
                value_1085 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1084, "contains", True)
                value_1086 = _Cell(value_1085)
                value_1087 = _Vector([value_1086], 1)
                local_t2p_l1077_62f6da52b6_1087 = _Cell(value_1087)
                value_1089 = local_t2p_l1077_62f6da52b6_1087
                value_1090 = value_1089
                value_1091 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1082, value_1083, value_1090, "containsRef", True, True)
                value_1092 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1091, True)
                value_1093 = not (value_1092)
                value_1094 = value_1093
                value_1095 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1094,))
                value_1079 = value_1095
            else:
                value_1096 = local_t2p_l1076_f52cbb6b74_1075
                value_1079 = value_1096
            value_1097 = value_1079
            value_1098 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1097, True)
            if value_1098:
                value_1099 = local_t2p_l949_8b2ab5495f_10
                value_1100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1099, True)
                local_t2p_l1078_67d9741ce8_1100 = value_1100
                value_1102 = "contains"
                value_1103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1102,))
                local_t2p_l1079_9cc8432b89_1103 = value_1103
                value_1105 = local_t2p_l945_8ae1cd3c16_3
                value_1106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1105, "contains", True)
                local_t2p_l1080_1e6d6bb388_1106 = value_1106
                value_1108 = local_t2p_l1078_67d9741ce8_1100
                value_1109 = local_t2p_l1079_9cc8432b89_1103
                value_1110 = local_t2p_l1080_1e6d6bb388_1106
                value_1111 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1108, value_1109, value_1110, True, True)
                value_1112 = local_t2p_l1080_1e6d6bb388_1106
                value_1113 = value_1112
                value_1114 = value_1113
            else:
                pass
            value_1115 = "uniqueItems"
            value_1116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1115,))
            value_1117 = _Cell(value_1116)
            value_1118 = "minContains"
            value_1119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1118,))
            value_1120 = _Cell(value_1119)
            value_1121 = "maxContains"
            value_1122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1121,))
            value_1123 = _Cell(value_1122)
            value_1124 = _Vector([value_1117, value_1120, value_1123], 3)
            local_t2p_l1081_3a73078b19_1124 = _Cell(value_1124)
            value_1126 = local_t2p_l1081_3a73078b19_1124
            value_1127 = value_1126
            value_1128 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_1127, True)
            value_1129 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_1128, True)
            local_t2p_l1082_f5e6d694dc_1129 = value_1129
            value_1131 = local_t2p_l1082_f5e6d694dc_1129
            value_1132 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_1131, 0.0, True)
            local_t2p_l1083_5432959034_1132 = value_1132
            value_1134 = None
            try:
                try:
                    def value_1136():
                        nonlocal local_t2p_l1083_5432959034_1132, local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                        while True:
                            value_1137 = local_t2p_l1083_5432959034_1132
                            value_1138 = value_1137 >= 0.0
                            value_1139 = value_1138
                            if not value_1139:
                                break
                            try:
                                value_1140 = local_t2p_l1082_f5e6d694dc_1129
                                value_1141 = local_t2p_l1083_5432959034_1132
                                value_1142 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_1140, value_1141, True)
                                value_1143 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, value_1142, True)
                                local_t2p_l1084_e30b5e190e_1143 = value_1143
                                value_1145 = local_t2p_l945_8ae1cd3c16_3
                                value_1146 = local_t2p_l1084_e30b5e190e_1143
                                value_1147 = value_1146
                                value_1148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1147,))
                                value_1149 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_1145, value_1148, True)
                                value_1150 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
                                value_1151 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_1149, value_1150, True)
                                value_1152 = not (value_1151)
                                value_1153 = value_1152
                                value_1154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1153,))
                                value_1155 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1154, True)
                                if value_1155:
                                    value_1156 = local_t2p_l949_8b2ab5495f_10
                                    value_1157 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1156, True)
                                    local_t2p_l1085_1218bcd9c5_1157 = value_1157
                                    value_1159 = local_t2p_l1084_e30b5e190e_1143
                                    value_1160 = value_1159
                                    value_1161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1160,))
                                    local_t2p_l1086_57a3be4a1d_1161 = value_1161
                                    value_1163 = local_t2p_l945_8ae1cd3c16_3
                                    value_1164 = local_t2p_l1084_e30b5e190e_1143
                                    value_1165 = value_1164
                                    value_1166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1165,))
                                    value_1167 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_1163, value_1166, True)
                                    local_t2p_l1087_3316335c97_1167 = value_1167
                                    value_1169 = local_t2p_l1085_1218bcd9c5_1157
                                    value_1170 = local_t2p_l1086_57a3be4a1d_1161
                                    value_1171 = local_t2p_l1087_3316335c97_1167
                                    value_1172 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1169, value_1170, value_1171, True, True)
                                    value_1173 = local_t2p_l1087_3316335c97_1167
                                    value_1174 = value_1173
                                    value_1175 = value_1174
                                else:
                                    pass
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_1176 = local_t2p_l1082_f5e6d694dc_1129
                                value_1177 = local_t2p_l1083_5432959034_1132
                                value_1178 = value_1177 + 1.0
                                value_1179 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_1176, value_1178, True)
                                local_t2p_l1083_5432959034_1132 = value_1179
                            except _Continue:
                                continue
                            except _Break:
                                break
                    value_1136()
                except _Thrown as value_1135:
                    if value_1135.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l1088_6ec90a5108_1179 = _Cell(value_1135.value)
                        value_1181 = None
                        try:
                            try:
                                def value_1183():
                                    nonlocal local_t2p_l1083_5432959034_1132, local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                                    value_1184 = local_t2p_l1082_f5e6d694dc_1129
                                    value_1185 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_1184, True)
                                value_1183()
                            except _Thrown as value_1182:
                                if value_1182.type_key == "_exception_e18b50ad06c684":
                                    local_t2p_l1089_a8052eb324_1185 = _Cell(value_1182.value)
                                else:
                                    raise
                        except BaseException as value_1182:
                            value_1181 = value_1182
                        if not isinstance(value_1181, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_1181):
                                    pass
                            except BaseException as value_1182:
                                value_1181 = value_1182
                        if value_1181 is not None:
                            raise value_1181
                        value_1187 = local_t2p_l1088_6ec90a5108_1179._value if not local_t2p_l1088_6ec90a5108_1179._state else local_t2p_l1088_6ec90a5108_1179.get()
                        raise _Thrown("_exception_e18b50ad06c684", value_1187, True)
                    else:
                        raise
            except BaseException as value_1135:
                value_1134 = value_1135
            if not isinstance(value_1134, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_1134):
                        def value_1188():
                            nonlocal local_t2p_l1083_5432959034_1132, local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                            value_1189 = local_t2p_l1082_f5e6d694dc_1129
                            value_1190 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_1189, True)
                        value_1188()
                except BaseException as value_1135:
                    value_1134 = value_1135
            if value_1134 is not None:
                raise value_1134
        else:
            pass
        value_1191 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l1090_04032e6ced_1191 = value_1191
        value_1193 = local_t2p_l1090_04032e6ced_1191
        value_1194 = "keys"
        value_1195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1194,))
        value_1196 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_1193, value_1195, True)
        local_t2p_l1091_b2f5ec971b_1196 = value_1196
        value_1198 = local_t2p_l1090_04032e6ced_1191
        value_1199 = local_t2p_l1091_b2f5ec971b_1196
        value_1200 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_1198, value_1199, True)
        local_t2p_l1092_b1d9b8ff39_1200 = value_1200
        value_1202 = local_t2p_l1092_b1d9b8ff39_1200
        value_1203 = local_t2p_l1090_04032e6ced_1191
        value_1204 = local_t2p_l1091_b2f5ec971b_1196
        value_1205 = local_t2p_l945_8ae1cd3c16_3
        value_1206 = _Cell(value_1205)
        value_1207 = _Vector([value_1206], 1)
        local_t2p_l1093_c475a4fb51_1207 = _Cell(value_1207)
        value_1209 = local_t2p_l1093_c475a4fb51_1207
        value_1210 = value_1209
        value_1211 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_1202, value_1203, value_1204, value_1210, True)
        value_1212 = value_1211
        value_1213 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_1212, True)
        local_t2p_l1094_94c0690383_1213 = value_1213
        value_1215 = local_t2p_l1094_94c0690383_1213
        value_1216 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_1215, 0.0, True)
        local_t2p_l1095_baf5403672_1216 = value_1216
        value_1218 = None
        try:
            try:
                while True:
                    value_1220 = local_t2p_l1095_baf5403672_1216
                    value_1221 = value_1220 >= 0.0
                    value_1222 = value_1221
                    if not value_1222:
                        break
                    try:
                        def value_1223():
                            nonlocal local_t2p_l1095_baf5403672_1216, local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                            value_1224 = local_t2p_l1094_94c0690383_1213
                            value_1225 = local_t2p_l1095_baf5403672_1216
                            value_1226 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_1224, value_1225, True)
                            value_1227 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, value_1226, True)
                            local_t2p_l1096_5d05e007d6_1227 = value_1227
                            value_1229 = state.global____npm_cache_packages_e149b34141797f1bdf_a5883a048e
                            value_1229 = value_1229._value if not value_1229._state else value_1229.get()
                            value_1230 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1229, "RECOGNIZED_KEYS", True)
                            local_t2p_l1097_e0f447ecb2_1230 = value_1230
                            value_1232 = local_t2p_l1097_e0f447ecb2_1230
                            value_1233 = "has"
                            value_1234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1233,))
                            value_1235 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_1232, value_1234, True)
                            local_t2p_l1098_5d247c8d0c_1235 = value_1235
                            value_1237 = local_t2p_l1097_e0f447ecb2_1230
                            value_1238 = local_t2p_l1098_5d247c8d0c_1235
                            value_1239 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_1237, value_1238, True)
                            local_t2p_l1099_8ad209721c_1239 = value_1239
                            value_1241 = local_t2p_l1099_8ad209721c_1239
                            value_1242 = local_t2p_l1097_e0f447ecb2_1230
                            value_1243 = local_t2p_l1098_5d247c8d0c_1235
                            value_1244 = local_t2p_l1096_5d05e007d6_1227
                            value_1245 = value_1244
                            value_1246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1245,))
                            value_1247 = _Cell(value_1246)
                            value_1248 = _Vector([value_1247], 1)
                            local_t2p_l1100_f951e1fb31_1248 = _Cell(value_1248)
                            value_1250 = local_t2p_l1100_f951e1fb31_1248
                            value_1251 = value_1250
                            value_1252 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_1241, value_1242, value_1243, value_1251, True)
                            value_1253 = value_1252
                            value_1254 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1253, True)
                            value_1255 = not (value_1254)
                            value_1256 = value_1255
                            value_1257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1256,))
                            value_1258 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1257, True)
                            if value_1258:
                                value_1259 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
                                value_1259 = value_1259._value if not value_1259._state else value_1259.get()
                                value_1260 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_1259, "assignProp", "assignProp", True)
                                value_1261 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_1262 = local_t2p_l949_8b2ab5495f_10
                                value_1263 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1262, True)
                                value_1264 = _Cell(value_1263)
                                value_1265 = local_t2p_l1096_5d05e007d6_1227
                                value_1266 = value_1265
                                value_1267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1266,))
                                value_1268 = _Cell(value_1267)
                                value_1269 = local_t2p_l945_8ae1cd3c16_3
                                value_1270 = local_t2p_l1096_5d05e007d6_1227
                                value_1271 = value_1270
                                value_1272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1271,))
                                value_1273 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_1269, value_1272, True)
                                value_1274 = _Cell(value_1273)
                                value_1275 = _Vector([value_1264, value_1268, value_1274], 3)
                                local_t2p_l1101_34f40f1705_1275 = _Cell(value_1275)
                                value_1277 = local_t2p_l1101_34f40f1705_1275
                                value_1278 = value_1277
                                value_1279 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1260, value_1261, value_1278, "assignProp", True, True)
                            else:
                                pass
                        value_1223()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_1280():
                            nonlocal local_t2p_l1095_baf5403672_1216, local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                            value_1281 = local_t2p_l1094_94c0690383_1213
                            value_1282 = local_t2p_l1095_baf5403672_1216
                            value_1283 = value_1282 + 1.0
                            value_1284 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_1281, value_1283, True)
                            local_t2p_l1095_baf5403672_1216 = value_1284
                        value_1280()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_1219:
                if value_1219.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1102_f3c56e2d52_1284 = _Cell(value_1219.value)
                    value_1286 = None
                    try:
                        try:
                            def value_1288():
                                nonlocal local_t2p_l1095_baf5403672_1216, local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                                value_1289 = local_t2p_l1094_94c0690383_1213
                                value_1290 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_1289, True)
                            value_1288()
                        except _Thrown as value_1287:
                            if value_1287.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l1103_a74c1398dc_1290 = _Cell(value_1287.value)
                            else:
                                raise
                    except BaseException as value_1287:
                        value_1286 = value_1287
                    if not isinstance(value_1286, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_1286):
                                pass
                        except BaseException as value_1287:
                            value_1286 = value_1287
                    if value_1286 is not None:
                        raise value_1286
                    value_1292 = local_t2p_l1102_f3c56e2d52_1284._value if not local_t2p_l1102_f3c56e2d52_1284._state else local_t2p_l1102_f3c56e2d52_1284.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_1292, True)
                else:
                    raise
        except BaseException as value_1219:
            value_1218 = value_1219
        if not isinstance(value_1218, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_1218):
                    value_1293 = local_t2p_l1094_94c0690383_1213
                    value_1294 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_1293, True)
            except BaseException as value_1219:
                value_1218 = value_1219
        if value_1218 is not None:
            raise value_1218
        value_1295 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l1104_b2e9ccb814_1295 = value_1295
        value_1297 = local_t2p_l1104_b2e9ccb814_1295
        value_1298 = "keys"
        value_1299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1298,))
        value_1300 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_1297, value_1299, True)
        local_t2p_l1105_9b84fb5548_1300 = value_1300
        value_1302 = local_t2p_l1104_b2e9ccb814_1295
        value_1303 = local_t2p_l1105_9b84fb5548_1300
        value_1304 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_1302, value_1303, True)
        local_t2p_l1106_9c8d00aa3c_1304 = value_1304
        value_1306 = local_t2p_l1106_9c8d00aa3c_1304
        value_1307 = local_t2p_l1104_b2e9ccb814_1295
        value_1308 = local_t2p_l1105_9b84fb5548_1300
        value_1309 = local_t2p_l949_8b2ab5495f_10
        value_1310 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1309, True)
        value_1311 = _Cell(value_1310)
        value_1312 = _Vector([value_1311], 1)
        local_t2p_l1107_9cec19b6df_1312 = _Cell(value_1312)
        value_1314 = local_t2p_l1107_9cec19b6df_1312
        value_1315 = value_1314
        value_1316 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_1306, value_1307, value_1308, value_1315, True)
        value_1317 = value_1316
        value_1318 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1317, "length", True)
        value_1319 = 0.0
        value_1320 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1319,))
        value_1321 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_1318, value_1320, "Gt", True)
        value_1322 = value_1321
        value_1323 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1322,))
        value_1324 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1323, True)
        if value_1324:
            value_1325 = local_t2p_l946_98d75d0a2a_4
            value_1326 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1325, "registry", True)
            local_t2p_l1108_afe448de57_1326 = value_1326
            value_1328 = local_t2p_l1108_afe448de57_1326
            value_1329 = "add"
            value_1330 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1329,))
            value_1331 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_1328, value_1330, True)
            local_t2p_l1109_d7d3661532_1331 = value_1331
            value_1333 = local_t2p_l1108_afe448de57_1326
            value_1334 = local_t2p_l1109_d7d3661532_1331
            value_1335 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_1333, value_1334, True)
            local_t2p_l1110_fb1984120f_1335 = value_1335
            value_1337 = local_t2p_l1110_fb1984120f_1335
            value_1338 = local_t2p_l1108_afe448de57_1326
            value_1339 = local_t2p_l1109_d7d3661532_1331
            value_1340 = local_t2p_l947_dfaeb78d22_6
            value_1341 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1340, True)
            value_1342 = _Cell(value_1341)
            value_1343 = local_t2p_l949_8b2ab5495f_10
            value_1344 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1343, True)
            value_1345 = _Cell(value_1344)
            value_1346 = _Vector([value_1342, value_1345], 2)
            local_t2p_l1111_d7942d751b_1346 = _Cell(value_1346)
            value_1348 = local_t2p_l1111_d7942d751b_1346
            value_1349 = value_1348
            value_1350 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_1337, value_1338, value_1339, value_1349, True)
            value_1351 = value_1350
        else:
            pass
        value_1352 = local_t2p_l945_8ae1cd3c16_3
        value_1353 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1352, "description", True)
        value_1354 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1353, True)
        if value_1354:
            value_1355 = local_t2p_l947_dfaeb78d22_6
            value_1356 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1355, True)
            local_t2p_l1112_37cf3d75dc_1356 = value_1356
            value_1358 = local_t2p_l1112_37cf3d75dc_1356
            value_1359 = "describe"
            value_1360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1359,))
            value_1361 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_1358, value_1360, True)
            local_t2p_l1113_b2a2107126_1361 = value_1361
            value_1363 = local_t2p_l1112_37cf3d75dc_1356
            value_1364 = local_t2p_l1113_b2a2107126_1361
            value_1365 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_1363, value_1364, True)
            local_t2p_l1114_b0fac9944d_1365 = value_1365
            value_1367 = local_t2p_l1114_b0fac9944d_1365
            value_1368 = local_t2p_l1112_37cf3d75dc_1356
            value_1369 = local_t2p_l1113_b2a2107126_1361
            def value_1370():
                nonlocal local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4
                value_1371 = local_t2p_l945_8ae1cd3c16_3
                value_1372 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1371, "description", True)
                value_1373 = _Cell(value_1372)
                value_1374 = _Vector([value_1373], 1)
                local_t2p_l1115_dbd1b89ee8_1374 = _Cell(value_1374)
                value_1376 = local_t2p_l1115_dbd1b89ee8_1374
                value_1377 = value_1376
                return value_1377
            value_1378 = value_1370()
            value_1379 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_1367, value_1368, value_1369, value_1378, True)
            value_1380 = value_1379
            local_t2p_l1116_2736728410_1380 = value_1380
            value_1382 = local_t2p_l947_dfaeb78d22_6
            value_1383 = local_t2p_l1116_2736728410_1380
            value_1384 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1382, value_1383, True)
            value_1385 = local_t2p_l1116_2736728410_1380
            value_1386 = value_1385
            value_1387 = value_1386
        else:
            pass
        value_1388 = local_t2p_l947_dfaeb78d22_6
        value_1389 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1388, True)
        raise _Return(value_1389)
        value_1390 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_1390)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_21e356f7c6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_21e356f7c6(state, local_t2p_l1445_e3624a5e63_0, local_t2p_l1446_00fdbe6111_1, local_t2p_l1447_d40dc0db3a_2, local_t2p_l1448_57f6fbc394_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_21e356f7c6"
    if not _by_value:
        local_t2p_l1445_e3624a5e63_0 = local_t2p_l1445_e3624a5e63_0._value if not local_t2p_l1445_e3624a5e63_0._state else local_t2p_l1445_e3624a5e63_0.get()
        local_t2p_l1446_00fdbe6111_1 = local_t2p_l1446_00fdbe6111_1._value if not local_t2p_l1446_00fdbe6111_1._state else local_t2p_l1446_00fdbe6111_1.get()
        local_t2p_l1448_57f6fbc394_3 = local_t2p_l1448_57f6fbc394_3._value if not local_t2p_l1448_57f6fbc394_3._state else local_t2p_l1448_57f6fbc394_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_21e356f7c6, unit_51fda80c043a, unit_e027055a89dc
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_21e356f7c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_1 as unit_e027055a89dc
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_21e356f7c6 = True
    try:
        value_5 = local_t2p_l1446_00fdbe6111_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1448_57f6fbc394_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1445_e3624a5e63_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1448_57f6fbc394_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1448_57f6fbc394_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_e027055a89dc.fn____npm_cache_packages_e149b34141797f1bdf_178a193a75(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f76bc1dbb2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f76bc1dbb2(state, local_t2p_l1549_3e30524fd5_0, local_t2p_l1550_3ce6083f5f_1, local_t2p_l1551_ca47dee3aa_2, local_t2p_l1552_aea2c7e525_3, local_t2p_l1553_65593a3de1_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f76bc1dbb2"
    if not _by_value:
        local_t2p_l1549_3e30524fd5_0 = local_t2p_l1549_3e30524fd5_0._value if not local_t2p_l1549_3e30524fd5_0._state else local_t2p_l1549_3e30524fd5_0.get()
        local_t2p_l1553_65593a3de1_4 = local_t2p_l1553_65593a3de1_4._value if not local_t2p_l1553_65593a3de1_4._state else local_t2p_l1553_65593a3de1_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f76bc1dbb2, unit_73e301235121, unit_978244ecfe9e, unit_a30dd35574e2, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f76bc1dbb2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_e as unit_a30dd35574e2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f76bc1dbb2 = True
    try:
        def value_6():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_6()
            return _Function(unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee, invoke, clone, state._function_code(unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee), (state, ))
        value_7 = value_6()
        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:32198", "convertSchema", 2.0, "function convertSchema(schema, ctx) {\n    if (typeof schema === \"boolean\") {\n        return schema ? z.any() : z.never();\n    }\n    // Convert base schema first (ignoring composition keywords)\n    let baseSchema = convertBaseSchema(schema, ctx);\n    const hasExplicitType = schema.type || schema.enum !== undefined || schema.const !== undefined;\n    // Process composition keywords LAST (they can appear together)\n    // Handle anyOf - wrap base schema with union\n    if (schema.anyOf && Array.isArray(schema.anyOf)) {\n        const options = schema.anyOf.map((s) => convertSchema(s, ctx));\n        const anyOfUnion = z.union(options);\n        baseSchema = hasExplicitType ? z.intersection(baseSchema, anyOfUnion) : anyOfUnion;\n    }\n    // Handle oneOf - exclusive union (exactly one must match)\n    if (schema.oneOf && Array.isArray(schema.oneOf)) {\n        const options = schema.oneOf.map((s) => convertSchema(s, ctx));\n        const oneOfUnion = z.xor(options);\n        baseSchema = hasExplicitType ? z.intersection(baseSchema, oneOfUnion) : oneOfUnion;\n    }\n    // Handle allOf - wrap base schema with intersection\n    if (schema.allOf && Array.isArray(schema.allOf)) {\n        if (schema.allOf.length === 0) {\n            baseSchema = hasExplicitType ? baseSchema : z.any();\n        }\n        else {\n            let result = hasExplicitType ? baseSchema : convertSchema(schema.allOf[0], ctx);\n            const startIdx = hasExplicitType ? 0 : 1;\n            for (let i = startIdx; i < schema.allOf.length; i++) {\n                result = z.intersection(result, convertSchema(schema.allOf[i], ctx));\n            }\n            baseSchema = result;\n        }\n    }\n    // Handle nullable (OpenAPI 3.0)\n    if (schema.nullable === true && ctx.version === \"openapi-3.0\") {\n        baseSchema = z.nullable(baseSchema);\n    }\n    // Handle readOnly\n    if (schema.readOnly === true) {\n        baseSchema = z.readonly(baseSchema);\n    }\n    // Apply `default` so it wraps the fully-composed schema. This ensures `parse(undefined) -> default` works regardless of which branch of `convertBaseSchema` produced the inner schema (enum/const/not/typed/etc.).\n    if (schema.default !== undefined) {\n        baseSchema = baseSchema.default(schema.default);\n    }\n    // Collect non-description annotation metadata into the user-supplied registry. Description is handled separately below via `.describe()` to preserve the contract that `schema.description` reads from globalRegistry.\n    const extraMeta = {};\n    const coreMetadataKeys = [\"$id\", \"id\", \"$comment\", \"$anchor\", \"$vocabulary\", \"$dynamicRef\", \"$dynamicAnchor\"];\n    for (const key of coreMetadataKeys) {\n        if (key in schema) {\n            extraMeta[key] = schema[key];\n        }\n    }\n    const contentMetadataKeys = [\"contentEncoding\", \"contentMediaType\", \"contentSchema\"];\n    for (const key of contentMetadataKeys) {\n        if (key in schema) {\n            extraMeta[key] = schema[key];\n        }\n    }\n    // `propertyNames` and `contains` are enforced by a guard, which `toJSONSchema` cannot infer, so the original keyword is carried as metadata to keep the round-trip lossless. Only where it was actually applied: on any other type it is inert, and on a `$ref` the metadata would land on the target every reference shares. A carried subschema is copied verbatim while the root `$defs` stay behind, so one holding a `$ref` is dropped rather than emitted as a dangling reference.\n    if (schema.type === \"object\" && schema.$ref === undefined) {\n        if (schema.propertyNames !== undefined && !containsRef(schema.propertyNames)) {\n            extraMeta.propertyNames = schema.propertyNames;\n        }\n        for (const key of [\"minProperties\", \"maxProperties\"]) {\n            if (schema[key] !== undefined)\n                extraMeta[key] = schema[key];\n        }\n    }\n    if (schema.type === \"array\" && schema.$ref === undefined) {\n        if (schema.contains !== undefined && !containsRef(schema.contains)) {\n            extraMeta.contains = schema.contains;\n        }\n        for (const key of [\"uniqueItems\", \"minContains\", \"maxContains\"]) {\n            if (schema[key] !== undefined)\n                extraMeta[key] = schema[key];\n        }\n    }\n    for (const key of Object.keys(schema)) {\n        if (!RECOGNIZED_KEYS.has(key)) {\n            assignProp(extraMeta, key, schema[key]);\n        }\n    }\n    if (Object.keys(extraMeta).length > 0) {\n        ctx.registry.add(baseSchema, extraMeta);\n    }\n    // Apply description last. `.describe()` clones the schema and sets `_zod.parent` on the clone, so registry lookups on the returned reference still resolve `extraMeta` via parent inheritance.\n    if (schema.description) {\n        baseSchema = baseSchema.describe(schema.description);\n    }\n    return baseSchema;\n}", True, True, value_7, True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = local_t2p_l1553_65593a3de1_4
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1549_3e30524fd5_0
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_11, value_13], 2)
        local_t2p_l1554_cf2f9aaa97_14 = _Cell(value_14)
        value_16 = local_t2p_l1554_cf2f9aaa97_14
        value_17 = value_16
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_17, "convertSchema", True, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value
