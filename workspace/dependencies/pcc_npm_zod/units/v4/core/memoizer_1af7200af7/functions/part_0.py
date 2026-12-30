# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_6013d1d609 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6013d1d609(state, local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l196_c7afb23433_2, local_t2p_l197_205f8a75d2_3, local_t2p_l198_da5bf2b888_4, local_t2p_l199_7c77063e68_5, local_t2p_l200_41909c15b8_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6013d1d609"
    if not _by_value:
        local_t2p_l194_cfeac37c04_0 = local_t2p_l194_cfeac37c04_0._value if not local_t2p_l194_cfeac37c04_0._state else local_t2p_l194_cfeac37c04_0.get()
        local_t2p_l195_c327a541d6_1 = local_t2p_l195_c327a541d6_1._value if not local_t2p_l195_c327a541d6_1._state else local_t2p_l195_c327a541d6_1.get()
        local_t2p_l196_c7afb23433_2 = local_t2p_l196_c7afb23433_2._value if not local_t2p_l196_c7afb23433_2._state else local_t2p_l196_c7afb23433_2.get()
        local_t2p_l200_41909c15b8_6 = local_t2p_l200_41909c15b8_6._value if not local_t2p_l200_41909c15b8_6._state else local_t2p_l200_41909c15b8_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6013d1d609, unit_2b68c174cbd6, unit_73e301235121, unit_8b34cb6ffd73, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6013d1d609:
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_7 as unit_2b68c174cbd6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6013d1d609 = True
    try:
        value_8 = local_t2p_l196_c7afb23433_2
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_7c7ebd1d91
        value_10 = value_10._value if not value_10._state else value_10.get()
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_10, "PROVEN", True)
        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_9, value_11, True)
        value_13 = not (value_12)
        value_14 = value_13
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
        local_t2p_l201_6cec617665_15 = value_15
        value_17 = local_t2p_l201_6cec617665_15
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17, True)
        if value_18:
            value_20 = local_t2p_l200_41909c15b8_6
            local_t2p_l202_29620d5fd4_20 = value_20
            value_22 = local_t2p_l202_29620d5fd4_20
            value_23 = value_22.tag
            value_24 = value_23 == 0
            value_25 = value_24
            if not value_24:
                value_26 = local_t2p_l202_29620d5fd4_20
                value_27 = value_26.tag
                value_28 = value_27 == 1
                value_25 = value_28
            if value_25:
                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_29 = value_30
            else:
                value_31 = local_t2p_l202_29620d5fd4_20
                value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_31, "_zod", True)
                value_29 = value_32
            value_33 = value_29
            value_19 = value_33
        else:
            value_34 = local_t2p_l201_6cec617665_15
            value_19 = value_34
        value_35 = value_19
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_35, True)
        if value_36:
            value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "answer", False, True)
            local_t2p_l203_4e0e49947a_37 = value_37
            value_39 = local_t2p_l203_4e0e49947a_37
            def value_40():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_f463f8a4a7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_40()
                return _Function(unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_f463f8a4a7, invoke, clone, state._function_code(unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_f463f8a4a7), (state, ))
            value_41 = value_40()
            value_42 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_memoizer_js:996", "isRecursive", 3.0, "function isRecursive(inst, stack, resolve) {\n    const cached = recursive.get(inst);\n    if (cached !== undefined)\n        return cached ? PROVEN : NONE;\n    // Relative to the walk in progress, so not cached.\n    if (stack.has(inst))\n        return PROVEN;\n    stack.add(inst);\n    let result = NONE;\n    const check = (child) => {\n        if (result !== PROVEN && child?._zod) {\n            const answer = isRecursive(child, stack, resolve);\n            if (answer > result)\n                result = answer;\n        }\n    };\n    // `Reflect.ownKeys` rather than `Object.keys`, so a cycle through a declared symbol key is still seen\n    const shape = (sh, spread) => {\n        let answer = NONE;\n        for (const key of Reflect.ownKeys(sh)) {\n            const desc = Object.getOwnPropertyDescriptor(sh, key);\n            // an object resolves its shape by spread, so a key it does not enumerate is never parsed; `z.properties` reads every own key and so keeps them all\n            if (spread && !desc.enumerable)\n                continue;\n            // resolving runs user code, and a factory mints a fresh subtree per read, so an edge the walk can't follow counts as a cycle\n            const child = desc.get ? ASSUMED : desc.value?._zod ? isRecursive(desc.value, stack, resolve) : NONE;\n            if (child > answer)\n                answer = child;\n        }\n        return answer;\n    };\n    const merge = (answer) => {\n        if (answer > result)\n            result = answer;\n    };\n    const def = inst._zod.def;\n    const kind = def.type;\n    switch (kind) {\n        case \"object\": {\n            const raw = util.rawShape(def);\n            // a def with no raw shape answers `shape` from an accessor of its own, and running that can mint a whole fresh subtree\n            merge(raw ? shape(raw, true) : ASSUMED);\n            check(def.catchall);\n            break;\n        }\n        case \"array\":\n            check(def.element);\n            break;\n        case \"tuple\":\n            for (const el of def.items)\n                check(el);\n            check(def.rest);\n            break;\n        case \"record\":\n        case \"map\":\n            check(def.keyType);\n            check(def.valueType);\n            break;\n        case \"set\":\n            check(def.valueType);\n            break;\n        case \"union\":\n            for (const el of def.options)\n                check(el);\n            break;\n        case \"intersection\":\n            check(def.left);\n            check(def.right);\n            break;\n        case \"optional\":\n        case \"nullable\":\n        case \"default\":\n        case \"prefault\":\n        case \"catch\":\n        case \"readonly\":\n        case \"nonoptional\":\n        case \"promise\":\n        case \"success\":\n            check(def.innerType);\n            break;\n        case \"pipe\":\n            check(def.in);\n            check(def.out);\n            break;\n        case \"function\":\n            check(def.input);\n            check(def.output);\n            break;\n        // `$ZodLazy` caches its inner on the def, so a resolved edge is followed exactly\n        case \"lazy\": {\n            const inner = def._cachedInner ?? (resolve ? inst._zod.innerType : undefined);\n            // walked with resolution off: one hop sees past the deferral, and a lazy that yields only another unresolved lazy is generative, so it stops there\n            merge(inner ? isRecursive(inner, stack, false) : ASSUMED);\n            break;\n        }\n        // a leaf by choice: `parts` are regex fragments, not data positions\n        case \"template_literal\":\n        // leaves\n        case \"string\":\n        case \"number\":\n        case \"int\":\n        case \"boolean\":\n        case \"bigint\":\n        case \"symbol\":\n        case \"undefined\":\n        case \"null\":\n        case \"void\":\n        case \"never\":\n        case \"any\":\n        case \"unknown\":\n        case \"date\":\n        case \"nan\":\n        case \"enum\":\n        case \"literal\":\n        case \"file\":\n        case \"transform\":\n        case \"custom\":\n            break;\n        default: {\n            // a new built-in kind becomes a compile error here\n            kind;\n            // a user-defined kind can still hold children, and only its author knows where, so fall back to scanning the def — skipping accessors, since reading one can run user code\n            for (const key in def) {\n                const desc = Object.getOwnPropertyDescriptor(def, key);\n                if (!desc || desc.get)\n                    continue;\n                const value = desc.value;\n                if (!value || typeof value !== \"object\")\n                    continue;\n                if (value._zod)\n                    check(value);\n                else if (Array.isArray(value))\n                    for (const el of value)\n                        check(el);\n            }\n        }\n    }\n    stack.delete(inst);\n    return settle(inst, result);\n}", True, True, value_41, True)
            value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_44 = local_t2p_l200_41909c15b8_6
            value_45 = _Cell(value_44)
            value_46 = local_t2p_l194_cfeac37c04_0
            value_47 = _Cell(value_46)
            value_48 = local_t2p_l195_c327a541d6_1
            value_49 = _Cell(value_48)
            value_50 = _Vector([value_45, value_47, value_49], 3)
            local_t2p_l204_5d2babe075_50 = _Cell(value_50)
            value_52 = local_t2p_l204_5d2babe075_50
            value_53 = value_52
            value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_42, value_43, value_53, "isRecursive", True, True)
            value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_39, value_54, True)
            value_56 = local_t2p_l203_4e0e49947a_37
            value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56, True)
            value_58 = local_t2p_l196_c7afb23433_2
            value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_58, True)
            value_60 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_57, value_59, "Gt", True)
            value_61 = value_60
            value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_61,))
            value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_62, True)
            if value_63:
                value_64 = local_t2p_l203_4e0e49947a_37
                value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64, True)
                local_t2p_l205_1523613f66_65 = value_65
                value_67 = local_t2p_l196_c7afb23433_2
                value_68 = local_t2p_l205_1523613f66_65
                value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_67, value_68, True)
                value_70 = local_t2p_l205_1523613f66_65
                value_71 = value_70
                value_72 = value_71
            else:
                pass
        else:
            pass
        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_73
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cae8641961 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cae8641961(state, local_t2p_l240_b2de68daa3_0, local_t2p_l241_ea025e53d8_1, local_t2p_l242_b6edf2537f_2, local_t2p_l243_ca8ea9adc4_3, local_t2p_l244_a1c0e986e2_4, local_t2p_l245_2dbae27358_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cae8641961"
    if not _by_value:
        local_t2p_l240_b2de68daa3_0 = local_t2p_l240_b2de68daa3_0._value if not local_t2p_l240_b2de68daa3_0._state else local_t2p_l240_b2de68daa3_0.get()
        local_t2p_l241_ea025e53d8_1 = local_t2p_l241_ea025e53d8_1._value if not local_t2p_l241_ea025e53d8_1._state else local_t2p_l241_ea025e53d8_1.get()
        local_t2p_l242_b6edf2537f_2 = local_t2p_l242_b6edf2537f_2._value if not local_t2p_l242_b6edf2537f_2._state else local_t2p_l242_b6edf2537f_2.get()
        local_t2p_l243_ca8ea9adc4_3 = local_t2p_l243_ca8ea9adc4_3._value if not local_t2p_l243_ca8ea9adc4_3._state else local_t2p_l243_ca8ea9adc4_3.get()
        local_t2p_l245_2dbae27358_5 = local_t2p_l245_2dbae27358_5._value if not local_t2p_l245_2dbae27358_5._state else local_t2p_l245_2dbae27358_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cae8641961, unit_51fda80c043a, unit_7455f6605e30
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cae8641961:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_a as unit_7455f6605e30
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cae8641961 = True
    try:
        value_7 = local_t2p_l240_b2de68daa3_0
        value_8 = local_t2p_l241_ea025e53d8_1
        value_9 = local_t2p_l245_2dbae27358_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l242_b6edf2537f_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l243_ca8ea9adc4_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l245_2dbae27358_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l245_2dbae27358_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = unit_7455f6605e30.fn____npm_cache_packages_e149b34141797f1bdf_67cdcb1e6c(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e0baaf0571 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e0baaf0571(state, local_t2p_l261_2cf8e99793_0, local_t2p_l262_1a84a42345_1, local_t2p_l263_8a9df07565_2, local_t2p_l264_f5e4a8caf5_3, local_t2p_l265_b22032509d_4, local_t2p_l266_fee92970db_5, local_t2p_l267_652bd99482_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e0baaf0571"
    if not _by_value:
        local_t2p_l266_fee92970db_5 = local_t2p_l266_fee92970db_5._value if not local_t2p_l266_fee92970db_5._state else local_t2p_l266_fee92970db_5.get()
        local_t2p_l267_652bd99482_6 = local_t2p_l267_652bd99482_6._value if not local_t2p_l267_652bd99482_6._state else local_t2p_l267_652bd99482_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e0baaf0571, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8b34cb6ffd73, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e0baaf0571:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e0baaf0571 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "bucket", False, True)
        local_t2p_l268_7121389634_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "entry", False, True)
        local_t2p_l269_2fffba3d24_10 = value_10
        value_12 = local_t2p_l268_7121389634_8
        value_13 = state.global____npm_cache_packages_e149b34141797f1bdf_6552f6bd2f
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_13, "handoff", True)
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_14, True)
        value_16 = local_t2p_l268_7121389634_8
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16, True)
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17, True)
        value_19 = not (value_18)
        value_20 = value_19
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_21, True)
        if value_22:
            value_23 = local_t2p_l267_652bd99482_6
            return value_23
        else:
            pass
        value_24 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        local_t2p_l270_e75ef8568a_24 = value_24
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_6552f6bd2f
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = local_t2p_l270_e75ef8568a_24
        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090(state, value_26, value_27, False, True)
        value_29 = local_t2p_l270_e75ef8568a_24
        value_30 = value_29
        value_31 = value_30
        value_32 = local_t2p_l269_2fffba3d24_10
        value_33 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l271_bf8de92c10_33 = value_33
        value_35 = local_t2p_l271_bf8de92c10_33
        value_36 = local_t2p_l267_652bd99482_6
        value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_35, "value", value_36, True)
        value_38 = local_t2p_l271_bf8de92c10_33
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_38, "issues", value_39, True)
        value_41 = local_t2p_l271_bf8de92c10_33
        value_42 = value_41
        value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_42, True)
        value_44 = local_t2p_l268_7121389634_8
        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44, True)
        local_t2p_l272_de3e04135b_45 = value_45
        value_47 = local_t2p_l272_de3e04135b_45
        value_48 = "set"
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
        value_50 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_47, value_49, True)
        local_t2p_l273_599ca134c8_50 = value_50
        value_52 = local_t2p_l272_de3e04135b_45
        value_53 = local_t2p_l273_599ca134c8_50
        value_54 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_52, value_53, True)
        local_t2p_l274_814c01004e_54 = value_54
        value_56 = local_t2p_l274_814c01004e_54
        value_57 = local_t2p_l272_de3e04135b_45
        value_58 = local_t2p_l273_599ca134c8_50
        value_59 = local_t2p_l266_fee92970db_5
        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, "value", True)
        value_61 = _Cell(value_60)
        value_62 = local_t2p_l269_2fffba3d24_10
        value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_62, True)
        value_64 = _Cell(value_63)
        value_65 = _Vector([value_61, value_64], 2)
        local_t2p_l275_13f950b6f8_65 = _Cell(value_65)
        value_67 = local_t2p_l275_13f950b6f8_65
        value_68 = value_67
        value_69 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_56, value_57, value_58, value_68, True)
        value_70 = value_69
        value_71 = state.global____npm_cache_packages_e149b34141797f1bdf_bc46d7bcad
        value_71 = value_71._value if not value_71._state else value_71.get()
        value_72 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_71, "open", True)
        local_t2p_l276_55f02fefb6_72 = value_72
        value_74 = local_t2p_l276_55f02fefb6_72
        value_75 = "push"
        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
        value_77 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_74, value_76, True)
        local_t2p_l277_0aa4415d08_77 = value_77
        value_79 = local_t2p_l276_55f02fefb6_72
        value_80 = local_t2p_l277_0aa4415d08_77
        value_81 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_79, value_80, True)
        local_t2p_l278_ed361bf816_81 = value_81
        value_83 = local_t2p_l278_ed361bf816_81
        value_84 = local_t2p_l276_55f02fefb6_72
        value_85 = local_t2p_l277_0aa4415d08_77
        value_86 = local_t2p_l269_2fffba3d24_10
        value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86, True)
        value_88 = _Cell(value_87)
        value_89 = _Vector([value_88], 1)
        local_t2p_l279_6d31a1df08_89 = _Cell(value_89)
        value_91 = local_t2p_l279_6d31a1df08_89
        value_92 = value_91
        value_93 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_83, value_84, value_85, value_92, True)
        value_94 = value_93
        value_95 = local_t2p_l267_652bd99482_6
        return value_95
        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_96
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_70e79ea8ae = False
def fn____npm_cache_packages_e149b34141797f1bdf_70e79ea8ae(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_70e79ea8ae"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_70e79ea8ae, unit_73e301235121, unit_dd267c808d1e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_70e79ea8ae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_e as unit_dd267c808d1e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_70e79ea8ae = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_dd267c808d1e.fn____npm_cache_packages_e149b34141797f1bdf_3db7d6d4ae(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_dd267c808d1e.fn____npm_cache_packages_e149b34141797f1bdf_3db7d6d4ae, invoke, clone, state._function_code(unit_dd267c808d1e.fn____npm_cache_packages_e149b34141797f1bdf_3db7d6d4ae), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_memoizer_js:6434", "isRecursiveSchema", 1.0, "function isRecursiveSchema(inst) {\n    // z.compile never parses, so nothing would ever resolve a lazy for it; it runs once and already treats a throw here as recursive\n    return isRecursive(inst, new Set(), true) !== NONE;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
