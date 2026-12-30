# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_6d94ddd4a0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6d94ddd4a0(state, local_t2p_l163_2b47db7f96_0, local_t2p_l164_eedf7b2887_1, local_t2p_l165_e9f40e69ab_2, local_t2p_l166_17780fbaaa_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6d94ddd4a0"
    if not _by_value:
        local_t2p_l163_2b47db7f96_0 = local_t2p_l163_2b47db7f96_0._value if not local_t2p_l163_2b47db7f96_0._state else local_t2p_l163_2b47db7f96_0.get()
        local_t2p_l165_e9f40e69ab_2 = local_t2p_l165_e9f40e69ab_2._value if not local_t2p_l165_e9f40e69ab_2._state else local_t2p_l165_e9f40e69ab_2.get()
        local_t2p_l166_17780fbaaa_3 = local_t2p_l166_17780fbaaa_3._value if not local_t2p_l166_17780fbaaa_3._state else local_t2p_l166_17780fbaaa_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d94ddd4a0, unit_232313f05355, unit_4d89f1d7a209, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d94ddd4a0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d94ddd4a0 = True
    try:
        value_5 = local_t2p_l165_e9f40e69ab_2
        value_6 = local_t2p_l164_eedf7b2887_1._value if not local_t2p_l164_eedf7b2887_1._state else local_t2p_l164_eedf7b2887_1.get()
        value_7 = "Cannot parse a reference cycle that closes through a transform"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = _Cell(value_8)
        value_10 = _Vector([value_9], 1)
        local_t2p_l167_539316a31d_10 = _Cell(value_10)
        value_12 = local_t2p_l167_539316a31d_10
        value_13 = value_12
        value_14 = local_t2p_l163_2b47db7f96_0
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_14, True)
        value_16 = local_t2p_l166_17780fbaaa_3
        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsSuperConstructValueAt_9_3e86d2dade(state, value_5, value_6, value_13, value_15, value_16, True)
        local_t2p_l164_eedf7b2887_1._value = value_17
        local_t2p_l164_eedf7b2887_1._state = 0
        value_18 = local_t2p_l164_eedf7b2887_1._value if not local_t2p_l164_eedf7b2887_1._state else local_t2p_l164_eedf7b2887_1.get()
        local_t2p_l168_b0cb593167_18 = value_18
        value_20 = "name"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        local_t2p_l169_cfb1510321_21 = value_21
        value_23 = "ZodCyclicError"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        local_t2p_l170_ee05324780_24 = value_24
        value_26 = local_t2p_l168_b0cb593167_18
        value_27 = local_t2p_l169_cfb1510321_21
        value_28 = local_t2p_l170_ee05324780_24
        value_29 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_26, value_27, value_28, True, True)
        value_30 = local_t2p_l170_ee05324780_24
        value_31 = value_30
        value_32 = value_31
        value_33 = local_t2p_l164_eedf7b2887_1._value if not local_t2p_l164_eedf7b2887_1._state else local_t2p_l164_eedf7b2887_1.get()
        return value_33
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_67cdcb1e6c = False
def fn____npm_cache_packages_e149b34141797f1bdf_67cdcb1e6c(state, local_t2p_l213_82c75efeee_0, local_t2p_l214_0cab2ba1c0_1, local_t2p_l215_d22d0faa12_2, local_t2p_l216_8c17a7d239_3, local_t2p_l217_b4ca42f6f8_4, local_t2p_l218_d0778f7314_5, local_t2p_l219_02df5149c4_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_67cdcb1e6c"
    if not _by_value:
        local_t2p_l213_82c75efeee_0 = local_t2p_l213_82c75efeee_0._value if not local_t2p_l213_82c75efeee_0._state else local_t2p_l213_82c75efeee_0.get()
        local_t2p_l214_0cab2ba1c0_1 = local_t2p_l214_0cab2ba1c0_1._value if not local_t2p_l214_0cab2ba1c0_1._state else local_t2p_l214_0cab2ba1c0_1.get()
        local_t2p_l218_d0778f7314_5 = local_t2p_l218_d0778f7314_5._value if not local_t2p_l218_d0778f7314_5._state else local_t2p_l218_d0778f7314_5.get()
        local_t2p_l219_02df5149c4_6 = local_t2p_l219_02df5149c4_6._value if not local_t2p_l219_02df5149c4_6._state else local_t2p_l219_02df5149c4_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_67cdcb1e6c, unit_2b68c174cbd6, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8b34cb6ffd73, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_67cdcb1e6c:
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_7 as unit_2b68c174cbd6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_67cdcb1e6c = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "answer", True, True)
        local_t2p_l220_e44eb8cb0e_8 = value_8
        value_10 = local_t2p_l220_e44eb8cb0e_8
        value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_39a64324ee
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_11, "NONE", True)
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_12, True)
        value_14 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l221_d6c300ab65_14 = value_14
        value_16 = local_t2p_l221_d6c300ab65_14
        value_17 = "ownKeys"
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
        value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_16, value_18, True)
        local_t2p_l222_6f0d581dde_19 = value_19
        value_21 = local_t2p_l221_d6c300ab65_14
        value_22 = local_t2p_l222_6f0d581dde_19
        value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_21, value_22, True)
        local_t2p_l223_5ab93ccfa9_23 = value_23
        value_25 = local_t2p_l223_5ab93ccfa9_23
        value_26 = local_t2p_l221_d6c300ab65_14
        value_27 = local_t2p_l222_6f0d581dde_19
        value_28 = local_t2p_l218_d0778f7314_5
        value_29 = _Cell(value_28)
        value_30 = _Vector([value_29], 1)
        local_t2p_l224_cf6aece5de_30 = _Cell(value_30)
        value_32 = local_t2p_l224_cf6aece5de_30
        value_33 = value_32
        value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_25, value_26, value_27, value_33, True)
        value_35 = value_34
        value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_35, True)
        local_t2p_l225_a8efe57cb0_36 = value_36
        value_38 = local_t2p_l225_a8efe57cb0_36
        value_39 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_38, 0.0, True)
        local_t2p_l226_6c9e9c148d_39 = value_39
        value_41 = None
        try:
            try:
                while True:
                    value_43 = local_t2p_l226_6c9e9c148d_39
                    value_44 = value_43 >= 0.0
                    value_45 = value_44
                    if not value_45:
                        break
                    try:
                        def value_46():
                            nonlocal local_t2p_l213_82c75efeee_0, local_t2p_l214_0cab2ba1c0_1, local_t2p_l218_d0778f7314_5, local_t2p_l219_02df5149c4_6, local_t2p_l226_6c9e9c148d_39
                            value_47 = local_t2p_l225_a8efe57cb0_36
                            value_48 = local_t2p_l226_6c9e9c148d_39
                            value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_47, value_48, True)
                            local_t2p_l227_2d4d13c241_49 = value_49
                            value_51 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "desc", False, True)
                            local_t2p_l228_6a7fb1bc94_51 = value_51
                            value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "child", False, True)
                            local_t2p_l229_5aaa784563_53 = value_53
                            value_55 = local_t2p_l228_6a7fb1bc94_51
                            value_56 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                            local_t2p_l230_8e22a7c75d_56 = value_56
                            value_58 = local_t2p_l230_8e22a7c75d_56
                            value_59 = "getOwnPropertyDescriptor"
                            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
                            value_61 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_58, value_60, True)
                            local_t2p_l231_a364d5672e_61 = value_61
                            value_63 = local_t2p_l230_8e22a7c75d_56
                            value_64 = local_t2p_l231_a364d5672e_61
                            value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_63, value_64, True)
                            local_t2p_l232_30d45adcf1_65 = value_65
                            value_67 = local_t2p_l232_30d45adcf1_65
                            value_68 = local_t2p_l230_8e22a7c75d_56
                            value_69 = local_t2p_l231_a364d5672e_61
                            value_70 = local_t2p_l218_d0778f7314_5
                            value_71 = _Cell(value_70)
                            value_72 = local_t2p_l227_2d4d13c241_49
                            value_73 = _Cell(value_72)
                            value_74 = _Vector([value_71, value_73], 2)
                            local_t2p_l233_e0ea624ee3_74 = _Cell(value_74)
                            value_76 = local_t2p_l233_e0ea624ee3_74
                            value_77 = value_76
                            value_78 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_67, value_68, value_69, value_77, True)
                            value_79 = value_78
                            value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_55, value_79, True)
                            value_81 = local_t2p_l219_02df5149c4_6
                            local_t2p_l234_99f8724dff_81 = value_81
                            value_83 = local_t2p_l234_99f8724dff_81
                            value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_83, True)
                            if value_84:
                                value_86 = local_t2p_l228_6a7fb1bc94_51
                                value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86, True)
                                value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_87, "enumerable", True)
                                value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_88, True)
                                value_90 = not (value_89)
                                value_91 = value_90
                                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_91,))
                                value_85 = value_92
                            else:
                                value_93 = local_t2p_l234_99f8724dff_81
                                value_85 = value_93
                            value_94 = value_85
                            value_95 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_94, True)
                            if value_95:
                                raise _Continue()
                            else:
                                pass
                            value_96 = local_t2p_l229_5aaa784563_53
                            value_97 = local_t2p_l228_6a7fb1bc94_51
                            value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97, True)
                            value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_98, "get", True)
                            value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_99, True)
                            if value_100:
                                value_102 = state.global____npm_cache_packages_e149b34141797f1bdf_c90c5a8e6d
                                value_102 = value_102._value if not value_102._state else value_102.get()
                                value_103 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_102, "ASSUMED", True)
                                value_101 = value_103
                            else:
                                value_104 = local_t2p_l228_6a7fb1bc94_51
                                value_105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_104, True)
                                value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_105, "value", True)
                                local_t2p_l235_26c22d455c_106 = value_106
                                value_108 = local_t2p_l235_26c22d455c_106
                                value_109 = value_108.tag
                                value_110 = value_109 == 0
                                value_111 = value_110
                                if not value_110:
                                    value_112 = local_t2p_l235_26c22d455c_106
                                    value_113 = value_112.tag
                                    value_114 = value_113 == 1
                                    value_111 = value_114
                                if value_111:
                                    value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_115 = value_116
                                else:
                                    value_117 = local_t2p_l235_26c22d455c_106
                                    value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_117, "_zod", True)
                                    value_115 = value_118
                                value_119 = value_115
                                value_120 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_119, True)
                                if value_120:
                                    def value_122():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_f463f8a4a7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_122()
                                        return _Function(unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_f463f8a4a7, invoke, clone, state._function_code(unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_f463f8a4a7), (state, ))
                                    value_123 = value_122()
                                    value_124 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_memoizer_js:996", "isRecursive", 3.0, "function isRecursive(inst, stack, resolve) {\n    const cached = recursive.get(inst);\n    if (cached !== undefined)\n        return cached ? PROVEN : NONE;\n    // Relative to the walk in progress, so not cached.\n    if (stack.has(inst))\n        return PROVEN;\n    stack.add(inst);\n    let result = NONE;\n    const check = (child) => {\n        if (result !== PROVEN && child?._zod) {\n            const answer = isRecursive(child, stack, resolve);\n            if (answer > result)\n                result = answer;\n        }\n    };\n    // `Reflect.ownKeys` rather than `Object.keys`, so a cycle through a declared symbol key is still seen\n    const shape = (sh, spread) => {\n        let answer = NONE;\n        for (const key of Reflect.ownKeys(sh)) {\n            const desc = Object.getOwnPropertyDescriptor(sh, key);\n            // an object resolves its shape by spread, so a key it does not enumerate is never parsed; `z.properties` reads every own key and so keeps them all\n            if (spread && !desc.enumerable)\n                continue;\n            // resolving runs user code, and a factory mints a fresh subtree per read, so an edge the walk can't follow counts as a cycle\n            const child = desc.get ? ASSUMED : desc.value?._zod ? isRecursive(desc.value, stack, resolve) : NONE;\n            if (child > answer)\n                answer = child;\n        }\n        return answer;\n    };\n    const merge = (answer) => {\n        if (answer > result)\n            result = answer;\n    };\n    const def = inst._zod.def;\n    const kind = def.type;\n    switch (kind) {\n        case \"object\": {\n            const raw = util.rawShape(def);\n            // a def with no raw shape answers `shape` from an accessor of its own, and running that can mint a whole fresh subtree\n            merge(raw ? shape(raw, true) : ASSUMED);\n            check(def.catchall);\n            break;\n        }\n        case \"array\":\n            check(def.element);\n            break;\n        case \"tuple\":\n            for (const el of def.items)\n                check(el);\n            check(def.rest);\n            break;\n        case \"record\":\n        case \"map\":\n            check(def.keyType);\n            check(def.valueType);\n            break;\n        case \"set\":\n            check(def.valueType);\n            break;\n        case \"union\":\n            for (const el of def.options)\n                check(el);\n            break;\n        case \"intersection\":\n            check(def.left);\n            check(def.right);\n            break;\n        case \"optional\":\n        case \"nullable\":\n        case \"default\":\n        case \"prefault\":\n        case \"catch\":\n        case \"readonly\":\n        case \"nonoptional\":\n        case \"promise\":\n        case \"success\":\n            check(def.innerType);\n            break;\n        case \"pipe\":\n            check(def.in);\n            check(def.out);\n            break;\n        case \"function\":\n            check(def.input);\n            check(def.output);\n            break;\n        // `$ZodLazy` caches its inner on the def, so a resolved edge is followed exactly\n        case \"lazy\": {\n            const inner = def._cachedInner ?? (resolve ? inst._zod.innerType : undefined);\n            // walked with resolution off: one hop sees past the deferral, and a lazy that yields only another unresolved lazy is generative, so it stops there\n            merge(inner ? isRecursive(inner, stack, false) : ASSUMED);\n            break;\n        }\n        // a leaf by choice: `parts` are regex fragments, not data positions\n        case \"template_literal\":\n        // leaves\n        case \"string\":\n        case \"number\":\n        case \"int\":\n        case \"boolean\":\n        case \"bigint\":\n        case \"symbol\":\n        case \"undefined\":\n        case \"null\":\n        case \"void\":\n        case \"never\":\n        case \"any\":\n        case \"unknown\":\n        case \"date\":\n        case \"nan\":\n        case \"enum\":\n        case \"literal\":\n        case \"file\":\n        case \"transform\":\n        case \"custom\":\n            break;\n        default: {\n            // a new built-in kind becomes a compile error here\n            kind;\n            // a user-defined kind can still hold children, and only its author knows where, so fall back to scanning the def — skipping accessors, since reading one can run user code\n            for (const key in def) {\n                const desc = Object.getOwnPropertyDescriptor(def, key);\n                if (!desc || desc.get)\n                    continue;\n                const value = desc.value;\n                if (!value || typeof value !== \"object\")\n                    continue;\n                if (value._zod)\n                    check(value);\n                else if (Array.isArray(value))\n                    for (const el of value)\n                        check(el);\n            }\n        }\n    }\n    stack.delete(inst);\n    return settle(inst, result);\n}", True, True, value_123, True)
                                    value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_126 = local_t2p_l228_6a7fb1bc94_51
                                    value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126, True)
                                    value_128 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_127, "value", True)
                                    value_129 = _Cell(value_128)
                                    value_130 = local_t2p_l213_82c75efeee_0
                                    value_131 = _Cell(value_130)
                                    value_132 = local_t2p_l214_0cab2ba1c0_1
                                    value_133 = _Cell(value_132)
                                    value_134 = _Vector([value_129, value_131, value_133], 3)
                                    local_t2p_l236_fe30b3e5b5_134 = _Cell(value_134)
                                    value_136 = local_t2p_l236_fe30b3e5b5_134
                                    value_137 = value_136
                                    value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_124, value_125, value_137, "isRecursive", True, True)
                                    value_121 = value_138
                                else:
                                    value_139 = state.global____npm_cache_packages_e149b34141797f1bdf_39a64324ee
                                    value_139 = value_139._value if not value_139._state else value_139.get()
                                    value_140 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_139, "NONE", True)
                                    value_121 = value_140
                                value_101 = value_121
                            value_141 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_96, value_101, True)
                            value_142 = local_t2p_l229_5aaa784563_53
                            value_143 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_142, True)
                            value_144 = local_t2p_l220_e44eb8cb0e_8
                            value_145 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_144, True)
                            value_146 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_143, value_145, "Gt", True)
                            value_147 = value_146
                            value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_147,))
                            value_149 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_148, True)
                            if value_149:
                                value_150 = local_t2p_l229_5aaa784563_53
                                value_151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_150, True)
                                local_t2p_l237_c486ecb3d7_151 = value_151
                                value_153 = local_t2p_l220_e44eb8cb0e_8
                                value_154 = local_t2p_l237_c486ecb3d7_151
                                value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_153, value_154, True)
                                value_156 = local_t2p_l237_c486ecb3d7_151
                                value_157 = value_156
                                value_158 = value_157
                            else:
                                pass
                        value_46()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_159():
                            nonlocal local_t2p_l213_82c75efeee_0, local_t2p_l214_0cab2ba1c0_1, local_t2p_l218_d0778f7314_5, local_t2p_l219_02df5149c4_6, local_t2p_l226_6c9e9c148d_39
                            value_160 = local_t2p_l225_a8efe57cb0_36
                            value_161 = local_t2p_l226_6c9e9c148d_39
                            value_162 = value_161 + 1.0
                            value_163 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_160, value_162, True)
                            local_t2p_l226_6c9e9c148d_39 = value_163
                        value_159()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_42:
                if value_42.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l238_82cc8a8f4f_163 = _Cell(value_42.value)
                    value_165 = None
                    try:
                        try:
                            def value_167():
                                nonlocal local_t2p_l213_82c75efeee_0, local_t2p_l214_0cab2ba1c0_1, local_t2p_l218_d0778f7314_5, local_t2p_l219_02df5149c4_6, local_t2p_l226_6c9e9c148d_39
                                value_168 = local_t2p_l225_a8efe57cb0_36
                                value_169 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_168, True)
                            value_167()
                        except _Thrown as value_166:
                            if value_166.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l239_4a1fc9c484_169 = _Cell(value_166.value)
                            else:
                                raise
                    except BaseException as value_166:
                        value_165 = value_166
                    if not isinstance(value_165, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_165):
                                pass
                        except BaseException as value_166:
                            value_165 = value_166
                    if value_165 is not None:
                        raise value_165
                    value_171 = local_t2p_l238_82cc8a8f4f_163._value if not local_t2p_l238_82cc8a8f4f_163._state else local_t2p_l238_82cc8a8f4f_163.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_171, True)
                else:
                    raise
        except BaseException as value_42:
            value_41 = value_42
        if not isinstance(value_41, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_41):
                    value_172 = local_t2p_l225_a8efe57cb0_36
                    value_173 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_172, True)
            except BaseException as value_42:
                value_41 = value_42
        if value_41 is not None:
            raise value_41
        value_174 = local_t2p_l220_e44eb8cb0e_8
        value_175 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_174, True)
        raise _Return(value_175)
        value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_176)
        return None
    except _Return as returned:
        return returned.value
