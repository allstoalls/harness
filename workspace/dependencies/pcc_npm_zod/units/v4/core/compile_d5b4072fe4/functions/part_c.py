# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_30267298c5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_30267298c5(state, local_t2p_l241_ea025e53d8_0, local_t2p_l242_b6edf2537f_1, local_t2p_l243_ca8ea9adc4_2, local_t2p_l244_a1c0e986e2_3, local_t2p_l245_2dbae27358_4, local_t2p_l246_0cb76d6b74_5, local_t2p_l247_8ba40fafca_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_30267298c5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_30267298c5, unit_232313f05355, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_932fa0dc201b, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_b33c606c9e38, unit_d79bc5f7d0bd, unit_e96060603661, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_30267298c5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_8 as unit_e96060603661
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_30267298c5 = True
    with state._heap.frame(state, (local_t2p_l241_ea025e53d8_0, local_t2p_l242_b6edf2537f_1, local_t2p_l243_ca8ea9adc4_2, local_t2p_l244_a1c0e986e2_3, local_t2p_l245_2dbae27358_4, local_t2p_l246_0cb76d6b74_5, local_t2p_l247_8ba40fafca_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("schemaConst")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l248_babe08786a_10 = value_10
                _roots.scopes[-1].append(local_t2p_l248_babe08786a_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = _Cell("runConst")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l249_fdaedc4341_14 = value_14
                _roots.scopes[-1].append(local_t2p_l249_fdaedc4341_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = _Cell("outVar")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l250_56655f14ae_18 = value_18
                _roots.scopes[-1].append(local_t2p_l250_56655f14ae_18)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_20 = local_t2p_l245_2dbae27358_4.get()
                        local_t2p_l251_ee109d0e5e_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l251_ee109d0e5e_20)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_22 = "definite"
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                        local_t2p_l252_8ef0626be3_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l252_8ef0626be3_23)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_25 = False
                            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
                            local_t2p_l253_976a7ba71d_26 = value_26
                            _roots.scopes[-1].append(local_t2p_l253_976a7ba71d_26)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l251_ee109d0e5e_20
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l252_8ef0626be3_23
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = local_t2p_l253_976a7ba71d_26
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(True)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_29, value_31, value_33, value_34)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = local_t2p_l253_976a7ba71d_26
                        value_37 = value_36
                    value_38 = _roots.keep(value_37)
            except (_Return, _Thrown) as _stmt_error:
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
                value_39 = local_t2p_l248_babe08786a_10
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185")
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell("addConstant")
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(2.0)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}")
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(True)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(True)
                _stmt_stack[-1].append(value_46)
                def value_47():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_47()
                    return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
                value_48 = _roots.keep(value_47())
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_41, value_42, value_43, value_44, value_45, value_46, value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                with _roots.heap.scope_context:
                    try:
                        value_54 = local_t2p_l245_2dbae27358_4.get()
                        value_55 = _Cell(value_54)
                        value_56 = local_t2p_l246_0cb76d6b74_5.get()
                        value_57 = _Cell(value_56)
                        value_58 = _Vector([value_55, value_57], 2)
                        local_t2p_l254_9eb1c5a67d_58 = _roots.bind(_Cell(value_58))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_60 = _roots.keep(local_t2p_l254_9eb1c5a67d_58)
                    value_61 = value_60
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell("addConstant")
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(True)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_51, value_53, value_62, value_63, value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_40, value_66)
            except (_Return, _Thrown) as _stmt_error:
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
                value_68 = local_t2p_l249_fdaedc4341_14
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185")
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell("addConstant")
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(2.0)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}")
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(True)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(True)
                _stmt_stack[-1].append(value_75)
                def value_76():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_76()
                    return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
                value_77 = _roots.keep(value_76())
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_70, value_71, value_72, value_73, value_74, value_75, value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_83 = local_t2p_l245_2dbae27358_4.get()
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:11004")
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell("runtimeRun")
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(2.0)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell("function runtimeRun(schema, value) {\n    const result = schema._zod.run({ value, issues: [] }, {});\n    if (result && typeof result.then === \"function\")\n        return INVALID;\n    const r = result;\n    return r.issues.length === 0 ? r.value : INVALID;\n}")
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(True)
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(True)
                        _stmt_stack[-1].append(value_90)
                        def value_91():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_700da8ae88(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_91()
                            return _Function(unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_700da8ae88, invoke, clone, state._function_code(unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_700da8ae88), (state, ))
                        value_92 = _roots.keep(value_91())
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_85, value_86, value_87, value_88, value_89, value_90, value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = _roots.keep(_Vector([value_84, value_95], 2))
                        local_t2p_l255_f3b5395029_96 = _roots.bind(_Cell(value_96))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_98 = _roots.keep(local_t2p_l255_f3b5395029_96)
                    value_99 = value_98
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell("addConstant")
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(True)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_80, value_82, value_100, value_101, value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_69, value_104)
            except (_Return, _Thrown) as _stmt_error:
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
                value_106 = local_t2p_l250_56655f14ae_18
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell("newVar")
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(1.0)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(True)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(True)
                _stmt_stack[-1].append(value_113)
                def value_114():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_114()
                    return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                value_115 = _roots.keep(value_114())
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_108, value_109, value_110, value_111, value_112, value_113, value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                with _roots.heap.scope_context:
                    try:
                        value_121 = local_t2p_l245_2dbae27358_4.get()
                        value_122 = _Cell(value_121)
                        value_123 = _Vector([value_122], 1)
                        local_t2p_l256_f6bd75e590_123 = _roots.bind(_Cell(value_123))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_125 = _roots.keep(local_t2p_l256_f6bd75e590_123)
                    value_126 = value_125
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell("newVar")
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(True)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_118, value_120, value_127, value_128, value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_107, value_131)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_133 = local_t2p_l244_a1c0e986e2_3.get()
                        local_t2p_l257_5f50f1db47_133 = value_133
                        _roots.scopes[-1].append(local_t2p_l257_5f50f1db47_133)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_135 = local_t2p_l257_5f50f1db47_133
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = "write"
                        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_137,))
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_136, value_139)
                        _stmt_stack[-1].append(value_140)
                        local_t2p_l258_e93f55970c_140 = value_140
                        _roots.scopes[-1].append(local_t2p_l258_e93f55970c_140)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_142 = local_t2p_l257_5f50f1db47_133
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = local_t2p_l258_e93f55970c_140
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_143, value_145)
                        _stmt_stack[-1].append(value_146)
                        local_t2p_l259_a965fa378c_146 = value_146
                        _roots.scopes[-1].append(local_t2p_l259_a965fa378c_146)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_148 = local_t2p_l259_a965fa378c_146
                    value_149 = _Cell(value_148)
                    _stmt_stack[-1].append(value_149)
                    value_150 = local_t2p_l257_5f50f1db47_133
                    value_151 = _Cell(value_150)
                    _stmt_stack[-1].append(value_151)
                    value_152 = local_t2p_l258_e93f55970c_140
                    value_153 = _Cell(value_152)
                    _stmt_stack[-1].append(value_153)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_154 = "const "
                            value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_154,))
                            _stmt_stack[-1].append(value_155)
                            value_156 = _Cell(value_155)
                            _stmt_stack[-1].append(value_156)
                            value_157 = local_t2p_l250_56655f14ae_18
                            value_158 = _Cell(value_157)
                            _stmt_stack[-1].append(value_158)
                            value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_158)
                            _stmt_stack[-1].append(value_159)
                            value_160 = _Cell(value_159)
                            _stmt_stack[-1].append(value_160)
                            value_161 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_160)
                            _stmt_stack[-1].append(value_161)
                            value_162 = _Cell(value_161)
                            _stmt_stack[-1].append(value_162)
                            value_163 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_156, value_162)
                            _stmt_stack[-1].append(value_163)
                            value_164 = _Cell(value_163)
                            _stmt_stack[-1].append(value_164)
                            value_165 = " = "
                            value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_165,))
                            _stmt_stack[-1].append(value_166)
                            value_167 = _Cell(value_166)
                            _stmt_stack[-1].append(value_167)
                            value_168 = local_t2p_l249_fdaedc4341_14
                            value_169 = _Cell(value_168)
                            _stmt_stack[-1].append(value_169)
                            value_170 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_169)
                            _stmt_stack[-1].append(value_170)
                            value_171 = _Cell(value_170)
                            _stmt_stack[-1].append(value_171)
                            value_172 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_171)
                            _stmt_stack[-1].append(value_172)
                            value_173 = _Cell(value_172)
                            _stmt_stack[-1].append(value_173)
                            value_174 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_167, value_173)
                            _stmt_stack[-1].append(value_174)
                            value_175 = _Cell(value_174)
                            _stmt_stack[-1].append(value_175)
                            value_176 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_164, value_175)
                            _stmt_stack[-1].append(value_176)
                            value_177 = _Cell(value_176)
                            _stmt_stack[-1].append(value_177)
                            value_178 = "("
                            value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_178,))
                            _stmt_stack[-1].append(value_179)
                            value_180 = _Cell(value_179)
                            _stmt_stack[-1].append(value_180)
                            value_181 = local_t2p_l248_babe08786a_10
                            value_182 = _Cell(value_181)
                            _stmt_stack[-1].append(value_182)
                            value_183 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_182)
                            _stmt_stack[-1].append(value_183)
                            value_184 = _Cell(value_183)
                            _stmt_stack[-1].append(value_184)
                            value_185 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_184)
                            _stmt_stack[-1].append(value_185)
                            value_186 = _Cell(value_185)
                            _stmt_stack[-1].append(value_186)
                            value_187 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_180, value_186)
                            _stmt_stack[-1].append(value_187)
                            value_188 = _Cell(value_187)
                            _stmt_stack[-1].append(value_188)
                            value_189 = ", "
                            value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_189,))
                            _stmt_stack[-1].append(value_190)
                            value_191 = _Cell(value_190)
                            _stmt_stack[-1].append(value_191)
                            value_192 = local_t2p_l247_8ba40fafca_6.get()
                            _stmt_stack[-1].append(value_192)
                            value_193 = _Cell(value_192)
                            _stmt_stack[-1].append(value_193)
                            value_194 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_193)
                            _stmt_stack[-1].append(value_194)
                            value_195 = _Cell(value_194)
                            _stmt_stack[-1].append(value_195)
                            value_196 = ");"
                            value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_196,))
                            _stmt_stack[-1].append(value_197)
                            value_198 = _Cell(value_197)
                            _stmt_stack[-1].append(value_198)
                            value_199 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_195, value_198)
                            _stmt_stack[-1].append(value_199)
                            value_200 = _Cell(value_199)
                            _stmt_stack[-1].append(value_200)
                            value_201 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_191, value_200)
                            _stmt_stack[-1].append(value_201)
                            value_202 = _Cell(value_201)
                            _stmt_stack[-1].append(value_202)
                            value_203 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_188, value_202)
                            _stmt_stack[-1].append(value_203)
                            value_204 = _Cell(value_203)
                            _stmt_stack[-1].append(value_204)
                            value_205 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_177, value_204)
                            _stmt_stack[-1].append(value_205)
                            value_206 = _Cell(value_205)
                            _stmt_stack[-1].append(value_206)
                            value_207 = _roots.keep(_Vector([value_206], 1))
                            local_t2p_l260_14554628c3_207 = _roots.bind(_Cell(value_207))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_209 = _roots.keep(local_t2p_l260_14554628c3_207)
                        value_210 = value_209
                    value_211 = _Cell(value_210)
                    _stmt_stack[-1].append(value_211)
                    value_212 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_149, value_151, value_153, value_211)
                    _stmt_stack[-1].append(value_212)
                    value_213 = value_212
            except (_Return, _Thrown) as _stmt_error:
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
                        value_214 = local_t2p_l244_a1c0e986e2_3.get()
                        local_t2p_l261_2cf8e99793_214 = value_214
                        _roots.scopes[-1].append(local_t2p_l261_2cf8e99793_214)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_216 = local_t2p_l261_2cf8e99793_214
                        value_217 = _Cell(value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = "write"
                        value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_218,))
                        _stmt_stack[-1].append(value_219)
                        value_220 = _Cell(value_219)
                        _stmt_stack[-1].append(value_220)
                        value_221 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_217, value_220)
                        _stmt_stack[-1].append(value_221)
                        local_t2p_l262_1a84a42345_221 = value_221
                        _roots.scopes[-1].append(local_t2p_l262_1a84a42345_221)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_223 = local_t2p_l261_2cf8e99793_214
                        value_224 = _Cell(value_223)
                        _stmt_stack[-1].append(value_224)
                        value_225 = local_t2p_l262_1a84a42345_221
                        value_226 = _Cell(value_225)
                        _stmt_stack[-1].append(value_226)
                        value_227 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_224, value_226)
                        _stmt_stack[-1].append(value_227)
                        local_t2p_l263_8a9df07565_227 = value_227
                        _roots.scopes[-1].append(local_t2p_l263_8a9df07565_227)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_229 = local_t2p_l263_8a9df07565_227
                    value_230 = _Cell(value_229)
                    _stmt_stack[-1].append(value_230)
                    value_231 = local_t2p_l261_2cf8e99793_214
                    value_232 = _Cell(value_231)
                    _stmt_stack[-1].append(value_232)
                    value_233 = local_t2p_l262_1a84a42345_221
                    value_234 = _Cell(value_233)
                    _stmt_stack[-1].append(value_234)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_235 = "if ("
                            value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_235,))
                            _stmt_stack[-1].append(value_236)
                            value_237 = _Cell(value_236)
                            _stmt_stack[-1].append(value_237)
                            value_238 = local_t2p_l250_56655f14ae_18
                            value_239 = _Cell(value_238)
                            _stmt_stack[-1].append(value_239)
                            value_240 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_239)
                            _stmt_stack[-1].append(value_240)
                            value_241 = _Cell(value_240)
                            _stmt_stack[-1].append(value_241)
                            value_242 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_241)
                            _stmt_stack[-1].append(value_242)
                            value_243 = _Cell(value_242)
                            _stmt_stack[-1].append(value_243)
                            value_244 = " === INVALID) return INVALID;"
                            value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_244,))
                            _stmt_stack[-1].append(value_245)
                            value_246 = _Cell(value_245)
                            _stmt_stack[-1].append(value_246)
                            value_247 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_243, value_246)
                            _stmt_stack[-1].append(value_247)
                            value_248 = _Cell(value_247)
                            _stmt_stack[-1].append(value_248)
                            value_249 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_237, value_248)
                            _stmt_stack[-1].append(value_249)
                            value_250 = _Cell(value_249)
                            _stmt_stack[-1].append(value_250)
                            value_251 = _roots.keep(_Vector([value_250], 1))
                            local_t2p_l264_f5e4a8caf5_251 = _roots.bind(_Cell(value_251))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_253 = _roots.keep(local_t2p_l264_f5e4a8caf5_251)
                        value_254 = value_253
                    value_255 = _Cell(value_254)
                    _stmt_stack[-1].append(value_255)
                    value_256 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_230, value_232, value_234, value_255)
                    _stmt_stack[-1].append(value_256)
                    value_257 = value_256
            except (_Return, _Thrown) as _stmt_error:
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
                value_258 = local_t2p_l250_56655f14ae_18
                value_259 = _Cell(value_258)
                _stmt_stack[-1].append(value_259)
                value_260 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_259)
                _stmt_stack[-1].append(value_260)
                _roots.operands[0].append(value_260)
                return value_260
            except (_Return, _Thrown) as _stmt_error:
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
                value_261 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_261)
                return value_261
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bf8ee62717 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bf8ee62717(state, local_t2p_l540_bee0969299_0, local_t2p_l541_21c83f85b0_1, local_t2p_l542_38d677de85_2, local_t2p_l543_2f6cc98940_3, local_t2p_l544_4bfd037262_4, local_t2p_l545_923cc8f8e1_5, local_t2p_l546_a6850d7b55_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bf8ee62717"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf8ee62717, unit_232313f05355, unit_67ea2f6cc884, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf8ee62717:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf8ee62717 = True
    with state._heap.frame(state, (local_t2p_l540_bee0969299_0, local_t2p_l541_21c83f85b0_1, local_t2p_l542_38d677de85_2, local_t2p_l543_2f6cc98940_3, local_t2p_l544_4bfd037262_4, local_t2p_l545_923cc8f8e1_5, local_t2p_l546_a6850d7b55_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("propAccessor")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l547_9596fa1b52_10 = value_10
                _roots.scopes[-1].append(local_t2p_l547_9596fa1b52_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l547_9596fa1b52_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = ""
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l546_a6850d7b55_6.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_16, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = "["
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_26 = _Cell("JSON")
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(True)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_26, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l548_ea772ff224_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l548_ea772ff224_28)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_30 = local_t2p_l548_ea772ff224_28
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = "stringify"
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_31, value_34)
                        _stmt_stack[-1].append(value_35)
                        local_t2p_l549_ee579b0f4e_35 = value_35
                        _roots.scopes[-1].append(local_t2p_l549_ee579b0f4e_35)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_37 = local_t2p_l548_ea772ff224_28
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l549_ee579b0f4e_35
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_38, value_40)
                        _stmt_stack[-1].append(value_41)
                        local_t2p_l550_f2642d36b1_41 = value_41
                        _roots.scopes[-1].append(local_t2p_l550_f2642d36b1_41)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = local_t2p_l550_f2642d36b1_41
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = local_t2p_l548_ea772ff224_28
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = local_t2p_l549_ee579b0f4e_35
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_49 = local_t2p_l545_923cc8f8e1_5.get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell("property")
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_50, value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _roots.keep(_Vector([value_53], 1))
                            local_t2p_l551_4aa9d21e64_54 = _roots.bind(_Cell(value_54))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_56 = _roots.keep(local_t2p_l551_4aa9d21e64_54)
                        value_57 = value_56
                    value_58 = _Cell(value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_44, value_46, value_48, value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = value_59
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = "]"
                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_63, value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_25, value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_22, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_72)
            except (_Return, _Thrown) as _stmt_error:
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
                value_74 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:34243")
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell("generateCheck")
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(4.0)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell("function generateCheck(doc, ctx, schema, accessor, needsValue = true) {\n    const def = schema._zod.def;\n    const type = def.type;\n    // A coercing schema would compile to the bare type test and reject what it should convert; inside a union that reads as a rejected branch, so refuse at codegen.\n    if (def.coerce) {\n        throw new ZodCompileUnsupportedError(`coercion (z.coerce.${type}())`);\n    }\n    // A node builds its output when its caller reads one, or when it carries checks of its own, since a check reads what was built. One polarity for the whole walk: this is what the node does, and it is what its children are told they need.\n    const buildsValue = needsValue || !!def.checks?.length;\n    let typeAccessor;\n    switch (type) {\n        case \"string\":\n            typeAccessor = generateStringCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"number\":\n            typeAccessor = generateNumberCheck(doc, schema, accessor);\n            break;\n        case \"boolean\":\n            typeAccessor = generateBooleanCheck(doc, accessor);\n            break;\n        case \"bigint\":\n            typeAccessor = generateBigIntCheck(doc, schema, accessor);\n            break;\n        case \"symbol\":\n            typeAccessor = generateSymbolCheck(doc, accessor);\n            break;\n        case \"undefined\":\n            typeAccessor = generateUndefinedCheck(doc, accessor);\n            break;\n        case \"null\":\n            typeAccessor = generateNullCheck(doc, accessor);\n            break;\n        case \"any\":\n        case \"unknown\":\n            // No check needed - pass through\n            typeAccessor = accessor;\n            break;\n        case \"never\":\n            doc.write(\"return INVALID;\");\n            typeAccessor = accessor;\n            break;\n        case \"void\":\n            typeAccessor = generateVoidCheck(doc, accessor);\n            break;\n        case \"nan\":\n            typeAccessor = generateNaNCheck(doc, accessor);\n            break;\n        case \"date\":\n            typeAccessor = generateDateCheck(doc, accessor);\n            break;\n        case \"object\":\n            typeAccessor = generateObjectCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"optional\":\n            typeAccessor = generateOptionalCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"nullable\":\n            typeAccessor = generateNullableCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"array\":\n            typeAccessor = generateArrayCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"literal\":\n            typeAccessor = generateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"enum\":\n            typeAccessor = generateEnumCheck(doc, ctx, schema, accessor);\n            break;\n        case \"readonly\": {\n            const innerOut = generateWrapperCheck(doc, ctx, schema, accessor);\n            // Runtime freezes the parsed value (schemas.ts handleReadonlyResult).\n            const frozenVar = newVar(ctx);\n            doc.write(`const ${frozenVar} = Object.freeze(${innerOut});`);\n            typeAccessor = frozenVar;\n            break;\n        }\n        case \"success\":\n            // Runtime output is `issues.length === 0`. The fast path only reaches\n            // here when the inner check passed (failure returns INVALID and the\n            // runtime fallback reproduces the inner issues), so the output is\n            // always `true`.\n            generateWrapperCheck(doc, ctx, schema, accessor);\n            typeAccessor = \"true\";\n            break;\n        case \"default\":\n        case \"prefault\":\n            typeAccessor = generateDefaultCheck(doc, ctx, schema, accessor);\n            break;\n        case \"nonoptional\":\n            typeAccessor = generateNonOptionalCheck(doc, ctx, schema, accessor);\n            break;\n        case \"tuple\":\n            typeAccessor = generateTupleCheck(doc, ctx, schema, accessor);\n            break;\n        case \"union\":\n            typeAccessor = generateUnionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"intersection\":\n            typeAccessor = generateIntersectionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"record\":\n            typeAccessor = generateRecordCheck(doc, ctx, schema, accessor);\n            break;\n        case \"map\":\n            typeAccessor = generateMapCheck(doc, ctx, schema, accessor);\n            break;\n        case \"set\":\n            typeAccessor = generateSetCheck(doc, ctx, schema, accessor);\n            break;\n        case \"file\":\n            typeAccessor = generateFileCheck(doc, accessor);\n            break;\n        case \"template_literal\":\n            typeAccessor = generateTemplateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"lazy\":\n            typeAccessor = generateLazyCheck(doc, ctx, schema, accessor);\n            break;\n        case \"pipe\":\n            typeAccessor = generatePipeCheck(doc, ctx, schema, accessor);\n            break;\n        case \"custom\":\n            typeAccessor = generateCustomCheck(doc, ctx, schema, accessor);\n            break;\n        case \"transform\":\n            typeAccessor = generateTransformCheck(doc, ctx, schema, accessor);\n            break;\n        case \"catch\":\n            typeAccessor = generateCatchCheck(doc, ctx, schema, accessor);\n            break;\n        default: {\n            void type;\n            throw new ZodCompileUnsupportedError(`schema type ${type}`);\n        }\n    }\n    // a node that built nothing has no checks to run: not building requires an empty check list\n    if (typeAccessor === null)\n        return null;\n    // Generate checks after the type-specific validation (may transform value)\n    return generateChecks(doc, ctx, schema, typeAccessor);\n}")
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(True)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(True)
                _stmt_stack[-1].append(value_79)
                def value_80():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_80()
                    return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d), (state, ))
                value_81 = _roots.keep(value_80())
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_74, value_75, value_76, value_77, value_78, value_79, value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_87 = local_t2p_l543_2f6cc98940_3.get()
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = local_t2p_l544_4bfd037262_4.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = local_t2p_l545_923cc8f8e1_5.get()
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell("schema")
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_92, value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = local_t2p_l547_9596fa1b52_10
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = _roots.keep(_Vector([value_88, value_90, value_95, value_99], 4))
                        local_t2p_l552_26016538c9_100 = _roots.bind(_Cell(value_100))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_102 = _roots.keep(local_t2p_l552_26016538c9_100)
                    value_103 = value_102
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell("generateCheck")
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(True)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_84, value_86, value_104, value_105, value_106)
                _stmt_stack[-1].append(value_107)
            except (_Return, _Thrown) as _stmt_error:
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
                value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_108)
                return value_108
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_85119a8bca = False
def fn____npm_cache_packages_e149b34141797f1bdf_85119a8bca(state, local_t2p_l971_7d5ffef7e2_0, local_t2p_l972_aad8dd7193_1, local_t2p_l973_88efa1536a_2, local_t2p_l974_6c445a6902_3, local_t2p_l975_343ca477a0_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_85119a8bca"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_85119a8bca, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_85119a8bca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_85119a8bca = True
    with state._heap.frame(state, (local_t2p_l971_7d5ffef7e2_0, local_t2p_l972_aad8dd7193_1, local_t2p_l973_88efa1536a_2, local_t2p_l974_6c445a6902_3, local_t2p_l975_343ca477a0_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l974_6c445a6902_3.get()
                        local_t2p_l976_f1addb610b_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l976_f1addb610b_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l976_f1addb610b_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "write"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l977_5ddcbbd744_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l977_5ddcbbd744_13)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_15 = local_t2p_l976_f1addb610b_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l977_5ddcbbd744_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l978_83591d0c96_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l978_83591d0c96_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l978_83591d0c96_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l976_f1addb610b_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l977_5ddcbbd744_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_27 = "if ("
                            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l975_343ca477a0_4.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = " !== null) return INVALID;"
                            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_33, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_29, value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _roots.keep(_Vector([value_40], 1))
                            local_t2p_l979_34bd622c05_41 = _roots.bind(_Cell(value_41))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_43 = _roots.keep(local_t2p_l979_34bd622c05_41)
                        value_44 = value_43
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = value_46
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l975_343ca477a0_4.get()
                _roots.operands[0].append(value_48)
                return value_48
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_49)
                return value_49
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0b0276e616 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0b0276e616(state, local_t2p_l1775_97ccce7152_0, local_t2p_l1776_f2ca7f733e_1, local_t2p_l1777_47f7a2cd25_2, local_t2p_l1778_85a84d4ab1_3, local_t2p_l1779_f7c40e9cf6_4, local_t2p_l1780_ea4bdc3f08_5, local_t2p_l1781_1b4cc8ff69_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0b0276e616"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b0276e616, unit_232313f05355, unit_27fa1200fdb8, unit_2fd2b32da27f, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b0a1f694f5e0, unit_b33c606c9e38, unit_d79bc5f7d0bd, unit_d8c8de904049, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b0276e616:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_1 as unit_b0a1f694f5e0
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_7 as unit_d8c8de904049
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b0276e616 = True
    with state._heap.frame(state, (local_t2p_l1775_97ccce7152_0, local_t2p_l1776_f2ca7f733e_1, local_t2p_l1777_47f7a2cd25_2, local_t2p_l1778_85a84d4ab1_3, local_t2p_l1779_f7c40e9cf6_4, local_t2p_l1780_ea4bdc3f08_5, local_t2p_l1781_1b4cc8ff69_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("discVar")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1782_c3dc9bbc4e_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = _Cell("outputVar")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1783_c846255eaf_14 = _roots.bind(_Cell(value_14))
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = _Cell("firstBranch")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1784_efa9f9f464_18 = _roots.bind(_Cell(value_18))
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = _Cell("claimed")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l1785_f7aec42a27_22 = _roots.bind(_Cell(value_22))
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = local_t2p_l1780_ea4bdc3f08_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("unionFallback")
                _stmt_stack[-1].append(value_26)
                value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_28)
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell("ZodCompileUnsupportedError")
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_31, value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        with _roots.heap.scope_context:
                            try:
                                value_35 = "discriminated union with unionFallback"
                                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                                value_37 = _Cell(value_36)
                                value_38 = _Vector([value_37], 1)
                                local_t2p_l1786_18075c2c29_38 = _roots.bind(_Cell(value_38))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_40 = _roots.keep(local_t2p_l1786_18075c2c29_38)
                            value_41 = value_40
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_34, value_42)
                        _stmt_stack[-1].append(value_43)
                        raise _Thrown("_exception_e18b50ad06c684", value_43, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_44 = local_t2p_l1780_ea4bdc3f08_5.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("options")
                _stmt_stack[-1].append(value_46)
                value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_45, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("length")
                _stmt_stack[-1].append(value_49)
                value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_48, value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = 0.0
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_52,))
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_51, value_54)
                value_56 = value_55
                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_56,))
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_58)
                if value_59:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_60 = local_t2p_l1778_85a84d4ab1_3.get()
                                local_t2p_l1787_4c4167fdca_60 = value_60
                                _roots.scopes[-1].append(local_t2p_l1787_4c4167fdca_60)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_62 = local_t2p_l1787_4c4167fdca_60
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = "write"
                                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                                _stmt_stack[-1].append(value_65)
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_63, value_66)
                                _stmt_stack[-1].append(value_67)
                                local_t2p_l1788_4e6c2848ab_67 = value_67
                                _roots.scopes[-1].append(local_t2p_l1788_4e6c2848ab_67)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_69 = local_t2p_l1787_4c4167fdca_60
                                value_70 = _Cell(value_69)
                                _stmt_stack[-1].append(value_70)
                                value_71 = local_t2p_l1788_4e6c2848ab_67
                                value_72 = _Cell(value_71)
                                _stmt_stack[-1].append(value_72)
                                value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_70, value_72)
                                _stmt_stack[-1].append(value_73)
                                local_t2p_l1789_cf36b144ac_73 = value_73
                                _roots.scopes[-1].append(local_t2p_l1789_cf36b144ac_73)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_75 = local_t2p_l1789_cf36b144ac_73
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = local_t2p_l1787_4c4167fdca_60
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = local_t2p_l1788_4e6c2848ab_67
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            with _roots.heap.scope_context:
                                try:
                                    value_81 = "return INVALID;"
                                    value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
                                    value_83 = _Cell(value_82)
                                    value_84 = _Vector([value_83], 1)
                                    local_t2p_l1790_450274f35e_84 = _roots.bind(_Cell(value_84))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_86 = _roots.keep(local_t2p_l1790_450274f35e_84)
                                value_87 = value_86
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_76, value_78, value_80, value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = value_89
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_91 = local_t2p_l1781_1b4cc8ff69_6.get()
                        _stmt_stack[-1].append(value_91)
                        raise _Return(value_91)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_92 = local_t2p_l1782_c3dc9bbc4e_10.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell("newVar")
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(1.0)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(True)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(True)
                _stmt_stack[-1].append(value_99)
                def value_100():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_100()
                    return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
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
                    try:
                        value_107 = local_t2p_l1779_f7c40e9cf6_4.get()
                        value_108 = _Cell(value_107)
                        value_109 = _Vector([value_108], 1)
                        local_t2p_l1791_50f7ecbecc_109 = _roots.bind(_Cell(value_109))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_111 = _roots.keep(local_t2p_l1791_50f7ecbecc_109)
                    value_112 = value_111
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell("newVar")
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(True)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_104, value_106, value_113, value_114, value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_93, value_117)
            except (_Return, _Thrown) as _stmt_error:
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
                value_119 = local_t2p_l1783_c846255eaf_14.get()
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell("newVar")
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(1.0)
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(True)
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(True)
                _stmt_stack[-1].append(value_126)
                def value_127():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_127()
                    return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                value_128 = _roots.keep(value_127())
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_121, value_122, value_123, value_124, value_125, value_126, value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                with _roots.heap.scope_context:
                    try:
                        value_134 = local_t2p_l1779_f7c40e9cf6_4.get()
                        value_135 = _Cell(value_134)
                        value_136 = _Vector([value_135], 1)
                        local_t2p_l1792_aca0c38372_136 = _roots.bind(_Cell(value_136))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_138 = _roots.keep(local_t2p_l1792_aca0c38372_136)
                    value_139 = value_138
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell("newVar")
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(True)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_131, value_133, value_140, value_141, value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_120, value_144)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_146 = local_t2p_l1778_85a84d4ab1_3.get()
                        local_t2p_l1793_b2f3ee854f_146 = value_146
                        _roots.scopes[-1].append(local_t2p_l1793_b2f3ee854f_146)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_148 = local_t2p_l1793_b2f3ee854f_146
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = "write"
                        value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_150,))
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_149, value_152)
                        _stmt_stack[-1].append(value_153)
                        local_t2p_l1794_f965f68674_153 = value_153
                        _roots.scopes[-1].append(local_t2p_l1794_f965f68674_153)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_155 = local_t2p_l1793_b2f3ee854f_146
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = local_t2p_l1794_f965f68674_153
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_156, value_158)
                        _stmt_stack[-1].append(value_159)
                        local_t2p_l1795_d9fa071600_159 = value_159
                        _roots.scopes[-1].append(local_t2p_l1795_d9fa071600_159)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_161 = local_t2p_l1795_d9fa071600_159
                    value_162 = _Cell(value_161)
                    _stmt_stack[-1].append(value_162)
                    value_163 = local_t2p_l1793_b2f3ee854f_146
                    value_164 = _Cell(value_163)
                    _stmt_stack[-1].append(value_164)
                    value_165 = local_t2p_l1794_f965f68674_153
                    value_166 = _Cell(value_165)
                    _stmt_stack[-1].append(value_166)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_167 = "const "
                            value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_167,))
                            _stmt_stack[-1].append(value_168)
                            value_169 = _Cell(value_168)
                            _stmt_stack[-1].append(value_169)
                            value_170 = local_t2p_l1782_c3dc9bbc4e_10.get()
                            _stmt_stack[-1].append(value_170)
                            value_171 = _Cell(value_170)
                            _stmt_stack[-1].append(value_171)
                            value_172 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_171)
                            _stmt_stack[-1].append(value_172)
                            value_173 = _Cell(value_172)
                            _stmt_stack[-1].append(value_173)
                            value_174 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_173)
                            _stmt_stack[-1].append(value_174)
                            value_175 = _Cell(value_174)
                            _stmt_stack[-1].append(value_175)
                            value_176 = " = "
                            value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_176,))
                            _stmt_stack[-1].append(value_177)
                            value_178 = _Cell(value_177)
                            _stmt_stack[-1].append(value_178)
                            value_179 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_175, value_178)
                            _stmt_stack[-1].append(value_179)
                            value_180 = _Cell(value_179)
                            _stmt_stack[-1].append(value_180)
                            value_181 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_169, value_180)
                            _stmt_stack[-1].append(value_181)
                            value_182 = _Cell(value_181)
                            _stmt_stack[-1].append(value_182)
                            value_183 = local_t2p_l1781_1b4cc8ff69_6.get()
                            _stmt_stack[-1].append(value_183)
                            value_184 = _Cell(value_183)
                            _stmt_stack[-1].append(value_184)
                            value_185 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_184)
                            _stmt_stack[-1].append(value_185)
                            value_186 = _Cell(value_185)
                            _stmt_stack[-1].append(value_186)
                            value_187 = "?.["
                            value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_187,))
                            _stmt_stack[-1].append(value_188)
                            value_189 = _Cell(value_188)
                            _stmt_stack[-1].append(value_189)
                            value_190 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_186, value_189)
                            _stmt_stack[-1].append(value_190)
                            value_191 = _Cell(value_190)
                            _stmt_stack[-1].append(value_191)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_192 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = _Cell(value_192)
                                    _stmt_stack[-1].append(value_193)
                                    value_194 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_193)
                                    _stmt_stack[-1].append(value_194)
                                    local_t2p_l1796_098da13589_194 = value_194
                                    _roots.scopes[-1].append(local_t2p_l1796_098da13589_194)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_196 = local_t2p_l1796_098da13589_194
                                    value_197 = _Cell(value_196)
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = "esc"
                                    value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_198,))
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = _Cell(value_199)
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_197, value_200)
                                    _stmt_stack[-1].append(value_201)
                                    local_t2p_l1797_583abe6cce_201 = value_201
                                    _roots.scopes[-1].append(local_t2p_l1797_583abe6cce_201)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_203 = local_t2p_l1796_098da13589_194
                                    value_204 = _Cell(value_203)
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = local_t2p_l1797_583abe6cce_201
                                    value_206 = _Cell(value_205)
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_204, value_206)
                                    _stmt_stack[-1].append(value_207)
                                    local_t2p_l1798_f92d3c0738_207 = value_207
                                    _roots.scopes[-1].append(local_t2p_l1798_f92d3c0738_207)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_209 = local_t2p_l1798_f92d3c0738_207
                                value_210 = _Cell(value_209)
                                _stmt_stack[-1].append(value_210)
                                value_211 = local_t2p_l1796_098da13589_194
                                value_212 = _Cell(value_211)
                                _stmt_stack[-1].append(value_212)
                                value_213 = local_t2p_l1797_583abe6cce_201
                                value_214 = _Cell(value_213)
                                _stmt_stack[-1].append(value_214)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_215 = local_t2p_l1780_ea4bdc3f08_5.get()
                                        _stmt_stack[-1].append(value_215)
                                        value_216 = _Cell(value_215)
                                        _stmt_stack[-1].append(value_216)
                                        value_217 = _Cell("discriminator")
                                        _stmt_stack[-1].append(value_217)
                                        value_218 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_216, value_217)
                                        _stmt_stack[-1].append(value_218)
                                        value_219 = _Cell(value_218)
                                        _stmt_stack[-1].append(value_219)
                                        value_220 = _roots.keep(_Vector([value_219], 1))
                                        local_t2p_l1799_9a9d270da1_220 = _roots.bind(_Cell(value_220))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_222 = _roots.keep(local_t2p_l1799_9a9d270da1_220)
                                    value_223 = value_222
                                value_224 = _Cell(value_223)
                                _stmt_stack[-1].append(value_224)
                                value_225 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_210, value_212, value_214, value_224)
                                _stmt_stack[-1].append(value_225)
                                value_226 = value_225
                            value_227 = _Cell(value_226)
                            _stmt_stack[-1].append(value_227)
                            value_228 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_227)
                            _stmt_stack[-1].append(value_228)
                            value_229 = _Cell(value_228)
                            _stmt_stack[-1].append(value_229)
                            value_230 = "];"
                            value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_230,))
                            _stmt_stack[-1].append(value_231)
                            value_232 = _Cell(value_231)
                            _stmt_stack[-1].append(value_232)
                            value_233 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_229, value_232)
                            _stmt_stack[-1].append(value_233)
                            value_234 = _Cell(value_233)
                            _stmt_stack[-1].append(value_234)
                            value_235 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_191, value_234)
                            _stmt_stack[-1].append(value_235)
                            value_236 = _Cell(value_235)
                            _stmt_stack[-1].append(value_236)
                            value_237 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_182, value_236)
                            _stmt_stack[-1].append(value_237)
                            value_238 = _Cell(value_237)
                            _stmt_stack[-1].append(value_238)
                            value_239 = _roots.keep(_Vector([value_238], 1))
                            local_t2p_l1800_9f6d11f8b0_239 = _roots.bind(_Cell(value_239))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_241 = _roots.keep(local_t2p_l1800_9f6d11f8b0_239)
                        value_242 = value_241
                    value_243 = _Cell(value_242)
                    _stmt_stack[-1].append(value_243)
                    value_244 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_162, value_164, value_166, value_243)
                    _stmt_stack[-1].append(value_244)
                    value_245 = value_244
            except (_Return, _Thrown) as _stmt_error:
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
                        value_246 = local_t2p_l1778_85a84d4ab1_3.get()
                        local_t2p_l1801_9eb8df6596_246 = value_246
                        _roots.scopes[-1].append(local_t2p_l1801_9eb8df6596_246)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_248 = local_t2p_l1801_9eb8df6596_246
                        value_249 = _Cell(value_248)
                        _stmt_stack[-1].append(value_249)
                        value_250 = "write"
                        value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_250,))
                        _stmt_stack[-1].append(value_251)
                        value_252 = _Cell(value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_249, value_252)
                        _stmt_stack[-1].append(value_253)
                        local_t2p_l1802_17c11b5b6a_253 = value_253
                        _roots.scopes[-1].append(local_t2p_l1802_17c11b5b6a_253)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_255 = local_t2p_l1801_9eb8df6596_246
                        value_256 = _Cell(value_255)
                        _stmt_stack[-1].append(value_256)
                        value_257 = local_t2p_l1802_17c11b5b6a_253
                        value_258 = _Cell(value_257)
                        _stmt_stack[-1].append(value_258)
                        value_259 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_256, value_258)
                        _stmt_stack[-1].append(value_259)
                        local_t2p_l1803_f4c2f3757b_259 = value_259
                        _roots.scopes[-1].append(local_t2p_l1803_f4c2f3757b_259)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_261 = local_t2p_l1803_f4c2f3757b_259
                    value_262 = _Cell(value_261)
                    _stmt_stack[-1].append(value_262)
                    value_263 = local_t2p_l1801_9eb8df6596_246
                    value_264 = _Cell(value_263)
                    _stmt_stack[-1].append(value_264)
                    value_265 = local_t2p_l1802_17c11b5b6a_253
                    value_266 = _Cell(value_265)
                    _stmt_stack[-1].append(value_266)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_267 = "let "
                            value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_267,))
                            _stmt_stack[-1].append(value_268)
                            value_269 = _Cell(value_268)
                            _stmt_stack[-1].append(value_269)
                            value_270 = local_t2p_l1783_c846255eaf_14.get()
                            _stmt_stack[-1].append(value_270)
                            value_271 = _Cell(value_270)
                            _stmt_stack[-1].append(value_271)
                            value_272 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_271)
                            _stmt_stack[-1].append(value_272)
                            value_273 = _Cell(value_272)
                            _stmt_stack[-1].append(value_273)
                            value_274 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_273)
                            _stmt_stack[-1].append(value_274)
                            value_275 = _Cell(value_274)
                            _stmt_stack[-1].append(value_275)
                            value_276 = ";"
                            value_277 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_276,))
                            _stmt_stack[-1].append(value_277)
                            value_278 = _Cell(value_277)
                            _stmt_stack[-1].append(value_278)
                            value_279 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_275, value_278)
                            _stmt_stack[-1].append(value_279)
                            value_280 = _Cell(value_279)
                            _stmt_stack[-1].append(value_280)
                            value_281 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_269, value_280)
                            _stmt_stack[-1].append(value_281)
                            value_282 = _Cell(value_281)
                            _stmt_stack[-1].append(value_282)
                            value_283 = _roots.keep(_Vector([value_282], 1))
                            local_t2p_l1804_e97a3c71a2_283 = _roots.bind(_Cell(value_283))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_285 = _roots.keep(local_t2p_l1804_e97a3c71a2_283)
                        value_286 = value_285
                    value_287 = _Cell(value_286)
                    _stmt_stack[-1].append(value_287)
                    value_288 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_262, value_264, value_266, value_287)
                    _stmt_stack[-1].append(value_288)
                    value_289 = value_288
            except (_Return, _Thrown) as _stmt_error:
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
                value_290 = local_t2p_l1784_efa9f9f464_18.get()
                _stmt_stack[-1].append(value_290)
                value_291 = _Cell(value_290)
                _stmt_stack[-1].append(value_291)
                value_292 = True
                value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_292,))
                _stmt_stack[-1].append(value_293)
                value_294 = _Cell(value_293)
                _stmt_stack[-1].append(value_294)
                value_295 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_291, value_294)
            except (_Return, _Thrown) as _stmt_error:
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
                value_296 = local_t2p_l1785_f7aec42a27_22.get()
                _stmt_stack[-1].append(value_296)
                value_297 = _Cell(value_296)
                _stmt_stack[-1].append(value_297)
                value_298 = _Cell("Set")
                _stmt_stack[-1].append(value_298)
                value_299 = _Cell(True)
                _stmt_stack[-1].append(value_299)
                value_300 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_298, value_299)
                _stmt_stack[-1].append(value_300)
                value_301 = _Cell(value_300)
                _stmt_stack[-1].append(value_301)
                with _roots.heap.scope_context:
                    try:
                        value_302 = _Vector([], 0)
                        local_t2p_l1805_e6b1443515_302 = _roots.bind(_Cell(value_302))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_304 = _roots.keep(local_t2p_l1805_e6b1443515_302)
                    value_305 = value_304
                value_306 = _Cell(value_305)
                _stmt_stack[-1].append(value_306)
                value_307 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_301, value_306)
                _stmt_stack[-1].append(value_307)
                value_308 = _Cell(value_307)
                _stmt_stack[-1].append(value_308)
                value_309 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_297, value_308)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_310 = local_t2p_l1780_ea4bdc3f08_5.get()
                        _stmt_stack[-1].append(value_310)
                        value_311 = _Cell(value_310)
                        _stmt_stack[-1].append(value_311)
                        value_312 = _Cell("options")
                        _stmt_stack[-1].append(value_312)
                        value_313 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_311, value_312)
                        _stmt_stack[-1].append(value_313)
                        value_314 = _Cell(value_313)
                        _stmt_stack[-1].append(value_314)
                        value_315 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_314)
                        _stmt_stack[-1].append(value_315)
                        local_t2p_l1806_b3808705ac_315 = _roots.bind(_Cell(value_315))
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_317 = local_t2p_l1806_b3808705ac_315.get()
                        _stmt_stack[-1].append(value_317)
                        value_318 = _Cell(value_317)
                        _stmt_stack[-1].append(value_318)
                        value_319 = _Cell(0.0)
                        _stmt_stack[-1].append(value_319)
                        value_320 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_318, value_319)
                        local_t2p_l1807_3763327257_320 = value_320
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_322 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_324 = local_t2p_l1807_3763327257_320
                                            value_325 = value_324 >= 0.0
                                            value_326 = value_325
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_326:
                                            break
                                        try:
                                            def value_327():
                                                nonlocal local_t2p_l1807_3763327257_320
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_328 = local_t2p_l1806_b3808705ac_315.get()
                                                        _stmt_stack[-1].append(value_328)
                                                        value_329 = _Cell(value_328)
                                                        _stmt_stack[-1].append(value_329)
                                                        value_330 = local_t2p_l1807_3763327257_320
                                                        value_331 = _Cell(value_330)
                                                        _stmt_stack[-1].append(value_331)
                                                        value_332 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_329, value_331)
                                                        _stmt_stack[-1].append(value_332)
                                                        local_t2p_l1808_8d3b704df6_332 = value_332
                                                        _roots.scopes[-1].append(local_t2p_l1808_8d3b704df6_332)
                                                    with _roots.heap.statement_context:
                                                        value_334 = _Cell("values")
                                                        _stmt_stack[-1].append(value_334)
                                                        value_335 = _Cell(False)
                                                        _stmt_stack[-1].append(value_335)
                                                        value_336 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_334, value_335)
                                                        _stmt_stack[-1].append(value_336)
                                                        local_t2p_l1809_c7c1522d57_336 = value_336
                                                        _roots.scopes[-1].append(local_t2p_l1809_c7c1522d57_336)
                                                    with _roots.heap.statement_context:
                                                        value_338 = _Cell("conditions")
                                                        _stmt_stack[-1].append(value_338)
                                                        value_339 = _Cell(False)
                                                        _stmt_stack[-1].append(value_339)
                                                        value_340 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_338, value_339)
                                                        _stmt_stack[-1].append(value_340)
                                                        local_t2p_l1810_149d83d473_340 = value_340
                                                        _roots.scopes[-1].append(local_t2p_l1810_149d83d473_340)
                                                    with _roots.heap.statement_context:
                                                        value_342 = _Cell("prefix")
                                                        _stmt_stack[-1].append(value_342)
                                                        value_343 = _Cell(False)
                                                        _stmt_stack[-1].append(value_343)
                                                        value_344 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_342, value_343)
                                                        _stmt_stack[-1].append(value_344)
                                                        local_t2p_l1811_fc8bc43709_344 = value_344
                                                        _roots.scopes[-1].append(local_t2p_l1811_fc8bc43709_344)
                                                    with _roots.heap.statement_context:
                                                        value_346 = local_t2p_l1809_c7c1522d57_336
                                                        value_347 = _Cell(value_346)
                                                        _stmt_stack[-1].append(value_347)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_348 = local_t2p_l1808_8d3b704df6_332
                                                                value_349 = _Cell(value_348)
                                                                _stmt_stack[-1].append(value_349)
                                                                value_350 = _Cell("_zod")
                                                                _stmt_stack[-1].append(value_350)
                                                                value_351 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_349, value_350)
                                                                _stmt_stack[-1].append(value_351)
                                                                value_352 = _Cell(value_351)
                                                                _stmt_stack[-1].append(value_352)
                                                                value_353 = _Cell("propValues")
                                                                _stmt_stack[-1].append(value_353)
                                                                value_354 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_352, value_353)
                                                                _stmt_stack[-1].append(value_354)
                                                                local_t2p_l1812_08ddfd15f3_354 = value_354
                                                                _roots.scopes[-1].append(local_t2p_l1812_08ddfd15f3_354)
                                                            value_356 = local_t2p_l1812_08ddfd15f3_354
                                                            value_357 = value_356.tag
                                                            value_358 = value_357 == 0
                                                            value_359 = value_358
                                                            if not value_358:
                                                                value_360 = local_t2p_l1812_08ddfd15f3_354
                                                                value_361 = value_360.tag
                                                                value_362 = value_361 == 1
                                                                value_359 = value_362
                                                            if value_359:
                                                                value_364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_364)
                                                                value_363 = value_364
                                                            else:
                                                                value_365 = local_t2p_l1812_08ddfd15f3_354
                                                                value_366 = _Cell(value_365)
                                                                _stmt_stack[-1].append(value_366)
                                                                value_367 = local_t2p_l1780_ea4bdc3f08_5.get()
                                                                _stmt_stack[-1].append(value_367)
                                                                value_368 = _Cell(value_367)
                                                                _stmt_stack[-1].append(value_368)
                                                                value_369 = _Cell("discriminator")
                                                                _stmt_stack[-1].append(value_369)
                                                                value_370 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_368, value_369)
                                                                _stmt_stack[-1].append(value_370)
                                                                value_371 = _Cell(value_370)
                                                                _stmt_stack[-1].append(value_371)
                                                                value_372 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_366, value_371)
                                                                _stmt_stack[-1].append(value_372)
                                                                value_363 = value_372
                                                            value_373 = _roots.keep(value_363)
                                                        value_374 = _Cell(value_373)
                                                        _stmt_stack[-1].append(value_374)
                                                        value_375 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_347, value_374)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_376 = local_t2p_l1809_c7c1522d57_336
                                                                value_377 = _Cell(value_376)
                                                                _stmt_stack[-1].append(value_377)
                                                                value_378 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_377)
                                                                _stmt_stack[-1].append(value_378)
                                                                value_379 = _Cell(value_378)
                                                                _stmt_stack[-1].append(value_379)
                                                                value_380 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_379)
                                                                value_381 = not (value_380)
                                                                value_382 = value_381
                                                                value_383 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_382,))
                                                                _stmt_stack[-1].append(value_383)
                                                                local_t2p_l1813_869e7240c7_383 = value_383
                                                                _roots.scopes[-1].append(local_t2p_l1813_869e7240c7_383)
                                                            value_385 = local_t2p_l1813_869e7240c7_383
                                                            value_386 = _Cell(value_385)
                                                            _stmt_stack[-1].append(value_386)
                                                            value_387 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_386)
                                                            if value_387:
                                                                value_389 = local_t2p_l1813_869e7240c7_383
                                                                value_388 = value_389
                                                            else:
                                                                value_390 = local_t2p_l1809_c7c1522d57_336
                                                                value_391 = _Cell(value_390)
                                                                _stmt_stack[-1].append(value_391)
                                                                value_392 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_391)
                                                                _stmt_stack[-1].append(value_392)
                                                                value_393 = _Cell(value_392)
                                                                _stmt_stack[-1].append(value_393)
                                                                value_394 = _Cell("size")
                                                                _stmt_stack[-1].append(value_394)
                                                                value_395 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_393, value_394)
                                                                _stmt_stack[-1].append(value_395)
                                                                value_396 = _Cell(value_395)
                                                                _stmt_stack[-1].append(value_396)
                                                                value_397 = 0.0
                                                                value_398 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_397,))
                                                                _stmt_stack[-1].append(value_398)
                                                                value_399 = _Cell(value_398)
                                                                _stmt_stack[-1].append(value_399)
                                                                value_400 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_396, value_399)
                                                                value_401 = value_400
                                                                value_402 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_401,))
                                                                _stmt_stack[-1].append(value_402)
                                                                value_388 = value_402
                                                            value_403 = _roots.keep(value_388)
                                                        value_404 = _Cell(value_403)
                                                        _stmt_stack[-1].append(value_404)
                                                        value_405 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_404)
                                                        if value_405:
                                                            with _roots.heap.statement_context:
                                                                value_406 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb.get()
                                                                _stmt_stack[-1].append(value_406)
                                                                value_407 = _Cell(value_406)
                                                                _stmt_stack[-1].append(value_407)
                                                                value_408 = _Cell("ZodCompileUnsupportedError")
                                                                _stmt_stack[-1].append(value_408)
                                                                value_409 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_407, value_408)
                                                                _stmt_stack[-1].append(value_409)
                                                                value_410 = _Cell(value_409)
                                                                _stmt_stack[-1].append(value_410)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_411 = "discriminated union option without static discriminator values"
                                                                        value_412 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_411,))
                                                                        value_413 = _Cell(value_412)
                                                                        value_414 = _Vector([value_413], 1)
                                                                        local_t2p_l1814_a6b4e07565_414 = _roots.bind(_Cell(value_414))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_416 = _roots.keep(local_t2p_l1814_a6b4e07565_414)
                                                                    value_417 = value_416
                                                                value_418 = _Cell(value_417)
                                                                _stmt_stack[-1].append(value_418)
                                                                value_419 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_410, value_418)
                                                                _stmt_stack[-1].append(value_419)
                                                                raise _Thrown("_exception_e18b50ad06c684", value_419, True)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_420 = local_t2p_l1809_c7c1522d57_336
                                                                value_421 = _Cell(value_420)
                                                                _stmt_stack[-1].append(value_421)
                                                                value_422 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_421)
                                                                _stmt_stack[-1].append(value_422)
                                                                value_423 = _Cell(value_422)
                                                                _stmt_stack[-1].append(value_423)
                                                                value_424 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_423)
                                                                _stmt_stack[-1].append(value_424)
                                                                local_t2p_l1815_54b1aa7ace_424 = _roots.bind(_Cell(value_424))
                                                            with _roots.heap.statement_context:
                                                                value_426 = local_t2p_l1815_54b1aa7ace_424.get()
                                                                _stmt_stack[-1].append(value_426)
                                                                value_427 = _Cell(value_426)
                                                                _stmt_stack[-1].append(value_427)
                                                                value_428 = _Cell(0.0)
                                                                _stmt_stack[-1].append(value_428)
                                                                value_429 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_427, value_428)
                                                                local_t2p_l1816_4de8ee08d1_429 = value_429
                                                            with _roots.heap.statement_context:
                                                                value_431 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            while True:
                                                                                try:
                                                                                    value_433 = local_t2p_l1816_4de8ee08d1_429
                                                                                    value_434 = value_433 >= 0.0
                                                                                    value_435 = value_434
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                if not value_435:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_436 = local_t2p_l1815_54b1aa7ace_424.get()
                                                                                            _stmt_stack[-1].append(value_436)
                                                                                            value_437 = _Cell(value_436)
                                                                                            _stmt_stack[-1].append(value_437)
                                                                                            value_438 = local_t2p_l1816_4de8ee08d1_429
                                                                                            value_439 = _Cell(value_438)
                                                                                            _stmt_stack[-1].append(value_439)
                                                                                            value_440 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_437, value_439)
                                                                                            _stmt_stack[-1].append(value_440)
                                                                                            local_t2p_l1817_f1d8fe27b6_440 = _roots.bind(_Cell(value_440))
                                                                                        with _roots.heap.statement_context:
                                                                                            def value_442():
                                                                                                nonlocal local_t2p_l1807_3763327257_320, local_t2p_l1816_4de8ee08d1_429
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_443 = local_t2p_l1785_f7aec42a27_22.get()
                                                                                                        _stmt_stack[-1].append(value_443)
                                                                                                        value_444 = _Cell(value_443)
                                                                                                        _stmt_stack[-1].append(value_444)
                                                                                                        value_445 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_444)
                                                                                                        _stmt_stack[-1].append(value_445)
                                                                                                        local_t2p_l1818_e739cb0fcb_445 = value_445
                                                                                                        _roots.scopes[-1].append(local_t2p_l1818_e739cb0fcb_445)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_447 = local_t2p_l1818_e739cb0fcb_445
                                                                                                        value_448 = _Cell(value_447)
                                                                                                        _stmt_stack[-1].append(value_448)
                                                                                                        value_449 = "has"
                                                                                                        value_450 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_449,))
                                                                                                        _stmt_stack[-1].append(value_450)
                                                                                                        value_451 = _Cell(value_450)
                                                                                                        _stmt_stack[-1].append(value_451)
                                                                                                        value_452 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_448, value_451)
                                                                                                        _stmt_stack[-1].append(value_452)
                                                                                                        local_t2p_l1819_a9f6c5765b_452 = value_452
                                                                                                        _roots.scopes[-1].append(local_t2p_l1819_a9f6c5765b_452)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_454 = local_t2p_l1818_e739cb0fcb_445
                                                                                                        value_455 = _Cell(value_454)
                                                                                                        _stmt_stack[-1].append(value_455)
                                                                                                        value_456 = local_t2p_l1819_a9f6c5765b_452
                                                                                                        value_457 = _Cell(value_456)
                                                                                                        _stmt_stack[-1].append(value_457)
                                                                                                        value_458 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_455, value_457)
                                                                                                        _stmt_stack[-1].append(value_458)
                                                                                                        local_t2p_l1820_ade621eb4f_458 = value_458
                                                                                                        _roots.scopes[-1].append(local_t2p_l1820_ade621eb4f_458)
                                                                                                    value_460 = local_t2p_l1820_ade621eb4f_458
                                                                                                    value_461 = _Cell(value_460)
                                                                                                    _stmt_stack[-1].append(value_461)
                                                                                                    value_462 = local_t2p_l1818_e739cb0fcb_445
                                                                                                    value_463 = _Cell(value_462)
                                                                                                    _stmt_stack[-1].append(value_463)
                                                                                                    value_464 = local_t2p_l1819_a9f6c5765b_452
                                                                                                    value_465 = _Cell(value_464)
                                                                                                    _stmt_stack[-1].append(value_465)
                                                                                                    with _roots.heap.scope_context:
                                                                                                        try:
                                                                                                            value_466 = local_t2p_l1817_f1d8fe27b6_440.get()
                                                                                                            value_467 = _Cell(value_466)
                                                                                                            value_468 = _Vector([value_467], 1)
                                                                                                            local_t2p_l1821_0790a6e4dc_468 = _roots.bind(_Cell(value_468))
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                        value_470 = _roots.keep(local_t2p_l1821_0790a6e4dc_468)
                                                                                                        value_471 = value_470
                                                                                                    value_472 = _Cell(value_471)
                                                                                                    _stmt_stack[-1].append(value_472)
                                                                                                    value_473 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_461, value_463, value_465, value_472)
                                                                                                    _stmt_stack[-1].append(value_473)
                                                                                                    value_474 = value_473
                                                                                                return value_474
                                                                                            value_475 = _roots.keep(value_442())
                                                                                            value_476 = _Cell(value_475)
                                                                                            _stmt_stack[-1].append(value_476)
                                                                                            value_477 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_476)
                                                                                            if value_477:
                                                                                                def value_478():
                                                                                                    nonlocal local_t2p_l1807_3763327257_320, local_t2p_l1816_4de8ee08d1_429
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_479 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb.get()
                                                                                                        _stmt_stack[-1].append(value_479)
                                                                                                        value_480 = _Cell(value_479)
                                                                                                        _stmt_stack[-1].append(value_480)
                                                                                                        value_481 = _Cell("ZodCompileUnsupportedError")
                                                                                                        _stmt_stack[-1].append(value_481)
                                                                                                        value_482 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_480, value_481)
                                                                                                        _stmt_stack[-1].append(value_482)
                                                                                                        value_483 = _Cell(value_482)
                                                                                                        _stmt_stack[-1].append(value_483)
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_484 = "duplicate discriminator value "
                                                                                                                value_485 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_484,))
                                                                                                                _stmt_stack[-1].append(value_485)
                                                                                                                value_486 = _Cell(value_485)
                                                                                                                _stmt_stack[-1].append(value_486)
                                                                                                                value_487 = _Cell("String")
                                                                                                                _stmt_stack[-1].append(value_487)
                                                                                                                value_488 = _Cell(True)
                                                                                                                _stmt_stack[-1].append(value_488)
                                                                                                                value_489 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_487, value_488)
                                                                                                                _stmt_stack[-1].append(value_489)
                                                                                                                value_490 = _Cell(value_489)
                                                                                                                _stmt_stack[-1].append(value_490)
                                                                                                                value_491 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                                _stmt_stack[-1].append(value_491)
                                                                                                                value_492 = _Cell(value_491)
                                                                                                                _stmt_stack[-1].append(value_492)
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    try:
                                                                                                                        value_493 = local_t2p_l1817_f1d8fe27b6_440.get()
                                                                                                                        value_494 = _Cell(value_493)
                                                                                                                        value_495 = _Vector([value_494], 1)
                                                                                                                        local_t2p_l1822_f71eb15f2a_495 = _roots.bind(_Cell(value_495))
                                                                                                                    finally:
                                                                                                                        if _stmt_heap.tables:
                                                                                                                            _stmt_heap.work += 1
                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                _stmt_heap.collect()
                                                                                                                    value_497 = _roots.keep(local_t2p_l1822_f71eb15f2a_495)
                                                                                                                    value_498 = value_497
                                                                                                                value_499 = _Cell(value_498)
                                                                                                                _stmt_stack[-1].append(value_499)
                                                                                                                value_500 = _Cell("String")
                                                                                                                _stmt_stack[-1].append(value_500)
                                                                                                                value_501 = _Cell(True)
                                                                                                                _stmt_stack[-1].append(value_501)
                                                                                                                value_502 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_490, value_492, value_499, value_500, value_501)
                                                                                                                _stmt_stack[-1].append(value_502)
                                                                                                                value_503 = _Cell(value_502)
                                                                                                                _stmt_stack[-1].append(value_503)
                                                                                                                value_504 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_503)
                                                                                                                _stmt_stack[-1].append(value_504)
                                                                                                                value_505 = _Cell(value_504)
                                                                                                                _stmt_stack[-1].append(value_505)
                                                                                                                value_506 = ""
                                                                                                                value_507 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_506,))
                                                                                                                _stmt_stack[-1].append(value_507)
                                                                                                                value_508 = _Cell(value_507)
                                                                                                                _stmt_stack[-1].append(value_508)
                                                                                                                value_509 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_505, value_508)
                                                                                                                _stmt_stack[-1].append(value_509)
                                                                                                                value_510 = _Cell(value_509)
                                                                                                                _stmt_stack[-1].append(value_510)
                                                                                                                value_511 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_486, value_510)
                                                                                                                _stmt_stack[-1].append(value_511)
                                                                                                                value_512 = _Cell(value_511)
                                                                                                                _stmt_stack[-1].append(value_512)
                                                                                                                value_513 = _roots.keep(_Vector([value_512], 1))
                                                                                                                local_t2p_l1823_5641d3b67c_513 = _roots.bind(_Cell(value_513))
                                                                                                            value_515 = _roots.keep(local_t2p_l1823_5641d3b67c_513)
                                                                                                            value_516 = value_515
                                                                                                        value_517 = _Cell(value_516)
                                                                                                        _stmt_stack[-1].append(value_517)
                                                                                                        value_518 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_483, value_517)
                                                                                                        _stmt_stack[-1].append(value_518)
                                                                                                        raise _Thrown("_exception_e18b50ad06c684", value_518, True)
                                                                                                value_478()
                                                                                            else:
                                                                                                pass
                                                                                        with _roots.heap.statement_context:
                                                                                            def value_519():
                                                                                                nonlocal local_t2p_l1807_3763327257_320, local_t2p_l1816_4de8ee08d1_429
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_520 = local_t2p_l1785_f7aec42a27_22.get()
                                                                                                        _stmt_stack[-1].append(value_520)
                                                                                                        value_521 = _Cell(value_520)
                                                                                                        _stmt_stack[-1].append(value_521)
                                                                                                        value_522 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_521)
                                                                                                        _stmt_stack[-1].append(value_522)
                                                                                                        local_t2p_l1824_952d32cf88_522 = value_522
                                                                                                        _roots.scopes[-1].append(local_t2p_l1824_952d32cf88_522)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_524 = local_t2p_l1824_952d32cf88_522
                                                                                                        value_525 = _Cell(value_524)
                                                                                                        _stmt_stack[-1].append(value_525)
                                                                                                        value_526 = "add"
                                                                                                        value_527 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_526,))
                                                                                                        _stmt_stack[-1].append(value_527)
                                                                                                        value_528 = _Cell(value_527)
                                                                                                        _stmt_stack[-1].append(value_528)
                                                                                                        value_529 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_525, value_528)
                                                                                                        _stmt_stack[-1].append(value_529)
                                                                                                        local_t2p_l1825_e924b29b3d_529 = value_529
                                                                                                        _roots.scopes[-1].append(local_t2p_l1825_e924b29b3d_529)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_531 = local_t2p_l1824_952d32cf88_522
                                                                                                        value_532 = _Cell(value_531)
                                                                                                        _stmt_stack[-1].append(value_532)
                                                                                                        value_533 = local_t2p_l1825_e924b29b3d_529
                                                                                                        value_534 = _Cell(value_533)
                                                                                                        _stmt_stack[-1].append(value_534)
                                                                                                        value_535 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_532, value_534)
                                                                                                        _stmt_stack[-1].append(value_535)
                                                                                                        local_t2p_l1826_6cd1953177_535 = value_535
                                                                                                        _roots.scopes[-1].append(local_t2p_l1826_6cd1953177_535)
                                                                                                    value_537 = local_t2p_l1826_6cd1953177_535
                                                                                                    value_538 = _Cell(value_537)
                                                                                                    _stmt_stack[-1].append(value_538)
                                                                                                    value_539 = local_t2p_l1824_952d32cf88_522
                                                                                                    value_540 = _Cell(value_539)
                                                                                                    _stmt_stack[-1].append(value_540)
                                                                                                    value_541 = local_t2p_l1825_e924b29b3d_529
                                                                                                    value_542 = _Cell(value_541)
                                                                                                    _stmt_stack[-1].append(value_542)
                                                                                                    with _roots.heap.scope_context:
                                                                                                        try:
                                                                                                            value_543 = local_t2p_l1817_f1d8fe27b6_440.get()
                                                                                                            value_544 = _Cell(value_543)
                                                                                                            value_545 = _Vector([value_544], 1)
                                                                                                            local_t2p_l1827_f7662526a7_545 = _roots.bind(_Cell(value_545))
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                        value_547 = _roots.keep(local_t2p_l1827_f7662526a7_545)
                                                                                                        value_548 = value_547
                                                                                                    value_549 = _Cell(value_548)
                                                                                                    _stmt_stack[-1].append(value_549)
                                                                                                    value_550 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_538, value_540, value_542, value_549)
                                                                                                    _stmt_stack[-1].append(value_550)
                                                                                                    value_551 = value_550
                                                                                                return value_551
                                                                                            value_552 = _roots.keep(value_519())
                                                                                except _Continue:
                                                                                    pass
                                                                                except _Break:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_553 = local_t2p_l1815_54b1aa7ace_424.get()
                                                                                        _stmt_stack[-1].append(value_553)
                                                                                        value_554 = _Cell(value_553)
                                                                                        _stmt_stack[-1].append(value_554)
                                                                                        value_555 = local_t2p_l1816_4de8ee08d1_429
                                                                                        value_556 = value_555 + 1.0
                                                                                        value_557 = _Cell(value_556)
                                                                                        _stmt_stack[-1].append(value_557)
                                                                                        value_558 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_554, value_557)
                                                                                        local_t2p_l1816_4de8ee08d1_429 = value_558
                                                                                except _Continue:
                                                                                    continue
                                                                                except _Break:
                                                                                    break
                                                                    except _Thrown as value_432:
                                                                        if value_432.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l1828_cf725f22ef_558 = _roots.bind(_Cell(value_432.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_560 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_562():
                                                                                                nonlocal local_t2p_l1807_3763327257_320, local_t2p_l1816_4de8ee08d1_429
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_563 = local_t2p_l1815_54b1aa7ace_424.get()
                                                                                                    _stmt_stack[-1].append(value_563)
                                                                                                    value_564 = _Cell(value_563)
                                                                                                    _stmt_stack[-1].append(value_564)
                                                                                                    value_565 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_564)
                                                                                            value_562()
                                                                                        except _Thrown as value_561:
                                                                                            if value_561.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l1829_2c9532b21a_565 = _roots.bind(_Cell(value_561.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_561:
                                                                                        value_560 = value_561
                                                                                    if not isinstance(value_560, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_560):
                                                                                                pass
                                                                                        except BaseException as value_561:
                                                                                            value_560 = value_561
                                                                                    if value_560 is not None:
                                                                                        raise value_560
                                                                                with _roots.heap.statement_context:
                                                                                    value_567 = local_t2p_l1828_cf725f22ef_558.get()
                                                                                    _stmt_stack[-1].append(value_567)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_567, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_432:
                                                                    value_431 = value_432
                                                                if not isinstance(value_431, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_431):
                                                                            with _roots.heap.statement_context:
                                                                                value_568 = local_t2p_l1815_54b1aa7ace_424.get()
                                                                                _stmt_stack[-1].append(value_568)
                                                                                value_569 = _Cell(value_568)
                                                                                _stmt_stack[-1].append(value_569)
                                                                                value_570 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_569)
                                                                    except BaseException as value_432:
                                                                        value_431 = value_432
                                                                if value_431 is not None:
                                                                    raise value_431
                                                    with _roots.heap.statement_context:
                                                        value_571 = local_t2p_l1810_149d83d473_340
                                                        value_572 = _Cell(value_571)
                                                        _stmt_stack[-1].append(value_572)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_573 = _Cell("Array")
                                                                _stmt_stack[-1].append(value_573)
                                                                value_574 = _Cell(True)
                                                                _stmt_stack[-1].append(value_574)
                                                                value_575 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_573, value_574)
                                                                _stmt_stack[-1].append(value_575)
                                                                local_t2p_l1830_6c6df83558_575 = value_575
                                                                _roots.scopes[-1].append(local_t2p_l1830_6c6df83558_575)
                                                            with _roots.heap.statement_context:
                                                                value_577 = local_t2p_l1830_6c6df83558_575
                                                                value_578 = _Cell(value_577)
                                                                _stmt_stack[-1].append(value_578)
                                                                value_579 = "from"
                                                                value_580 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_579,))
                                                                _stmt_stack[-1].append(value_580)
                                                                value_581 = _Cell(value_580)
                                                                _stmt_stack[-1].append(value_581)
                                                                value_582 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_578, value_581)
                                                                _stmt_stack[-1].append(value_582)
                                                                local_t2p_l1831_e26e602319_582 = value_582
                                                                _roots.scopes[-1].append(local_t2p_l1831_e26e602319_582)
                                                            with _roots.heap.statement_context:
                                                                value_584 = local_t2p_l1830_6c6df83558_575
                                                                value_585 = _Cell(value_584)
                                                                _stmt_stack[-1].append(value_585)
                                                                value_586 = local_t2p_l1831_e26e602319_582
                                                                value_587 = _Cell(value_586)
                                                                _stmt_stack[-1].append(value_587)
                                                                value_588 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_585, value_587)
                                                                _stmt_stack[-1].append(value_588)
                                                                local_t2p_l1832_71b22adde8_588 = value_588
                                                                _roots.scopes[-1].append(local_t2p_l1832_71b22adde8_588)
                                                            value_590 = local_t2p_l1832_71b22adde8_588
                                                            value_591 = _Cell(value_590)
                                                            _stmt_stack[-1].append(value_591)
                                                            value_592 = local_t2p_l1830_6c6df83558_575
                                                            value_593 = _Cell(value_592)
                                                            _stmt_stack[-1].append(value_593)
                                                            value_594 = local_t2p_l1831_e26e602319_582
                                                            value_595 = _Cell(value_594)
                                                            _stmt_stack[-1].append(value_595)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_596 = local_t2p_l1809_c7c1522d57_336
                                                                    value_597 = _Cell(value_596)
                                                                    _stmt_stack[-1].append(value_597)
                                                                    value_598 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_597)
                                                                    _stmt_stack[-1].append(value_598)
                                                                    value_599 = _Cell(value_598)
                                                                    _stmt_stack[-1].append(value_599)
                                                                    value_600 = _Cell("")
                                                                    _stmt_stack[-1].append(value_600)
                                                                    value_601 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_601)
                                                                    value_602 = _Cell("(value) => literalEquality(ctx, discVar, value)")
                                                                    _stmt_stack[-1].append(value_602)
                                                                    value_603 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_603)
                                                                    value_604 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_604)
                                                                    value_605 = local_t2p_l1779_f7c40e9cf6_4.get()
                                                                    _stmt_stack[-1].append(value_605)
                                                                    value_606 = _Cell(value_605)
                                                                    _stmt_stack[-1].append(value_606)
                                                                    value_607 = local_t2p_l1782_c3dc9bbc4e_10.get()
                                                                    _stmt_stack[-1].append(value_607)
                                                                    value_608 = _Cell(value_607)
                                                                    _stmt_stack[-1].append(value_608)
                                                                    def value_609(capture0, capture1):
                                                                        def invoke(argument2, argument3, argument4, argument5):
                                                                            return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_1ee0dc611d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                        def clone():
                                                                            value_610 = capture0.get()
                                                                            value_611 = _storage._copy_e18b50ad06c684(value_610, True)
                                                                            value_612 = _Cell(value_611)
                                                                            value_613 = capture1.get()
                                                                            value_614 = _Cell(value_613)
                                                                            return value_609(value_612, value_614)
                                                                        return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_1ee0dc611d, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_1ee0dc611d), (state, capture0, capture1,))
                                                                    value_615 = _roots.keep(value_609(value_606, value_608))
                                                                    value_616 = _Cell(value_615)
                                                                    _stmt_stack[-1].append(value_616)
                                                                    value_617 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_600, value_601, value_602, value_603, value_604, value_616)
                                                                    _stmt_stack[-1].append(value_617)
                                                                    value_618 = _Cell(value_617)
                                                                    _stmt_stack[-1].append(value_618)
                                                                    value_619 = _roots.keep(_Vector([value_599, value_618], 2))
                                                                    local_t2p_l1833_9d67f16946_619 = _roots.bind(_Cell(value_619))
                                                                value_621 = _roots.keep(local_t2p_l1833_9d67f16946_619)
                                                                value_622 = value_621
                                                            value_623 = _Cell(value_622)
                                                            _stmt_stack[-1].append(value_623)
                                                            value_624 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_591, value_593, value_595, value_623)
                                                            _stmt_stack[-1].append(value_624)
                                                            value_625 = value_624
                                                        value_626 = _Cell(value_625)
                                                        _stmt_stack[-1].append(value_626)
                                                        value_627 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_572, value_626)
                                                    with _roots.heap.statement_context:
                                                        value_628 = local_t2p_l1811_fc8bc43709_344
                                                        value_629 = _Cell(value_628)
                                                        _stmt_stack[-1].append(value_629)
                                                        value_630 = local_t2p_l1784_efa9f9f464_18.get()
                                                        _stmt_stack[-1].append(value_630)
                                                        value_631 = _Cell(value_630)
                                                        _stmt_stack[-1].append(value_631)
                                                        value_632 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_631)
                                                        _stmt_stack[-1].append(value_632)
                                                        value_633 = _Cell(value_632)
                                                        _stmt_stack[-1].append(value_633)
                                                        value_634 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_633)
                                                        if value_634:
                                                            value_636 = "if"
                                                            value_637 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_636,))
                                                            _stmt_stack[-1].append(value_637)
                                                            value_635 = value_637
                                                        else:
                                                            value_638 = "else if"
                                                            value_639 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_638,))
                                                            _stmt_stack[-1].append(value_639)
                                                            value_635 = value_639
                                                        value_640 = _Cell(value_635)
                                                        _stmt_stack[-1].append(value_640)
                                                        value_641 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_629, value_640)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_642 = local_t2p_l1778_85a84d4ab1_3.get()
                                                                local_t2p_l1834_3aa752bfd6_642 = value_642
                                                                _roots.scopes[-1].append(local_t2p_l1834_3aa752bfd6_642)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_644 = local_t2p_l1834_3aa752bfd6_642
                                                                value_645 = _Cell(value_644)
                                                                _stmt_stack[-1].append(value_645)
                                                                value_646 = "write"
                                                                value_647 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_646,))
                                                                _stmt_stack[-1].append(value_647)
                                                                value_648 = _Cell(value_647)
                                                                _stmt_stack[-1].append(value_648)
                                                                value_649 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_645, value_648)
                                                                _stmt_stack[-1].append(value_649)
                                                                local_t2p_l1835_90b486be38_649 = value_649
                                                                _roots.scopes[-1].append(local_t2p_l1835_90b486be38_649)
                                                            with _roots.heap.statement_context:
                                                                value_651 = local_t2p_l1834_3aa752bfd6_642
                                                                value_652 = _Cell(value_651)
                                                                _stmt_stack[-1].append(value_652)
                                                                value_653 = local_t2p_l1835_90b486be38_649
                                                                value_654 = _Cell(value_653)
                                                                _stmt_stack[-1].append(value_654)
                                                                value_655 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_652, value_654)
                                                                _stmt_stack[-1].append(value_655)
                                                                local_t2p_l1836_728bf8f32b_655 = value_655
                                                                _roots.scopes[-1].append(local_t2p_l1836_728bf8f32b_655)
                                                            value_657 = local_t2p_l1836_728bf8f32b_655
                                                            value_658 = _Cell(value_657)
                                                            _stmt_stack[-1].append(value_658)
                                                            value_659 = local_t2p_l1834_3aa752bfd6_642
                                                            value_660 = _Cell(value_659)
                                                            _stmt_stack[-1].append(value_660)
                                                            value_661 = local_t2p_l1835_90b486be38_649
                                                            value_662 = _Cell(value_661)
                                                            _stmt_stack[-1].append(value_662)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_663 = ""
                                                                    value_664 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_663,))
                                                                    _stmt_stack[-1].append(value_664)
                                                                    value_665 = _Cell(value_664)
                                                                    _stmt_stack[-1].append(value_665)
                                                                    value_666 = local_t2p_l1811_fc8bc43709_344
                                                                    value_667 = _Cell(value_666)
                                                                    _stmt_stack[-1].append(value_667)
                                                                    value_668 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_667)
                                                                    _stmt_stack[-1].append(value_668)
                                                                    value_669 = _Cell(value_668)
                                                                    _stmt_stack[-1].append(value_669)
                                                                    value_670 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_669)
                                                                    _stmt_stack[-1].append(value_670)
                                                                    value_671 = _Cell(value_670)
                                                                    _stmt_stack[-1].append(value_671)
                                                                    value_672 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_665, value_671)
                                                                    _stmt_stack[-1].append(value_672)
                                                                    value_673 = _Cell(value_672)
                                                                    _stmt_stack[-1].append(value_673)
                                                                    value_674 = " ("
                                                                    value_675 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_674,))
                                                                    _stmt_stack[-1].append(value_675)
                                                                    value_676 = _Cell(value_675)
                                                                    _stmt_stack[-1].append(value_676)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_677 = local_t2p_l1810_149d83d473_340
                                                                            value_678 = _Cell(value_677)
                                                                            _stmt_stack[-1].append(value_678)
                                                                            value_679 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_678)
                                                                            _stmt_stack[-1].append(value_679)
                                                                            local_t2p_l1837_6226aaa3da_679 = value_679
                                                                            _roots.scopes[-1].append(local_t2p_l1837_6226aaa3da_679)
                                                                        with _roots.heap.statement_context:
                                                                            value_681 = local_t2p_l1837_6226aaa3da_679
                                                                            value_682 = _Cell(value_681)
                                                                            _stmt_stack[-1].append(value_682)
                                                                            value_683 = "join"
                                                                            value_684 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_683,))
                                                                            _stmt_stack[-1].append(value_684)
                                                                            value_685 = _Cell(value_684)
                                                                            _stmt_stack[-1].append(value_685)
                                                                            value_686 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_682, value_685)
                                                                            _stmt_stack[-1].append(value_686)
                                                                            local_t2p_l1838_93c4bf17fb_686 = value_686
                                                                            _roots.scopes[-1].append(local_t2p_l1838_93c4bf17fb_686)
                                                                        with _roots.heap.statement_context:
                                                                            value_688 = local_t2p_l1837_6226aaa3da_679
                                                                            value_689 = _Cell(value_688)
                                                                            _stmt_stack[-1].append(value_689)
                                                                            value_690 = local_t2p_l1838_93c4bf17fb_686
                                                                            value_691 = _Cell(value_690)
                                                                            _stmt_stack[-1].append(value_691)
                                                                            value_692 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_689, value_691)
                                                                            _stmt_stack[-1].append(value_692)
                                                                            local_t2p_l1839_d5e07013e0_692 = value_692
                                                                            _roots.scopes[-1].append(local_t2p_l1839_d5e07013e0_692)
                                                                        value_694 = local_t2p_l1839_d5e07013e0_692
                                                                        value_695 = _Cell(value_694)
                                                                        _stmt_stack[-1].append(value_695)
                                                                        value_696 = local_t2p_l1837_6226aaa3da_679
                                                                        value_697 = _Cell(value_696)
                                                                        _stmt_stack[-1].append(value_697)
                                                                        value_698 = local_t2p_l1838_93c4bf17fb_686
                                                                        value_699 = _Cell(value_698)
                                                                        _stmt_stack[-1].append(value_699)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_700 = " || "
                                                                                value_701 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_700,))
                                                                                value_702 = _Cell(value_701)
                                                                                value_703 = _Vector([value_702], 1)
                                                                                local_t2p_l1840_519ddbc968_703 = _roots.bind(_Cell(value_703))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_705 = _roots.keep(local_t2p_l1840_519ddbc968_703)
                                                                            value_706 = value_705
                                                                        value_707 = _Cell(value_706)
                                                                        _stmt_stack[-1].append(value_707)
                                                                        value_708 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_695, value_697, value_699, value_707)
                                                                        _stmt_stack[-1].append(value_708)
                                                                        value_709 = value_708
                                                                    value_710 = _Cell(value_709)
                                                                    _stmt_stack[-1].append(value_710)
                                                                    value_711 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_710)
                                                                    _stmt_stack[-1].append(value_711)
                                                                    value_712 = _Cell(value_711)
                                                                    _stmt_stack[-1].append(value_712)
                                                                    value_713 = ") {"
                                                                    value_714 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_713,))
                                                                    _stmt_stack[-1].append(value_714)
                                                                    value_715 = _Cell(value_714)
                                                                    _stmt_stack[-1].append(value_715)
                                                                    value_716 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_712, value_715)
                                                                    _stmt_stack[-1].append(value_716)
                                                                    value_717 = _Cell(value_716)
                                                                    _stmt_stack[-1].append(value_717)
                                                                    value_718 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_676, value_717)
                                                                    _stmt_stack[-1].append(value_718)
                                                                    value_719 = _Cell(value_718)
                                                                    _stmt_stack[-1].append(value_719)
                                                                    value_720 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_673, value_719)
                                                                    _stmt_stack[-1].append(value_720)
                                                                    value_721 = _Cell(value_720)
                                                                    _stmt_stack[-1].append(value_721)
                                                                    value_722 = _roots.keep(_Vector([value_721], 1))
                                                                    local_t2p_l1841_37671b7c6f_722 = _roots.bind(_Cell(value_722))
                                                                value_724 = _roots.keep(local_t2p_l1841_37671b7c6f_722)
                                                                value_725 = value_724
                                                            value_726 = _Cell(value_725)
                                                            _stmt_stack[-1].append(value_726)
                                                            value_727 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_658, value_660, value_662, value_726)
                                                            _stmt_stack[-1].append(value_727)
                                                            value_728 = value_727
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_729 = local_t2p_l1778_85a84d4ab1_3.get()
                                                                local_t2p_l1842_ea6b8f385e_729 = value_729
                                                                _roots.scopes[-1].append(local_t2p_l1842_ea6b8f385e_729)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_731 = local_t2p_l1842_ea6b8f385e_729
                                                                value_732 = _Cell(value_731)
                                                                _stmt_stack[-1].append(value_732)
                                                                value_733 = "indented"
                                                                value_734 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_733,))
                                                                _stmt_stack[-1].append(value_734)
                                                                value_735 = _Cell(value_734)
                                                                _stmt_stack[-1].append(value_735)
                                                                value_736 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_732, value_735)
                                                                _stmt_stack[-1].append(value_736)
                                                                local_t2p_l1843_a2928fea3d_736 = value_736
                                                                _roots.scopes[-1].append(local_t2p_l1843_a2928fea3d_736)
                                                            with _roots.heap.statement_context:
                                                                value_738 = local_t2p_l1842_ea6b8f385e_729
                                                                value_739 = _Cell(value_738)
                                                                _stmt_stack[-1].append(value_739)
                                                                value_740 = local_t2p_l1843_a2928fea3d_736
                                                                value_741 = _Cell(value_740)
                                                                _stmt_stack[-1].append(value_741)
                                                                value_742 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_739, value_741)
                                                                _stmt_stack[-1].append(value_742)
                                                                local_t2p_l1844_94b0f3c920_742 = value_742
                                                                _roots.scopes[-1].append(local_t2p_l1844_94b0f3c920_742)
                                                            value_744 = local_t2p_l1844_94b0f3c920_742
                                                            value_745 = _Cell(value_744)
                                                            _stmt_stack[-1].append(value_745)
                                                            value_746 = local_t2p_l1842_ea6b8f385e_729
                                                            value_747 = _Cell(value_746)
                                                            _stmt_stack[-1].append(value_747)
                                                            value_748 = local_t2p_l1843_a2928fea3d_736
                                                            value_749 = _Cell(value_748)
                                                            _stmt_stack[-1].append(value_749)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_750 = _Cell("")
                                                                    _stmt_stack[-1].append(value_750)
                                                                    value_751 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_751)
                                                                    value_752 = _Cell("(d) => {\n            const branchOutput = generateCheck(d, ctx, option, accessor);\n            d.write(`${outputVar} = ${branchOutput};`);\n        }")
                                                                    _stmt_stack[-1].append(value_752)
                                                                    value_753 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_753)
                                                                    value_754 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_754)
                                                                    value_755 = local_t2p_l1779_f7c40e9cf6_4.get()
                                                                    _stmt_stack[-1].append(value_755)
                                                                    value_756 = _Cell(value_755)
                                                                    _stmt_stack[-1].append(value_756)
                                                                    value_757 = local_t2p_l1781_1b4cc8ff69_6.get()
                                                                    _stmt_stack[-1].append(value_757)
                                                                    value_758 = _Cell(value_757)
                                                                    _stmt_stack[-1].append(value_758)
                                                                    value_759 = local_t2p_l1783_c846255eaf_14.get()
                                                                    _stmt_stack[-1].append(value_759)
                                                                    value_760 = _Cell(value_759)
                                                                    _stmt_stack[-1].append(value_760)
                                                                    value_761 = local_t2p_l1808_8d3b704df6_332
                                                                    value_762 = _Cell(value_761)
                                                                    _stmt_stack[-1].append(value_762)
                                                                    def value_763(capture0, capture1, capture2, capture3):
                                                                        def invoke(argument4, argument5, argument6, argument7):
                                                                            return unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_c717ca70bf(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                                                        def clone():
                                                                            value_764 = capture0.get()
                                                                            value_765 = _storage._copy_e18b50ad06c684(value_764, True)
                                                                            value_766 = _Cell(value_765)
                                                                            value_767 = capture1.get()
                                                                            value_768 = _storage._copy_e18b50ad06c684(value_767, True)
                                                                            value_769 = _Cell(value_768)
                                                                            value_770 = capture2.get()
                                                                            value_771 = _Cell(value_770)
                                                                            value_772 = capture3.get()
                                                                            value_773 = _storage._copy_e18b50ad06c684(value_772, True)
                                                                            value_774 = _Cell(value_773)
                                                                            return value_763(value_766, value_769, value_771, value_774)
                                                                        return _Function(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_c717ca70bf, invoke, clone, state._function_code(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_c717ca70bf), (state, capture0, capture1, capture2, capture3,))
                                                                    value_775 = _roots.keep(value_763(value_756, value_758, value_760, value_762))
                                                                    value_776 = _Cell(value_775)
                                                                    _stmt_stack[-1].append(value_776)
                                                                    value_777 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_750, value_751, value_752, value_753, value_754, value_776)
                                                                    _stmt_stack[-1].append(value_777)
                                                                    value_778 = _Cell(value_777)
                                                                    _stmt_stack[-1].append(value_778)
                                                                    value_779 = _roots.keep(_Vector([value_778], 1))
                                                                    local_t2p_l1845_fb27d92f6e_779 = _roots.bind(_Cell(value_779))
                                                                value_781 = _roots.keep(local_t2p_l1845_fb27d92f6e_779)
                                                                value_782 = value_781
                                                            value_783 = _Cell(value_782)
                                                            _stmt_stack[-1].append(value_783)
                                                            value_784 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_745, value_747, value_749, value_783)
                                                            _stmt_stack[-1].append(value_784)
                                                            value_785 = value_784
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_786 = local_t2p_l1778_85a84d4ab1_3.get()
                                                                local_t2p_l1846_c34a4e86d0_786 = value_786
                                                                _roots.scopes[-1].append(local_t2p_l1846_c34a4e86d0_786)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_788 = local_t2p_l1846_c34a4e86d0_786
                                                                value_789 = _Cell(value_788)
                                                                _stmt_stack[-1].append(value_789)
                                                                value_790 = "write"
                                                                value_791 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_790,))
                                                                _stmt_stack[-1].append(value_791)
                                                                value_792 = _Cell(value_791)
                                                                _stmt_stack[-1].append(value_792)
                                                                value_793 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_789, value_792)
                                                                _stmt_stack[-1].append(value_793)
                                                                local_t2p_l1847_695a0eb042_793 = value_793
                                                                _roots.scopes[-1].append(local_t2p_l1847_695a0eb042_793)
                                                            with _roots.heap.statement_context:
                                                                value_795 = local_t2p_l1846_c34a4e86d0_786
                                                                value_796 = _Cell(value_795)
                                                                _stmt_stack[-1].append(value_796)
                                                                value_797 = local_t2p_l1847_695a0eb042_793
                                                                value_798 = _Cell(value_797)
                                                                _stmt_stack[-1].append(value_798)
                                                                value_799 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_796, value_798)
                                                                _stmt_stack[-1].append(value_799)
                                                                local_t2p_l1848_9e43fe2c72_799 = value_799
                                                                _roots.scopes[-1].append(local_t2p_l1848_9e43fe2c72_799)
                                                            value_801 = local_t2p_l1848_9e43fe2c72_799
                                                            value_802 = _Cell(value_801)
                                                            _stmt_stack[-1].append(value_802)
                                                            value_803 = local_t2p_l1846_c34a4e86d0_786
                                                            value_804 = _Cell(value_803)
                                                            _stmt_stack[-1].append(value_804)
                                                            value_805 = local_t2p_l1847_695a0eb042_793
                                                            value_806 = _Cell(value_805)
                                                            _stmt_stack[-1].append(value_806)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_807 = "}"
                                                                    value_808 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_807,))
                                                                    value_809 = _Cell(value_808)
                                                                    value_810 = _Vector([value_809], 1)
                                                                    local_t2p_l1849_0bfb7e6490_810 = _roots.bind(_Cell(value_810))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_812 = _roots.keep(local_t2p_l1849_0bfb7e6490_810)
                                                                value_813 = value_812
                                                            value_814 = _Cell(value_813)
                                                            _stmt_stack[-1].append(value_814)
                                                            value_815 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_802, value_804, value_806, value_814)
                                                            _stmt_stack[-1].append(value_815)
                                                            value_816 = value_815
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_817 = False
                                                                    value_818 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_817,))
                                                                    local_t2p_l1850_2aec6ece6e_818 = value_818
                                                                    _roots.scopes[-1].append(local_t2p_l1850_2aec6ece6e_818)
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_820 = local_t2p_l1784_efa9f9f464_18.get()
                                                                    _stmt_stack[-1].append(value_820)
                                                                    value_821 = _Cell(value_820)
                                                                    _stmt_stack[-1].append(value_821)
                                                                    value_822 = local_t2p_l1850_2aec6ece6e_818
                                                                    value_823 = _Cell(value_822)
                                                                    _stmt_stack[-1].append(value_823)
                                                                    value_824 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_821, value_823)
                                                                value_825 = local_t2p_l1850_2aec6ece6e_818
                                                                value_826 = value_825
                                                            value_827 = _roots.keep(value_826)
                                            value_327()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_828():
                                                nonlocal local_t2p_l1807_3763327257_320
                                                _stmt_stack.append([])
                                                try:
                                                    value_829 = local_t2p_l1806_b3808705ac_315.get()
                                                    _stmt_stack[-1].append(value_829)
                                                    value_830 = _Cell(value_829)
                                                    _stmt_stack[-1].append(value_830)
                                                    value_831 = local_t2p_l1807_3763327257_320
                                                    value_832 = value_831 + 1.0
                                                    value_833 = _Cell(value_832)
                                                    _stmt_stack[-1].append(value_833)
                                                    value_834 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_830, value_833)
                                                    local_t2p_l1807_3763327257_320 = value_834
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_828()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_323:
                                if value_323.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1851_a3abf82a2e_834 = _roots.bind(_Cell(value_323.value))
                                        with _roots.heap.statement_context:
                                            value_836 = None
                                            try:
                                                try:
                                                    def value_838():
                                                        nonlocal local_t2p_l1807_3763327257_320
                                                        with _roots.heap.statement_context:
                                                            value_839 = local_t2p_l1806_b3808705ac_315.get()
                                                            _stmt_stack[-1].append(value_839)
                                                            value_840 = _Cell(value_839)
                                                            _stmt_stack[-1].append(value_840)
                                                            value_841 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_840)
                                                    value_838()
                                                except _Thrown as value_837:
                                                    if value_837.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l1852_16a853ecf2_841 = _roots.bind(_Cell(value_837.value))
                                                    else:
                                                        raise
                                            except BaseException as value_837:
                                                value_836 = value_837
                                            if not isinstance(value_836, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_836):
                                                        pass
                                                except BaseException as value_837:
                                                    value_836 = value_837
                                            if value_836 is not None:
                                                raise value_836
                                        _stmt_stack.append([])
                                        try:
                                            value_843 = local_t2p_l1851_a3abf82a2e_834.get()
                                            _stmt_stack[-1].append(value_843)
                                            raise _Thrown("_exception_e18b50ad06c684", value_843, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_323:
                            value_322 = value_323
                        if not isinstance(value_322, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_322):
                                    _stmt_stack.append([])
                                    try:
                                        value_844 = local_t2p_l1806_b3808705ac_315.get()
                                        _stmt_stack[-1].append(value_844)
                                        value_845 = _Cell(value_844)
                                        _stmt_stack[-1].append(value_845)
                                        value_846 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_845)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_323:
                                value_322 = value_323
                        if value_322 is not None:
                            raise value_322
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_847 = local_t2p_l1778_85a84d4ab1_3.get()
                        local_t2p_l1853_8f5ffdd6e7_847 = value_847
                        _roots.scopes[-1].append(local_t2p_l1853_8f5ffdd6e7_847)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_849 = local_t2p_l1853_8f5ffdd6e7_847
                        value_850 = _Cell(value_849)
                        _stmt_stack[-1].append(value_850)
                        value_851 = "write"
                        value_852 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_851,))
                        _stmt_stack[-1].append(value_852)
                        value_853 = _Cell(value_852)
                        _stmt_stack[-1].append(value_853)
                        value_854 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_850, value_853)
                        _stmt_stack[-1].append(value_854)
                        local_t2p_l1854_9627dafb4c_854 = value_854
                        _roots.scopes[-1].append(local_t2p_l1854_9627dafb4c_854)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_856 = local_t2p_l1853_8f5ffdd6e7_847
                        value_857 = _Cell(value_856)
                        _stmt_stack[-1].append(value_857)
                        value_858 = local_t2p_l1854_9627dafb4c_854
                        value_859 = _Cell(value_858)
                        _stmt_stack[-1].append(value_859)
                        value_860 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_857, value_859)
                        _stmt_stack[-1].append(value_860)
                        local_t2p_l1855_109a78123b_860 = value_860
                        _roots.scopes[-1].append(local_t2p_l1855_109a78123b_860)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_862 = local_t2p_l1855_109a78123b_860
                    value_863 = _Cell(value_862)
                    _stmt_stack[-1].append(value_863)
                    value_864 = local_t2p_l1853_8f5ffdd6e7_847
                    value_865 = _Cell(value_864)
                    _stmt_stack[-1].append(value_865)
                    value_866 = local_t2p_l1854_9627dafb4c_854
                    value_867 = _Cell(value_866)
                    _stmt_stack[-1].append(value_867)
                    with _roots.heap.scope_context:
                        try:
                            value_868 = "else { return INVALID; }"
                            value_869 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_868,))
                            value_870 = _Cell(value_869)
                            value_871 = _Vector([value_870], 1)
                            local_t2p_l1856_7b4f91d086_871 = _roots.bind(_Cell(value_871))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_873 = _roots.keep(local_t2p_l1856_7b4f91d086_871)
                        value_874 = value_873
                    value_875 = _Cell(value_874)
                    _stmt_stack[-1].append(value_875)
                    value_876 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_863, value_865, value_867, value_875)
                    _stmt_stack[-1].append(value_876)
                    value_877 = value_876
            except (_Return, _Thrown) as _stmt_error:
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
                value_878 = local_t2p_l1783_c846255eaf_14.get()
                _stmt_stack[-1].append(value_878)
                value_879 = _Cell(value_878)
                _stmt_stack[-1].append(value_879)
                value_880 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_879)
                _stmt_stack[-1].append(value_880)
                raise _Return(value_880)
            except (_Return, _Thrown) as _stmt_error:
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
                value_881 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_881)
                raise _Return(value_881)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a5ca4fba46 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a5ca4fba46(state, local_t2p_l1902_d8903ce474_0, local_t2p_l1903_468bfb5cb5_1, local_t2p_l1904_b6d0284e8d_2, local_t2p_l1905_5545156cf8_3, local_t2p_l1906_a90da381cf_4, local_t2p_l1907_0528553063_5, local_t2p_l1908_5cafaa0419_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a5ca4fba46"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5ca4fba46, unit_0fd696333616, unit_20d5a04e0279, unit_232313f05355, unit_27fa1200fdb8, unit_2fd2b32da27f, unit_444b26dc5b65, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_67ea2f6cc884, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_932fa0dc201b, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b0a1f694f5e0, unit_b33c606c9e38, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_d8c8de904049, unit_de618a50001c, unit_e96060603661, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5ca4fba46:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_e as unit_20d5a04e0279
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_b as unit_444b26dc5b65
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_1 as unit_b0a1f694f5e0
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_7 as unit_d8c8de904049
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_8 as unit_e96060603661
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5ca4fba46 = True
    with state._heap.frame(state, (local_t2p_l1902_d8903ce474_0, local_t2p_l1903_468bfb5cb5_1, local_t2p_l1904_b6d0284e8d_2, local_t2p_l1905_5545156cf8_3, local_t2p_l1906_a90da381cf_4, local_t2p_l1907_0528553063_5, local_t2p_l1908_5cafaa0419_6,)) as _roots:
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
                local_t2p_l1909_ee6cc7fb0c_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = _Cell("isPlainObjectConst")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1910_b534dde5ce_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1910_b534dde5ce_14)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l1911_b649cd1f4c_18 = _roots.bind(_Cell(value_18))
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = _Cell("kVar")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l1912_3acad03da0_22 = value_22
                _roots.scopes[-1].append(local_t2p_l1912_3acad03da0_22)
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = _Cell("valVar")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l1913_c6d270a1f2_26 = value_26
                _roots.scopes[-1].append(local_t2p_l1913_c6d270a1f2_26)
            except (_Return, _Thrown) as _stmt_error:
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
                value_28 = _Cell("recordDef")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(False)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l1914_35bf4bfbae_30 = value_30
                _roots.scopes[-1].append(local_t2p_l1914_35bf4bfbae_30)
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = _Cell("keyValues")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(False)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                local_t2p_l1915_3f4f0d543f_34 = value_34
                _roots.scopes[-1].append(local_t2p_l1915_3f4f0d543f_34)
            except (_Return, _Thrown) as _stmt_error:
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
                value_36 = _Cell("keyDef")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(False)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                local_t2p_l1916_6e9684e532_38 = _roots.bind(_Cell(value_38))
            except (_Return, _Thrown) as _stmt_error:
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
                value_40 = _Cell("keyIsBareString")
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(False)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_40, value_41)
                _stmt_stack[-1].append(value_42)
                local_t2p_l1917_77e9bf6a1a_42 = value_42
                _roots.scopes[-1].append(local_t2p_l1917_77e9bf6a1a_42)
            except (_Return, _Thrown) as _stmt_error:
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
                value_44 = local_t2p_l1909_ee6cc7fb0c_10.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l1907_0528553063_5.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("_zod")
                _stmt_stack[-1].append(value_48)
                value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_47, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("def")
                _stmt_stack[-1].append(value_51)
                value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_50, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_45, value_53)
            except (_Return, _Thrown) as _stmt_error:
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
                value_55 = local_t2p_l1910_b534dde5ce_14
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185")
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("addConstant")
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(2.0)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell("function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}")
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(True)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(True)
                _stmt_stack[-1].append(value_62)
                def value_63():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_63()
                    return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
                value_64 = _roots.keep(value_63())
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_57, value_58, value_59, value_60, value_61, value_62, value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_70 = local_t2p_l1906_a90da381cf_4.get()
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell("isPlainObject")
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_75, value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _roots.keep(_Vector([value_71, value_78], 2))
                        local_t2p_l1918_cd59199580_79 = _roots.bind(_Cell(value_79))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_81 = _roots.keep(local_t2p_l1918_cd59199580_79)
                    value_82 = value_81
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell("addConstant")
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(True)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_67, value_69, value_83, value_84, value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_56, value_87)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_89 = local_t2p_l1905_5545156cf8_3.get()
                        local_t2p_l1919_245eb2d1b6_89 = value_89
                        _roots.scopes[-1].append(local_t2p_l1919_245eb2d1b6_89)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_91 = local_t2p_l1919_245eb2d1b6_89
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = "write"
                        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_92, value_95)
                        _stmt_stack[-1].append(value_96)
                        local_t2p_l1920_54b69cf605_96 = value_96
                        _roots.scopes[-1].append(local_t2p_l1920_54b69cf605_96)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_98 = local_t2p_l1919_245eb2d1b6_89
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l1920_54b69cf605_96
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_99, value_101)
                        _stmt_stack[-1].append(value_102)
                        local_t2p_l1921_250bb7ad7b_102 = value_102
                        _roots.scopes[-1].append(local_t2p_l1921_250bb7ad7b_102)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_104 = local_t2p_l1921_250bb7ad7b_102
                    value_105 = _Cell(value_104)
                    _stmt_stack[-1].append(value_105)
                    value_106 = local_t2p_l1919_245eb2d1b6_89
                    value_107 = _Cell(value_106)
                    _stmt_stack[-1].append(value_107)
                    value_108 = local_t2p_l1920_54b69cf605_96
                    value_109 = _Cell(value_108)
                    _stmt_stack[-1].append(value_109)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_110 = "if (!"
                            value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
                            _stmt_stack[-1].append(value_111)
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = local_t2p_l1910_b534dde5ce_14
                            value_114 = _Cell(value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell(value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_112, value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = _Cell(value_119)
                            _stmt_stack[-1].append(value_120)
                            value_121 = "("
                            value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_121,))
                            _stmt_stack[-1].append(value_122)
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = local_t2p_l1908_5cafaa0419_6.get()
                            _stmt_stack[-1].append(value_124)
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_125)
                            _stmt_stack[-1].append(value_126)
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = ")) return INVALID;"
                            value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_128,))
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_127, value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_123, value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_120, value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = _roots.keep(_Vector([value_136], 1))
                            local_t2p_l1922_623a4edd21_137 = _roots.bind(_Cell(value_137))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_139 = _roots.keep(local_t2p_l1922_623a4edd21_137)
                        value_140 = value_139
                    value_141 = _Cell(value_140)
                    _stmt_stack[-1].append(value_141)
                    value_142 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_105, value_107, value_109, value_141)
                    _stmt_stack[-1].append(value_142)
                    value_143 = value_142
            except (_Return, _Thrown) as _stmt_error:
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
                value_144 = local_t2p_l1911_b649cd1f4c_18.get()
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell("newVar")
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell(1.0)
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell(True)
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(True)
                _stmt_stack[-1].append(value_151)
                def value_152():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_152()
                    return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                value_153 = _roots.keep(value_152())
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_146, value_147, value_148, value_149, value_150, value_151, value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                with _roots.heap.scope_context:
                    try:
                        value_159 = local_t2p_l1906_a90da381cf_4.get()
                        value_160 = _Cell(value_159)
                        value_161 = _Vector([value_160], 1)
                        local_t2p_l1923_213ce400fc_161 = _roots.bind(_Cell(value_161))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_163 = _roots.keep(local_t2p_l1923_213ce400fc_161)
                    value_164 = value_163
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell("newVar")
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(True)
                _stmt_stack[-1].append(value_167)
                value_168 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_156, value_158, value_165, value_166, value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_145, value_169)
            except (_Return, _Thrown) as _stmt_error:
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
                value_171 = local_t2p_l1912_3acad03da0_22
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell("newVar")
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell(1.0)
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell(True)
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell(True)
                _stmt_stack[-1].append(value_178)
                def value_179():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_179()
                    return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                value_180 = _roots.keep(value_179())
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_173, value_174, value_175, value_176, value_177, value_178, value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                with _roots.heap.scope_context:
                    try:
                        value_186 = local_t2p_l1906_a90da381cf_4.get()
                        value_187 = _Cell(value_186)
                        value_188 = _Vector([value_187], 1)
                        local_t2p_l1924_9bae484bcf_188 = _roots.bind(_Cell(value_188))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_190 = _roots.keep(local_t2p_l1924_9bae484bcf_188)
                    value_191 = value_190
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell("newVar")
                _stmt_stack[-1].append(value_193)
                value_194 = _Cell(True)
                _stmt_stack[-1].append(value_194)
                value_195 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_183, value_185, value_192, value_193, value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell(value_195)
                _stmt_stack[-1].append(value_196)
                value_197 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_172, value_196)
            except (_Return, _Thrown) as _stmt_error:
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
                value_198 = local_t2p_l1913_c6d270a1f2_26
                value_199 = _Cell(value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell("newVar")
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell(1.0)
                _stmt_stack[-1].append(value_202)
                value_203 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell(True)
                _stmt_stack[-1].append(value_204)
                value_205 = _Cell(True)
                _stmt_stack[-1].append(value_205)
                def value_206():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_206()
                    return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                value_207 = _roots.keep(value_206())
                value_208 = _Cell(value_207)
                _stmt_stack[-1].append(value_208)
                value_209 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_200, value_201, value_202, value_203, value_204, value_205, value_208)
                _stmt_stack[-1].append(value_209)
                value_210 = _Cell(value_209)
                _stmt_stack[-1].append(value_210)
                value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_211)
                value_212 = _Cell(value_211)
                _stmt_stack[-1].append(value_212)
                with _roots.heap.scope_context:
                    try:
                        value_213 = local_t2p_l1906_a90da381cf_4.get()
                        value_214 = _Cell(value_213)
                        value_215 = _Vector([value_214], 1)
                        local_t2p_l1925_6dd74d721f_215 = _roots.bind(_Cell(value_215))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_217 = _roots.keep(local_t2p_l1925_6dd74d721f_215)
                    value_218 = value_217
                value_219 = _Cell(value_218)
                _stmt_stack[-1].append(value_219)
                value_220 = _Cell("newVar")
                _stmt_stack[-1].append(value_220)
                value_221 = _Cell(True)
                _stmt_stack[-1].append(value_221)
                value_222 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_210, value_212, value_219, value_220, value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = _Cell(value_222)
                _stmt_stack[-1].append(value_223)
                value_224 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_199, value_223)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_225 = local_t2p_l1905_5545156cf8_3.get()
                        local_t2p_l1926_14e96e0839_225 = value_225
                        _roots.scopes[-1].append(local_t2p_l1926_14e96e0839_225)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_227 = local_t2p_l1926_14e96e0839_225
                        value_228 = _Cell(value_227)
                        _stmt_stack[-1].append(value_228)
                        value_229 = "write"
                        value_230 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_229,))
                        _stmt_stack[-1].append(value_230)
                        value_231 = _Cell(value_230)
                        _stmt_stack[-1].append(value_231)
                        value_232 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_228, value_231)
                        _stmt_stack[-1].append(value_232)
                        local_t2p_l1927_99582d3672_232 = value_232
                        _roots.scopes[-1].append(local_t2p_l1927_99582d3672_232)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_234 = local_t2p_l1926_14e96e0839_225
                        value_235 = _Cell(value_234)
                        _stmt_stack[-1].append(value_235)
                        value_236 = local_t2p_l1927_99582d3672_232
                        value_237 = _Cell(value_236)
                        _stmt_stack[-1].append(value_237)
                        value_238 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_235, value_237)
                        _stmt_stack[-1].append(value_238)
                        local_t2p_l1928_f233828936_238 = value_238
                        _roots.scopes[-1].append(local_t2p_l1928_f233828936_238)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_240 = local_t2p_l1928_f233828936_238
                    value_241 = _Cell(value_240)
                    _stmt_stack[-1].append(value_241)
                    value_242 = local_t2p_l1926_14e96e0839_225
                    value_243 = _Cell(value_242)
                    _stmt_stack[-1].append(value_243)
                    value_244 = local_t2p_l1927_99582d3672_232
                    value_245 = _Cell(value_244)
                    _stmt_stack[-1].append(value_245)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_246 = "const "
                            value_247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_246,))
                            _stmt_stack[-1].append(value_247)
                            value_248 = _Cell(value_247)
                            _stmt_stack[-1].append(value_248)
                            value_249 = local_t2p_l1911_b649cd1f4c_18.get()
                            _stmt_stack[-1].append(value_249)
                            value_250 = _Cell(value_249)
                            _stmt_stack[-1].append(value_250)
                            value_251 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_250)
                            _stmt_stack[-1].append(value_251)
                            value_252 = _Cell(value_251)
                            _stmt_stack[-1].append(value_252)
                            value_253 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_252)
                            _stmt_stack[-1].append(value_253)
                            value_254 = _Cell(value_253)
                            _stmt_stack[-1].append(value_254)
                            value_255 = " = {};"
                            value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_255,))
                            _stmt_stack[-1].append(value_256)
                            value_257 = _Cell(value_256)
                            _stmt_stack[-1].append(value_257)
                            value_258 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_254, value_257)
                            _stmt_stack[-1].append(value_258)
                            value_259 = _Cell(value_258)
                            _stmt_stack[-1].append(value_259)
                            value_260 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_248, value_259)
                            _stmt_stack[-1].append(value_260)
                            value_261 = _Cell(value_260)
                            _stmt_stack[-1].append(value_261)
                            value_262 = _roots.keep(_Vector([value_261], 1))
                            local_t2p_l1929_4085aa7148_262 = _roots.bind(_Cell(value_262))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_264 = _roots.keep(local_t2p_l1929_4085aa7148_262)
                        value_265 = value_264
                    value_266 = _Cell(value_265)
                    _stmt_stack[-1].append(value_266)
                    value_267 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_241, value_243, value_245, value_266)
                    _stmt_stack[-1].append(value_267)
                    value_268 = value_267
            except (_Return, _Thrown) as _stmt_error:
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
                value_269 = local_t2p_l1914_35bf4bfbae_30
                value_270 = _Cell(value_269)
                _stmt_stack[-1].append(value_270)
                value_271 = local_t2p_l1909_ee6cc7fb0c_10.get()
                _stmt_stack[-1].append(value_271)
                value_272 = _Cell(value_271)
                _stmt_stack[-1].append(value_272)
                value_273 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_272)
                _stmt_stack[-1].append(value_273)
                value_274 = _Cell(value_273)
                _stmt_stack[-1].append(value_274)
                value_275 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_270, value_274)
            except (_Return, _Thrown) as _stmt_error:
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
                value_276 = local_t2p_l1915_3f4f0d543f_34
                value_277 = _Cell(value_276)
                _stmt_stack[-1].append(value_277)
                value_278 = local_t2p_l1914_35bf4bfbae_30
                value_279 = _Cell(value_278)
                _stmt_stack[-1].append(value_279)
                value_280 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_279)
                _stmt_stack[-1].append(value_280)
                value_281 = _Cell(value_280)
                _stmt_stack[-1].append(value_281)
                value_282 = _Cell("partial")
                _stmt_stack[-1].append(value_282)
                value_283 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_281, value_282)
                _stmt_stack[-1].append(value_283)
                value_284 = _Cell(value_283)
                _stmt_stack[-1].append(value_284)
                value_285 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_284)
                if value_285:
                    value_287 = _Cell("undefined")
                    _stmt_stack[-1].append(value_287)
                    value_288 = _Cell(True)
                    _stmt_stack[-1].append(value_288)
                    value_289 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_287, value_288)
                    _stmt_stack[-1].append(value_289)
                    value_286 = value_289
                else:
                    value_290 = local_t2p_l1909_ee6cc7fb0c_10.get()
                    _stmt_stack[-1].append(value_290)
                    value_291 = _Cell(value_290)
                    _stmt_stack[-1].append(value_291)
                    value_292 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_291)
                    _stmt_stack[-1].append(value_292)
                    value_293 = _Cell(value_292)
                    _stmt_stack[-1].append(value_293)
                    value_294 = _Cell("keyType")
                    _stmt_stack[-1].append(value_294)
                    value_295 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_293, value_294)
                    _stmt_stack[-1].append(value_295)
                    value_296 = _Cell(value_295)
                    _stmt_stack[-1].append(value_296)
                    value_297 = _Cell("_zod")
                    _stmt_stack[-1].append(value_297)
                    value_298 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_296, value_297)
                    _stmt_stack[-1].append(value_298)
                    value_299 = _Cell(value_298)
                    _stmt_stack[-1].append(value_299)
                    value_300 = _Cell("values")
                    _stmt_stack[-1].append(value_300)
                    value_301 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_299, value_300)
                    _stmt_stack[-1].append(value_301)
                    value_286 = value_301
                value_302 = _Cell(value_286)
                _stmt_stack[-1].append(value_302)
                value_303 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_277, value_302)
            except (_Return, _Thrown) as _stmt_error:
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
                value_304 = local_t2p_l1915_3f4f0d543f_34
                value_305 = _Cell(value_304)
                _stmt_stack[-1].append(value_305)
                value_306 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_305)
                _stmt_stack[-1].append(value_306)
                value_307 = _Cell(value_306)
                _stmt_stack[-1].append(value_307)
                value_308 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_307)
                if value_308:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_309 = _Cell("inputKeys")
                            _stmt_stack[-1].append(value_309)
                            value_310 = _Cell(False)
                            _stmt_stack[-1].append(value_310)
                            value_311 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_309, value_310)
                            _stmt_stack[-1].append(value_311)
                            local_t2p_l1930_d101fcf8e2_311 = _roots.bind(_Cell(value_311))
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_313 = _Cell("knownKeysConst")
                            _stmt_stack[-1].append(value_313)
                            value_314 = _Cell(False)
                            _stmt_stack[-1].append(value_314)
                            value_315 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_313, value_314)
                            _stmt_stack[-1].append(value_315)
                            local_t2p_l1931_a8be34675c_315 = value_315
                            _roots.scopes[-1].append(local_t2p_l1931_a8be34675c_315)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_317 = local_t2p_l1930_d101fcf8e2_311.get()
                            _stmt_stack[-1].append(value_317)
                            value_318 = _Cell(value_317)
                            _stmt_stack[-1].append(value_318)
                            with _roots.heap.scope_context:
                                try:
                                    value_319 = _Vector([], 0)
                                    local_t2p_l1932_807f741944_319 = _roots.bind(_Cell(value_319))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_321 = _roots.keep(local_t2p_l1932_807f741944_319)
                                value_322 = value_321
                            value_323 = _Cell(value_322)
                            _stmt_stack[-1].append(value_323)
                            value_324 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_323)
                            _stmt_stack[-1].append(value_324)
                            value_325 = _Cell(value_324)
                            _stmt_stack[-1].append(value_325)
                            value_326 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_318, value_325)
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_327 = local_t2p_l1915_3f4f0d543f_34
                                    value_328 = _Cell(value_327)
                                    _stmt_stack[-1].append(value_328)
                                    value_329 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_328)
                                    _stmt_stack[-1].append(value_329)
                                    value_330 = _Cell(value_329)
                                    _stmt_stack[-1].append(value_330)
                                    value_331 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_330)
                                    _stmt_stack[-1].append(value_331)
                                    local_t2p_l1933_0e7d03d5a6_331 = _roots.bind(_Cell(value_331))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_333 = local_t2p_l1933_0e7d03d5a6_331.get()
                                    _stmt_stack[-1].append(value_333)
                                    value_334 = _Cell(value_333)
                                    _stmt_stack[-1].append(value_334)
                                    value_335 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_335)
                                    value_336 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_334, value_335)
                                    local_t2p_l1934_a5aa7af499_336 = value_336
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_338 = None
                                    try:
                                        try:
                                            def value_340():
                                                nonlocal local_t2p_l1934_a5aa7af499_336
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_341 = local_t2p_l1934_a5aa7af499_336
                                                            value_342 = value_341 >= 0.0
                                                            value_343 = value_342
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_343:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_344 = local_t2p_l1933_0e7d03d5a6_331.get()
                                                                    _stmt_stack[-1].append(value_344)
                                                                    value_345 = _Cell(value_344)
                                                                    _stmt_stack[-1].append(value_345)
                                                                    value_346 = local_t2p_l1934_a5aa7af499_336
                                                                    value_347 = _Cell(value_346)
                                                                    _stmt_stack[-1].append(value_347)
                                                                    value_348 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_345, value_347)
                                                                    _stmt_stack[-1].append(value_348)
                                                                    local_t2p_l1935_873eb7d470_348 = _roots.bind(_Cell(value_348))
                                                                with _roots.heap.statement_context:
                                                                    value_350 = _Cell("inputKey")
                                                                    _stmt_stack[-1].append(value_350)
                                                                    value_351 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_351)
                                                                    value_352 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_350, value_351)
                                                                    _stmt_stack[-1].append(value_352)
                                                                    local_t2p_l1936_768769824c_352 = value_352
                                                                    _roots.scopes[-1].append(local_t2p_l1936_768769824c_352)
                                                                with _roots.heap.statement_context:
                                                                    value_354 = _Cell("keyConst")
                                                                    _stmt_stack[-1].append(value_354)
                                                                    value_355 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_355)
                                                                    value_356 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_354, value_355)
                                                                    _stmt_stack[-1].append(value_356)
                                                                    local_t2p_l1937_6f7a999de9_356 = value_356
                                                                    _roots.scopes[-1].append(local_t2p_l1937_6f7a999de9_356)
                                                                with _roots.heap.statement_context:
                                                                    value_358 = _Cell("outKey")
                                                                    _stmt_stack[-1].append(value_358)
                                                                    value_359 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_359)
                                                                    value_360 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_358, value_359)
                                                                    _stmt_stack[-1].append(value_360)
                                                                    local_t2p_l1938_52ba017917_360 = value_360
                                                                    _roots.scopes[-1].append(local_t2p_l1938_52ba017917_360)
                                                                with _roots.heap.statement_context:
                                                                    value_362 = _Cell("valueVar")
                                                                    _stmt_stack[-1].append(value_362)
                                                                    value_363 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_363)
                                                                    value_364 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_362, value_363)
                                                                    _stmt_stack[-1].append(value_364)
                                                                    local_t2p_l1939_9246affe1b_364 = value_364
                                                                    _roots.scopes[-1].append(local_t2p_l1939_9246affe1b_364)
                                                                with _roots.heap.statement_context:
                                                                    value_366 = _Cell("valOutput")
                                                                    _stmt_stack[-1].append(value_366)
                                                                    value_367 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_367)
                                                                    value_368 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_366, value_367)
                                                                    _stmt_stack[-1].append(value_368)
                                                                    local_t2p_l1940_2435d75da1_368 = value_368
                                                                    _roots.scopes[-1].append(local_t2p_l1940_2435d75da1_368)
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_370 = local_t2p_l1935_873eb7d470_348.get()
                                                                            _stmt_stack[-1].append(value_370)
                                                                            value_371 = _Cell(value_370)
                                                                            _stmt_stack[-1].append(value_371)
                                                                            value_372 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_371)
                                                                            value_373 = value_372
                                                                            value_374 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_373,))
                                                                            _stmt_stack[-1].append(value_374)
                                                                            value_375 = _Cell(value_374)
                                                                            _stmt_stack[-1].append(value_375)
                                                                            value_376 = "string"
                                                                            value_377 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_376,))
                                                                            _stmt_stack[-1].append(value_377)
                                                                            value_378 = _Cell(value_377)
                                                                            _stmt_stack[-1].append(value_378)
                                                                            value_379 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_375, value_378)
                                                                            value_380 = value_379
                                                                            value_381 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_380,))
                                                                            _stmt_stack[-1].append(value_381)
                                                                            local_t2p_l1941_e81d1b1fb1_381 = _roots.bind(_Cell(value_381))
                                                                        with _roots.heap.statement_context:
                                                                            while True:
                                                                                try:
                                                                                    value_383 = True
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                if not value_383:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_384 = local_t2p_l1941_e81d1b1fb1_381.get()
                                                                                        _stmt_stack[-1].append(value_384)
                                                                                        value_385 = _Cell(value_384)
                                                                                        _stmt_stack[-1].append(value_385)
                                                                                        value_386 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_385)
                                                                                        value_387 = not (value_386)
                                                                                        if value_387:
                                                                                            def value_388():
                                                                                                nonlocal local_t2p_l1934_a5aa7af499_336
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_389 = local_t2p_l1935_873eb7d470_348.get()
                                                                                                    _stmt_stack[-1].append(value_389)
                                                                                                    value_390 = _Cell(value_389)
                                                                                                    _stmt_stack[-1].append(value_390)
                                                                                                    value_391 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_390)
                                                                                                    value_392 = value_391
                                                                                                    value_393 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_392,))
                                                                                                    _stmt_stack[-1].append(value_393)
                                                                                                    value_394 = _Cell(value_393)
                                                                                                    _stmt_stack[-1].append(value_394)
                                                                                                    value_395 = "number"
                                                                                                    value_396 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_395,))
                                                                                                    _stmt_stack[-1].append(value_396)
                                                                                                    value_397 = _Cell(value_396)
                                                                                                    _stmt_stack[-1].append(value_397)
                                                                                                    value_398 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_394, value_397)
                                                                                                    value_399 = value_398
                                                                                                    value_400 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_399,))
                                                                                                    _stmt_stack[-1].append(value_400)
                                                                                                    local_t2p_l1941_e81d1b1fb1_381.value = value_400
                                                                                            value_388()
                                                                                        else:
                                                                                            def value_401():
                                                                                                nonlocal local_t2p_l1934_a5aa7af499_336
                                                                                                with _roots.heap.statement_context:
                                                                                                    raise _Break()
                                                                                            value_401()
                                                                                    with _roots.heap.statement_context:
                                                                                        value_402 = local_t2p_l1941_e81d1b1fb1_381.get()
                                                                                        _stmt_stack[-1].append(value_402)
                                                                                        value_403 = _Cell(value_402)
                                                                                        _stmt_stack[-1].append(value_403)
                                                                                        value_404 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_403)
                                                                                        value_405 = not (value_404)
                                                                                        if value_405:
                                                                                            def value_406():
                                                                                                nonlocal local_t2p_l1934_a5aa7af499_336
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_407 = local_t2p_l1935_873eb7d470_348.get()
                                                                                                    _stmt_stack[-1].append(value_407)
                                                                                                    value_408 = _Cell(value_407)
                                                                                                    _stmt_stack[-1].append(value_408)
                                                                                                    value_409 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_408)
                                                                                                    value_410 = value_409
                                                                                                    value_411 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_410,))
                                                                                                    _stmt_stack[-1].append(value_411)
                                                                                                    value_412 = _Cell(value_411)
                                                                                                    _stmt_stack[-1].append(value_412)
                                                                                                    value_413 = "symbol"
                                                                                                    value_414 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_413,))
                                                                                                    _stmt_stack[-1].append(value_414)
                                                                                                    value_415 = _Cell(value_414)
                                                                                                    _stmt_stack[-1].append(value_415)
                                                                                                    value_416 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_412, value_415)
                                                                                                    value_417 = value_416
                                                                                                    value_418 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_417,))
                                                                                                    _stmt_stack[-1].append(value_418)
                                                                                                    local_t2p_l1941_e81d1b1fb1_381.value = value_418
                                                                                            value_406()
                                                                                        else:
                                                                                            def value_419():
                                                                                                nonlocal local_t2p_l1934_a5aa7af499_336
                                                                                                with _roots.heap.statement_context:
                                                                                                    raise _Break()
                                                                                            value_419()
                                                                                    with _roots.heap.statement_context:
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
                                                                        value_420 = local_t2p_l1941_e81d1b1fb1_381.get()
                                                                        _stmt_stack[-1].append(value_420)
                                                                        value_421 = value_420
                                                                    value_422 = _Cell(value_421)
                                                                    _stmt_stack[-1].append(value_422)
                                                                    value_423 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_422)
                                                                    value_424 = not (value_423)
                                                                    value_425 = value_424
                                                                    value_426 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_425,))
                                                                    _stmt_stack[-1].append(value_426)
                                                                    value_427 = _Cell(value_426)
                                                                    _stmt_stack[-1].append(value_427)
                                                                    value_428 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_427)
                                                                    if value_428:
                                                                        with _roots.heap.statement_context:
                                                                            value_429 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb.get()
                                                                            _stmt_stack[-1].append(value_429)
                                                                            value_430 = _Cell(value_429)
                                                                            _stmt_stack[-1].append(value_430)
                                                                            value_431 = _Cell("ZodCompileUnsupportedError")
                                                                            _stmt_stack[-1].append(value_431)
                                                                            value_432 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_430, value_431)
                                                                            _stmt_stack[-1].append(value_432)
                                                                            value_433 = _Cell(value_432)
                                                                            _stmt_stack[-1].append(value_433)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_434 = "record key value "
                                                                                    value_435 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_434,))
                                                                                    _stmt_stack[-1].append(value_435)
                                                                                    value_436 = _Cell(value_435)
                                                                                    _stmt_stack[-1].append(value_436)
                                                                                    value_437 = _Cell("String")
                                                                                    _stmt_stack[-1].append(value_437)
                                                                                    value_438 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_438)
                                                                                    value_439 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_437, value_438)
                                                                                    _stmt_stack[-1].append(value_439)
                                                                                    value_440 = _Cell(value_439)
                                                                                    _stmt_stack[-1].append(value_440)
                                                                                    value_441 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                    _stmt_stack[-1].append(value_441)
                                                                                    value_442 = _Cell(value_441)
                                                                                    _stmt_stack[-1].append(value_442)
                                                                                    with _roots.heap.scope_context:
                                                                                        try:
                                                                                            value_443 = local_t2p_l1935_873eb7d470_348.get()
                                                                                            value_444 = _Cell(value_443)
                                                                                            value_445 = _Vector([value_444], 1)
                                                                                            local_t2p_l1942_30afcc0432_445 = _roots.bind(_Cell(value_445))
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                        value_447 = _roots.keep(local_t2p_l1942_30afcc0432_445)
                                                                                        value_448 = value_447
                                                                                    value_449 = _Cell(value_448)
                                                                                    _stmt_stack[-1].append(value_449)
                                                                                    value_450 = _Cell("String")
                                                                                    _stmt_stack[-1].append(value_450)
                                                                                    value_451 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_451)
                                                                                    value_452 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_440, value_442, value_449, value_450, value_451)
                                                                                    _stmt_stack[-1].append(value_452)
                                                                                    value_453 = _Cell(value_452)
                                                                                    _stmt_stack[-1].append(value_453)
                                                                                    value_454 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_453)
                                                                                    _stmt_stack[-1].append(value_454)
                                                                                    value_455 = _Cell(value_454)
                                                                                    _stmt_stack[-1].append(value_455)
                                                                                    value_456 = ""
                                                                                    value_457 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_456,))
                                                                                    _stmt_stack[-1].append(value_457)
                                                                                    value_458 = _Cell(value_457)
                                                                                    _stmt_stack[-1].append(value_458)
                                                                                    value_459 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_455, value_458)
                                                                                    _stmt_stack[-1].append(value_459)
                                                                                    value_460 = _Cell(value_459)
                                                                                    _stmt_stack[-1].append(value_460)
                                                                                    value_461 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_436, value_460)
                                                                                    _stmt_stack[-1].append(value_461)
                                                                                    value_462 = _Cell(value_461)
                                                                                    _stmt_stack[-1].append(value_462)
                                                                                    value_463 = _roots.keep(_Vector([value_462], 1))
                                                                                    local_t2p_l1943_6e28042bce_463 = _roots.bind(_Cell(value_463))
                                                                                value_465 = _roots.keep(local_t2p_l1943_6e28042bce_463)
                                                                                value_466 = value_465
                                                                            value_467 = _Cell(value_466)
                                                                            _stmt_stack[-1].append(value_467)
                                                                            value_468 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_433, value_467)
                                                                            _stmt_stack[-1].append(value_468)
                                                                            raise _Thrown("_exception_e18b50ad06c684", value_468, True)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_469 = local_t2p_l1936_768769824c_352
                                                                    value_470 = _Cell(value_469)
                                                                    _stmt_stack[-1].append(value_470)
                                                                    value_471 = local_t2p_l1935_873eb7d470_348.get()
                                                                    _stmt_stack[-1].append(value_471)
                                                                    value_472 = _Cell(value_471)
                                                                    _stmt_stack[-1].append(value_472)
                                                                    value_473 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_472)
                                                                    value_474 = value_473
                                                                    value_475 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_474,))
                                                                    _stmt_stack[-1].append(value_475)
                                                                    value_476 = _Cell(value_475)
                                                                    _stmt_stack[-1].append(value_476)
                                                                    value_477 = "number"
                                                                    value_478 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_477,))
                                                                    _stmt_stack[-1].append(value_478)
                                                                    value_479 = _Cell(value_478)
                                                                    _stmt_stack[-1].append(value_479)
                                                                    value_480 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_476, value_479)
                                                                    value_481 = value_480
                                                                    value_482 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_481,))
                                                                    _stmt_stack[-1].append(value_482)
                                                                    value_483 = _Cell(value_482)
                                                                    _stmt_stack[-1].append(value_483)
                                                                    value_484 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_483)
                                                                    if value_484:
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_486 = local_t2p_l1935_873eb7d470_348.get()
                                                                                local_t2p_l1944_e286f8afbd_486 = value_486
                                                                                _roots.scopes[-1].append(local_t2p_l1944_e286f8afbd_486)
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            with _roots.heap.statement_context:
                                                                                value_488 = local_t2p_l1944_e286f8afbd_486
                                                                                value_489 = _Cell(value_488)
                                                                                _stmt_stack[-1].append(value_489)
                                                                                value_490 = "toString"
                                                                                value_491 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_490,))
                                                                                _stmt_stack[-1].append(value_491)
                                                                                value_492 = _Cell(value_491)
                                                                                _stmt_stack[-1].append(value_492)
                                                                                value_493 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_489, value_492)
                                                                                _stmt_stack[-1].append(value_493)
                                                                                local_t2p_l1945_c177fcdab3_493 = value_493
                                                                                _roots.scopes[-1].append(local_t2p_l1945_c177fcdab3_493)
                                                                            with _roots.heap.statement_context:
                                                                                value_495 = local_t2p_l1944_e286f8afbd_486
                                                                                value_496 = _Cell(value_495)
                                                                                _stmt_stack[-1].append(value_496)
                                                                                value_497 = local_t2p_l1945_c177fcdab3_493
                                                                                value_498 = _Cell(value_497)
                                                                                _stmt_stack[-1].append(value_498)
                                                                                value_499 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_496, value_498)
                                                                                _stmt_stack[-1].append(value_499)
                                                                                local_t2p_l1946_3867da3718_499 = value_499
                                                                                _roots.scopes[-1].append(local_t2p_l1946_3867da3718_499)
                                                                            value_501 = local_t2p_l1946_3867da3718_499
                                                                            value_502 = _Cell(value_501)
                                                                            _stmt_stack[-1].append(value_502)
                                                                            value_503 = local_t2p_l1944_e286f8afbd_486
                                                                            value_504 = _Cell(value_503)
                                                                            _stmt_stack[-1].append(value_504)
                                                                            value_505 = local_t2p_l1945_c177fcdab3_493
                                                                            value_506 = _Cell(value_505)
                                                                            _stmt_stack[-1].append(value_506)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_507 = _Vector([], 0)
                                                                                    local_t2p_l1947_7d23d56ec0_507 = _roots.bind(_Cell(value_507))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_509 = _roots.keep(local_t2p_l1947_7d23d56ec0_507)
                                                                                value_510 = value_509
                                                                            value_511 = _Cell(value_510)
                                                                            _stmt_stack[-1].append(value_511)
                                                                            value_512 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_502, value_504, value_506, value_511)
                                                                            _stmt_stack[-1].append(value_512)
                                                                            value_513 = value_512
                                                                        value_485 = value_513
                                                                    else:
                                                                        value_514 = local_t2p_l1935_873eb7d470_348.get()
                                                                        _stmt_stack[-1].append(value_514)
                                                                        value_485 = value_514
                                                                    value_515 = _Cell(value_485)
                                                                    _stmt_stack[-1].append(value_515)
                                                                    value_516 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_470, value_515)
                                                                with _roots.heap.statement_context:
                                                                    value_517 = local_t2p_l1936_768769824c_352
                                                                    value_518 = _Cell(value_517)
                                                                    _stmt_stack[-1].append(value_518)
                                                                    value_519 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_518)
                                                                    _stmt_stack[-1].append(value_519)
                                                                    value_520 = _Cell(value_519)
                                                                    _stmt_stack[-1].append(value_520)
                                                                    value_521 = "__proto__"
                                                                    value_522 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_521,))
                                                                    _stmt_stack[-1].append(value_522)
                                                                    value_523 = _Cell(value_522)
                                                                    _stmt_stack[-1].append(value_523)
                                                                    value_524 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_520, value_523)
                                                                    value_525 = value_524
                                                                    value_526 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_525,))
                                                                    _stmt_stack[-1].append(value_526)
                                                                    value_527 = _Cell(value_526)
                                                                    _stmt_stack[-1].append(value_527)
                                                                    value_528 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_527)
                                                                    if value_528:
                                                                        with _roots.heap.statement_context:
                                                                            value_529 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb.get()
                                                                            _stmt_stack[-1].append(value_529)
                                                                            value_530 = _Cell(value_529)
                                                                            _stmt_stack[-1].append(value_530)
                                                                            value_531 = _Cell("ZodCompileUnsupportedError")
                                                                            _stmt_stack[-1].append(value_531)
                                                                            value_532 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_530, value_531)
                                                                            _stmt_stack[-1].append(value_532)
                                                                            value_533 = _Cell(value_532)
                                                                            _stmt_stack[-1].append(value_533)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_534 = "record key \"__proto__\""
                                                                                    value_535 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_534,))
                                                                                    value_536 = _Cell(value_535)
                                                                                    value_537 = _Vector([value_536], 1)
                                                                                    local_t2p_l1948_3a6e1f72a0_537 = _roots.bind(_Cell(value_537))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_539 = _roots.keep(local_t2p_l1948_3a6e1f72a0_537)
                                                                                value_540 = value_539
                                                                            value_541 = _Cell(value_540)
                                                                            _stmt_stack[-1].append(value_541)
                                                                            value_542 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_533, value_541)
                                                                            _stmt_stack[-1].append(value_542)
                                                                            raise _Thrown("_exception_e18b50ad06c684", value_542, True)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_543 = local_t2p_l1930_d101fcf8e2_311.get()
                                                                            _stmt_stack[-1].append(value_543)
                                                                            value_544 = _Cell(value_543)
                                                                            _stmt_stack[-1].append(value_544)
                                                                            value_545 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_544)
                                                                            _stmt_stack[-1].append(value_545)
                                                                            local_t2p_l1949_63bca7a4ee_545 = value_545
                                                                            _roots.scopes[-1].append(local_t2p_l1949_63bca7a4ee_545)
                                                                        with _roots.heap.statement_context:
                                                                            value_547 = local_t2p_l1949_63bca7a4ee_545
                                                                            value_548 = _Cell(value_547)
                                                                            _stmt_stack[-1].append(value_548)
                                                                            value_549 = "push"
                                                                            value_550 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_549,))
                                                                            _stmt_stack[-1].append(value_550)
                                                                            value_551 = _Cell(value_550)
                                                                            _stmt_stack[-1].append(value_551)
                                                                            value_552 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_548, value_551)
                                                                            _stmt_stack[-1].append(value_552)
                                                                            local_t2p_l1950_d33c759ad1_552 = value_552
                                                                            _roots.scopes[-1].append(local_t2p_l1950_d33c759ad1_552)
                                                                        with _roots.heap.statement_context:
                                                                            value_554 = local_t2p_l1949_63bca7a4ee_545
                                                                            value_555 = _Cell(value_554)
                                                                            _stmt_stack[-1].append(value_555)
                                                                            value_556 = local_t2p_l1950_d33c759ad1_552
                                                                            value_557 = _Cell(value_556)
                                                                            _stmt_stack[-1].append(value_557)
                                                                            value_558 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_555, value_557)
                                                                            _stmt_stack[-1].append(value_558)
                                                                            local_t2p_l1951_7cd0ef6037_558 = value_558
                                                                            _roots.scopes[-1].append(local_t2p_l1951_7cd0ef6037_558)
                                                                        value_560 = local_t2p_l1951_7cd0ef6037_558
                                                                        value_561 = _Cell(value_560)
                                                                        _stmt_stack[-1].append(value_561)
                                                                        value_562 = local_t2p_l1949_63bca7a4ee_545
                                                                        value_563 = _Cell(value_562)
                                                                        _stmt_stack[-1].append(value_563)
                                                                        value_564 = local_t2p_l1950_d33c759ad1_552
                                                                        value_565 = _Cell(value_564)
                                                                        _stmt_stack[-1].append(value_565)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_566 = local_t2p_l1936_768769824c_352
                                                                                value_567 = _Cell(value_566)
                                                                                _stmt_stack[-1].append(value_567)
                                                                                value_568 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_567)
                                                                                _stmt_stack[-1].append(value_568)
                                                                                value_569 = _Cell(value_568)
                                                                                _stmt_stack[-1].append(value_569)
                                                                                value_570 = _roots.keep(_Vector([value_569], 1))
                                                                                local_t2p_l1952_f207d3ada9_570 = _roots.bind(_Cell(value_570))
                                                                            value_572 = _roots.keep(local_t2p_l1952_f207d3ada9_570)
                                                                            value_573 = value_572
                                                                        value_574 = _Cell(value_573)
                                                                        _stmt_stack[-1].append(value_574)
                                                                        value_575 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_561, value_563, value_565, value_574)
                                                                        _stmt_stack[-1].append(value_575)
                                                                        value_576 = value_575
                                                                with _roots.heap.statement_context:
                                                                    value_577 = local_t2p_l1937_6f7a999de9_356
                                                                    value_578 = _Cell(value_577)
                                                                    _stmt_stack[-1].append(value_578)
                                                                    value_579 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185")
                                                                    _stmt_stack[-1].append(value_579)
                                                                    value_580 = _Cell("addConstant")
                                                                    _stmt_stack[-1].append(value_580)
                                                                    value_581 = _Cell(2.0)
                                                                    _stmt_stack[-1].append(value_581)
                                                                    value_582 = _Cell("function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}")
                                                                    _stmt_stack[-1].append(value_582)
                                                                    value_583 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_583)
                                                                    value_584 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_584)
                                                                    def value_585():
                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                            return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                        def clone():
                                                                            return value_585()
                                                                        return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
                                                                    value_586 = _roots.keep(value_585())
                                                                    value_587 = _Cell(value_586)
                                                                    _stmt_stack[-1].append(value_587)
                                                                    value_588 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_579, value_580, value_581, value_582, value_583, value_584, value_587)
                                                                    _stmt_stack[-1].append(value_588)
                                                                    value_589 = _Cell(value_588)
                                                                    _stmt_stack[-1].append(value_589)
                                                                    value_590 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_590)
                                                                    value_591 = _Cell(value_590)
                                                                    _stmt_stack[-1].append(value_591)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_592 = local_t2p_l1906_a90da381cf_4.get()
                                                                            value_593 = _Cell(value_592)
                                                                            value_594 = local_t2p_l1935_873eb7d470_348.get()
                                                                            value_595 = _Cell(value_594)
                                                                            value_596 = _Vector([value_593, value_595], 2)
                                                                            local_t2p_l1953_75368baa4c_596 = _roots.bind(_Cell(value_596))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_598 = _roots.keep(local_t2p_l1953_75368baa4c_596)
                                                                        value_599 = value_598
                                                                    value_600 = _Cell(value_599)
                                                                    _stmt_stack[-1].append(value_600)
                                                                    value_601 = _Cell("addConstant")
                                                                    _stmt_stack[-1].append(value_601)
                                                                    value_602 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_602)
                                                                    value_603 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_589, value_591, value_600, value_601, value_602)
                                                                    _stmt_stack[-1].append(value_603)
                                                                    value_604 = _Cell(value_603)
                                                                    _stmt_stack[-1].append(value_604)
                                                                    value_605 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_578, value_604)
                                                                with _roots.heap.statement_context:
                                                                    value_606 = local_t2p_l1938_52ba017917_360
                                                                    value_607 = _Cell(value_606)
                                                                    _stmt_stack[-1].append(value_607)
                                                                    value_608 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:34243")
                                                                    _stmt_stack[-1].append(value_608)
                                                                    value_609 = _Cell("generateCheck")
                                                                    _stmt_stack[-1].append(value_609)
                                                                    value_610 = _Cell(4.0)
                                                                    _stmt_stack[-1].append(value_610)
                                                                    value_611 = _Cell("function generateCheck(doc, ctx, schema, accessor, needsValue = true) {\n    const def = schema._zod.def;\n    const type = def.type;\n    // A coercing schema would compile to the bare type test and reject what it should convert; inside a union that reads as a rejected branch, so refuse at codegen.\n    if (def.coerce) {\n        throw new ZodCompileUnsupportedError(`coercion (z.coerce.${type}())`);\n    }\n    // A node builds its output when its caller reads one, or when it carries checks of its own, since a check reads what was built. One polarity for the whole walk: this is what the node does, and it is what its children are told they need.\n    const buildsValue = needsValue || !!def.checks?.length;\n    let typeAccessor;\n    switch (type) {\n        case \"string\":\n            typeAccessor = generateStringCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"number\":\n            typeAccessor = generateNumberCheck(doc, schema, accessor);\n            break;\n        case \"boolean\":\n            typeAccessor = generateBooleanCheck(doc, accessor);\n            break;\n        case \"bigint\":\n            typeAccessor = generateBigIntCheck(doc, schema, accessor);\n            break;\n        case \"symbol\":\n            typeAccessor = generateSymbolCheck(doc, accessor);\n            break;\n        case \"undefined\":\n            typeAccessor = generateUndefinedCheck(doc, accessor);\n            break;\n        case \"null\":\n            typeAccessor = generateNullCheck(doc, accessor);\n            break;\n        case \"any\":\n        case \"unknown\":\n            // No check needed - pass through\n            typeAccessor = accessor;\n            break;\n        case \"never\":\n            doc.write(\"return INVALID;\");\n            typeAccessor = accessor;\n            break;\n        case \"void\":\n            typeAccessor = generateVoidCheck(doc, accessor);\n            break;\n        case \"nan\":\n            typeAccessor = generateNaNCheck(doc, accessor);\n            break;\n        case \"date\":\n            typeAccessor = generateDateCheck(doc, accessor);\n            break;\n        case \"object\":\n            typeAccessor = generateObjectCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"optional\":\n            typeAccessor = generateOptionalCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"nullable\":\n            typeAccessor = generateNullableCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"array\":\n            typeAccessor = generateArrayCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"literal\":\n            typeAccessor = generateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"enum\":\n            typeAccessor = generateEnumCheck(doc, ctx, schema, accessor);\n            break;\n        case \"readonly\": {\n            const innerOut = generateWrapperCheck(doc, ctx, schema, accessor);\n            // Runtime freezes the parsed value (schemas.ts handleReadonlyResult).\n            const frozenVar = newVar(ctx);\n            doc.write(`const ${frozenVar} = Object.freeze(${innerOut});`);\n            typeAccessor = frozenVar;\n            break;\n        }\n        case \"success\":\n            // Runtime output is `issues.length === 0`. The fast path only reaches\n            // here when the inner check passed (failure returns INVALID and the\n            // runtime fallback reproduces the inner issues), so the output is\n            // always `true`.\n            generateWrapperCheck(doc, ctx, schema, accessor);\n            typeAccessor = \"true\";\n            break;\n        case \"default\":\n        case \"prefault\":\n            typeAccessor = generateDefaultCheck(doc, ctx, schema, accessor);\n            break;\n        case \"nonoptional\":\n            typeAccessor = generateNonOptionalCheck(doc, ctx, schema, accessor);\n            break;\n        case \"tuple\":\n            typeAccessor = generateTupleCheck(doc, ctx, schema, accessor);\n            break;\n        case \"union\":\n            typeAccessor = generateUnionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"intersection\":\n            typeAccessor = generateIntersectionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"record\":\n            typeAccessor = generateRecordCheck(doc, ctx, schema, accessor);\n            break;\n        case \"map\":\n            typeAccessor = generateMapCheck(doc, ctx, schema, accessor);\n            break;\n        case \"set\":\n            typeAccessor = generateSetCheck(doc, ctx, schema, accessor);\n            break;\n        case \"file\":\n            typeAccessor = generateFileCheck(doc, accessor);\n            break;\n        case \"template_literal\":\n            typeAccessor = generateTemplateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"lazy\":\n            typeAccessor = generateLazyCheck(doc, ctx, schema, accessor);\n            break;\n        case \"pipe\":\n            typeAccessor = generatePipeCheck(doc, ctx, schema, accessor);\n            break;\n        case \"custom\":\n            typeAccessor = generateCustomCheck(doc, ctx, schema, accessor);\n            break;\n        case \"transform\":\n            typeAccessor = generateTransformCheck(doc, ctx, schema, accessor);\n            break;\n        case \"catch\":\n            typeAccessor = generateCatchCheck(doc, ctx, schema, accessor);\n            break;\n        default: {\n            void type;\n            throw new ZodCompileUnsupportedError(`schema type ${type}`);\n        }\n    }\n    // a node that built nothing has no checks to run: not building requires an empty check list\n    if (typeAccessor === null)\n        return null;\n    // Generate checks after the type-specific validation (may transform value)\n    return generateChecks(doc, ctx, schema, typeAccessor);\n}")
                                                                    _stmt_stack[-1].append(value_611)
                                                                    value_612 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_612)
                                                                    value_613 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_613)
                                                                    def value_614():
                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                            return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                        def clone():
                                                                            return value_614()
                                                                        return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d), (state, ))
                                                                    value_615 = _roots.keep(value_614())
                                                                    value_616 = _Cell(value_615)
                                                                    _stmt_stack[-1].append(value_616)
                                                                    value_617 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_608, value_609, value_610, value_611, value_612, value_613, value_616)
                                                                    _stmt_stack[-1].append(value_617)
                                                                    value_618 = _Cell(value_617)
                                                                    _stmt_stack[-1].append(value_618)
                                                                    value_619 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_619)
                                                                    value_620 = _Cell(value_619)
                                                                    _stmt_stack[-1].append(value_620)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_621 = local_t2p_l1905_5545156cf8_3.get()
                                                                            _stmt_stack[-1].append(value_621)
                                                                            value_622 = _Cell(value_621)
                                                                            _stmt_stack[-1].append(value_622)
                                                                            value_623 = local_t2p_l1906_a90da381cf_4.get()
                                                                            _stmt_stack[-1].append(value_623)
                                                                            value_624 = _Cell(value_623)
                                                                            _stmt_stack[-1].append(value_624)
                                                                            value_625 = local_t2p_l1909_ee6cc7fb0c_10.get()
                                                                            _stmt_stack[-1].append(value_625)
                                                                            value_626 = _Cell(value_625)
                                                                            _stmt_stack[-1].append(value_626)
                                                                            value_627 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_626)
                                                                            _stmt_stack[-1].append(value_627)
                                                                            value_628 = _Cell(value_627)
                                                                            _stmt_stack[-1].append(value_628)
                                                                            value_629 = _Cell("keyType")
                                                                            _stmt_stack[-1].append(value_629)
                                                                            value_630 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_628, value_629)
                                                                            _stmt_stack[-1].append(value_630)
                                                                            value_631 = _Cell(value_630)
                                                                            _stmt_stack[-1].append(value_631)
                                                                            value_632 = local_t2p_l1937_6f7a999de9_356
                                                                            value_633 = _Cell(value_632)
                                                                            _stmt_stack[-1].append(value_633)
                                                                            value_634 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_633)
                                                                            _stmt_stack[-1].append(value_634)
                                                                            value_635 = _Cell(value_634)
                                                                            _stmt_stack[-1].append(value_635)
                                                                            value_636 = _roots.keep(_Vector([value_622, value_624, value_631, value_635], 4))
                                                                            local_t2p_l1954_9e156839e7_636 = _roots.bind(_Cell(value_636))
                                                                        value_638 = _roots.keep(local_t2p_l1954_9e156839e7_636)
                                                                        value_639 = value_638
                                                                    value_640 = _Cell(value_639)
                                                                    _stmt_stack[-1].append(value_640)
                                                                    value_641 = _Cell("generateCheck")
                                                                    _stmt_stack[-1].append(value_641)
                                                                    value_642 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_642)
                                                                    value_643 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_618, value_620, value_640, value_641, value_642)
                                                                    _stmt_stack[-1].append(value_643)
                                                                    value_644 = _Cell(value_643)
                                                                    _stmt_stack[-1].append(value_644)
                                                                    value_645 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_607, value_644)
                                                                with _roots.heap.statement_context:
                                                                    value_646 = local_t2p_l1939_9246affe1b_364
                                                                    value_647 = _Cell(value_646)
                                                                    _stmt_stack[-1].append(value_647)
                                                                    value_648 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                                                                    _stmt_stack[-1].append(value_648)
                                                                    value_649 = _Cell("newVar")
                                                                    _stmt_stack[-1].append(value_649)
                                                                    value_650 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_650)
                                                                    value_651 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                                                                    _stmt_stack[-1].append(value_651)
                                                                    value_652 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_652)
                                                                    value_653 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_653)
                                                                    def value_654():
                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                            return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                        def clone():
                                                                            return value_654()
                                                                        return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                                                                    value_655 = _roots.keep(value_654())
                                                                    value_656 = _Cell(value_655)
                                                                    _stmt_stack[-1].append(value_656)
                                                                    value_657 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_648, value_649, value_650, value_651, value_652, value_653, value_656)
                                                                    _stmt_stack[-1].append(value_657)
                                                                    value_658 = _Cell(value_657)
                                                                    _stmt_stack[-1].append(value_658)
                                                                    value_659 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_659)
                                                                    value_660 = _Cell(value_659)
                                                                    _stmt_stack[-1].append(value_660)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_661 = local_t2p_l1906_a90da381cf_4.get()
                                                                            value_662 = _Cell(value_661)
                                                                            value_663 = _Vector([value_662], 1)
                                                                            local_t2p_l1955_a305959a88_663 = _roots.bind(_Cell(value_663))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_665 = _roots.keep(local_t2p_l1955_a305959a88_663)
                                                                        value_666 = value_665
                                                                    value_667 = _Cell(value_666)
                                                                    _stmt_stack[-1].append(value_667)
                                                                    value_668 = _Cell("newVar")
                                                                    _stmt_stack[-1].append(value_668)
                                                                    value_669 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_669)
                                                                    value_670 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_658, value_660, value_667, value_668, value_669)
                                                                    _stmt_stack[-1].append(value_670)
                                                                    value_671 = _Cell(value_670)
                                                                    _stmt_stack[-1].append(value_671)
                                                                    value_672 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_647, value_671)
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_673 = local_t2p_l1905_5545156cf8_3.get()
                                                                            local_t2p_l1956_42b7cc1990_673 = value_673
                                                                            _roots.scopes[-1].append(local_t2p_l1956_42b7cc1990_673)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_675 = local_t2p_l1956_42b7cc1990_673
                                                                            value_676 = _Cell(value_675)
                                                                            _stmt_stack[-1].append(value_676)
                                                                            value_677 = "write"
                                                                            value_678 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_677,))
                                                                            _stmt_stack[-1].append(value_678)
                                                                            value_679 = _Cell(value_678)
                                                                            _stmt_stack[-1].append(value_679)
                                                                            value_680 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_676, value_679)
                                                                            _stmt_stack[-1].append(value_680)
                                                                            local_t2p_l1957_1d4b5b89c9_680 = value_680
                                                                            _roots.scopes[-1].append(local_t2p_l1957_1d4b5b89c9_680)
                                                                        with _roots.heap.statement_context:
                                                                            value_682 = local_t2p_l1956_42b7cc1990_673
                                                                            value_683 = _Cell(value_682)
                                                                            _stmt_stack[-1].append(value_683)
                                                                            value_684 = local_t2p_l1957_1d4b5b89c9_680
                                                                            value_685 = _Cell(value_684)
                                                                            _stmt_stack[-1].append(value_685)
                                                                            value_686 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_683, value_685)
                                                                            _stmt_stack[-1].append(value_686)
                                                                            local_t2p_l1958_64a041347a_686 = value_686
                                                                            _roots.scopes[-1].append(local_t2p_l1958_64a041347a_686)
                                                                        value_688 = local_t2p_l1958_64a041347a_686
                                                                        value_689 = _Cell(value_688)
                                                                        _stmt_stack[-1].append(value_689)
                                                                        value_690 = local_t2p_l1956_42b7cc1990_673
                                                                        value_691 = _Cell(value_690)
                                                                        _stmt_stack[-1].append(value_691)
                                                                        value_692 = local_t2p_l1957_1d4b5b89c9_680
                                                                        value_693 = _Cell(value_692)
                                                                        _stmt_stack[-1].append(value_693)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_694 = "const "
                                                                                value_695 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_694,))
                                                                                _stmt_stack[-1].append(value_695)
                                                                                value_696 = _Cell(value_695)
                                                                                _stmt_stack[-1].append(value_696)
                                                                                value_697 = local_t2p_l1939_9246affe1b_364
                                                                                value_698 = _Cell(value_697)
                                                                                _stmt_stack[-1].append(value_698)
                                                                                value_699 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_698)
                                                                                _stmt_stack[-1].append(value_699)
                                                                                value_700 = _Cell(value_699)
                                                                                _stmt_stack[-1].append(value_700)
                                                                                value_701 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_700)
                                                                                _stmt_stack[-1].append(value_701)
                                                                                value_702 = _Cell(value_701)
                                                                                _stmt_stack[-1].append(value_702)
                                                                                value_703 = " = "
                                                                                value_704 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_703,))
                                                                                _stmt_stack[-1].append(value_704)
                                                                                value_705 = _Cell(value_704)
                                                                                _stmt_stack[-1].append(value_705)
                                                                                value_706 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_702, value_705)
                                                                                _stmt_stack[-1].append(value_706)
                                                                                value_707 = _Cell(value_706)
                                                                                _stmt_stack[-1].append(value_707)
                                                                                value_708 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_696, value_707)
                                                                                _stmt_stack[-1].append(value_708)
                                                                                value_709 = _Cell(value_708)
                                                                                _stmt_stack[-1].append(value_709)
                                                                                value_710 = local_t2p_l1908_5cafaa0419_6.get()
                                                                                _stmt_stack[-1].append(value_710)
                                                                                value_711 = _Cell(value_710)
                                                                                _stmt_stack[-1].append(value_711)
                                                                                value_712 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_711)
                                                                                _stmt_stack[-1].append(value_712)
                                                                                value_713 = _Cell(value_712)
                                                                                _stmt_stack[-1].append(value_713)
                                                                                value_714 = "["
                                                                                value_715 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_714,))
                                                                                _stmt_stack[-1].append(value_715)
                                                                                value_716 = _Cell(value_715)
                                                                                _stmt_stack[-1].append(value_716)
                                                                                value_717 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_713, value_716)
                                                                                _stmt_stack[-1].append(value_717)
                                                                                value_718 = _Cell(value_717)
                                                                                _stmt_stack[-1].append(value_718)
                                                                                value_719 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:81922")
                                                                                _stmt_stack[-1].append(value_719)
                                                                                value_720 = _Cell("literalPropertyKey")
                                                                                _stmt_stack[-1].append(value_720)
                                                                                value_721 = _Cell(2.0)
                                                                                _stmt_stack[-1].append(value_721)
                                                                                value_722 = _Cell("function literalPropertyKey(ctx, key) {\n    if (typeof key === \"string\")\n        return util.esc(key);\n    return addConstant(ctx, key);\n}")
                                                                                _stmt_stack[-1].append(value_722)
                                                                                value_723 = _Cell(True)
                                                                                _stmt_stack[-1].append(value_723)
                                                                                value_724 = _Cell(True)
                                                                                _stmt_stack[-1].append(value_724)
                                                                                def value_725():
                                                                                    def invoke(argument0, argument1, argument2, argument3):
                                                                                        return unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_64f3eeea37(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                                    def clone():
                                                                                        return value_725()
                                                                                    return _Function(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_64f3eeea37, invoke, clone, state._function_code(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_64f3eeea37), (state, ))
                                                                                value_726 = _roots.keep(value_725())
                                                                                value_727 = _Cell(value_726)
                                                                                _stmt_stack[-1].append(value_727)
                                                                                value_728 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_719, value_720, value_721, value_722, value_723, value_724, value_727)
                                                                                _stmt_stack[-1].append(value_728)
                                                                                value_729 = _Cell(value_728)
                                                                                _stmt_stack[-1].append(value_729)
                                                                                value_730 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                _stmt_stack[-1].append(value_730)
                                                                                value_731 = _Cell(value_730)
                                                                                _stmt_stack[-1].append(value_731)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_732 = local_t2p_l1906_a90da381cf_4.get()
                                                                                        _stmt_stack[-1].append(value_732)
                                                                                        value_733 = _Cell(value_732)
                                                                                        _stmt_stack[-1].append(value_733)
                                                                                        value_734 = local_t2p_l1936_768769824c_352
                                                                                        value_735 = _Cell(value_734)
                                                                                        _stmt_stack[-1].append(value_735)
                                                                                        value_736 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_735)
                                                                                        _stmt_stack[-1].append(value_736)
                                                                                        value_737 = _Cell(value_736)
                                                                                        _stmt_stack[-1].append(value_737)
                                                                                        value_738 = _roots.keep(_Vector([value_733, value_737], 2))
                                                                                        local_t2p_l1959_956617fd9c_738 = _roots.bind(_Cell(value_738))
                                                                                    value_740 = _roots.keep(local_t2p_l1959_956617fd9c_738)
                                                                                    value_741 = value_740
                                                                                value_742 = _Cell(value_741)
                                                                                _stmt_stack[-1].append(value_742)
                                                                                value_743 = _Cell("literalPropertyKey")
                                                                                _stmt_stack[-1].append(value_743)
                                                                                value_744 = _Cell(True)
                                                                                _stmt_stack[-1].append(value_744)
                                                                                value_745 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_729, value_731, value_742, value_743, value_744)
                                                                                _stmt_stack[-1].append(value_745)
                                                                                value_746 = _Cell(value_745)
                                                                                _stmt_stack[-1].append(value_746)
                                                                                value_747 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_746)
                                                                                _stmt_stack[-1].append(value_747)
                                                                                value_748 = _Cell(value_747)
                                                                                _stmt_stack[-1].append(value_748)
                                                                                value_749 = "];"
                                                                                value_750 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_749,))
                                                                                _stmt_stack[-1].append(value_750)
                                                                                value_751 = _Cell(value_750)
                                                                                _stmt_stack[-1].append(value_751)
                                                                                value_752 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_748, value_751)
                                                                                _stmt_stack[-1].append(value_752)
                                                                                value_753 = _Cell(value_752)
                                                                                _stmt_stack[-1].append(value_753)
                                                                                value_754 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_718, value_753)
                                                                                _stmt_stack[-1].append(value_754)
                                                                                value_755 = _Cell(value_754)
                                                                                _stmt_stack[-1].append(value_755)
                                                                                value_756 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_709, value_755)
                                                                                _stmt_stack[-1].append(value_756)
                                                                                value_757 = _Cell(value_756)
                                                                                _stmt_stack[-1].append(value_757)
                                                                                value_758 = _roots.keep(_Vector([value_757], 1))
                                                                                local_t2p_l1960_1baf76544d_758 = _roots.bind(_Cell(value_758))
                                                                            value_760 = _roots.keep(local_t2p_l1960_1baf76544d_758)
                                                                            value_761 = value_760
                                                                        value_762 = _Cell(value_761)
                                                                        _stmt_stack[-1].append(value_762)
                                                                        value_763 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_689, value_691, value_693, value_762)
                                                                        _stmt_stack[-1].append(value_763)
                                                                        value_764 = value_763
                                                                with _roots.heap.statement_context:
                                                                    value_765 = local_t2p_l1940_2435d75da1_368
                                                                    value_766 = _Cell(value_765)
                                                                    _stmt_stack[-1].append(value_766)
                                                                    value_767 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:11456")
                                                                    _stmt_stack[-1].append(value_767)
                                                                    value_768 = _Cell("compileChild")
                                                                    _stmt_stack[-1].append(value_768)
                                                                    value_769 = _Cell(4.0)
                                                                    _stmt_stack[-1].append(value_769)
                                                                    value_770 = _Cell("function compileChild(doc, ctx, schema, accessor, needsValue = true) {\n    const contentLen = doc.content.length;\n    const constantCount = ctx.constants.size;\n    const constantCounter = ctx.constantCounter;\n    const varCounter = ctx.varCounter;\n    try {\n        return generateCheck(doc, ctx, schema, accessor, needsValue);\n    }\n    catch (err) {\n        if (!(err instanceof ZodCompileUnsupportedError) || !err.islandable)\n            throw err;\n        doc.content.length = contentLen;\n        if (ctx.constants.size > constantCount) {\n            const trailing = Array.from(ctx.constants.keys()).slice(constantCount);\n            for (const k of trailing)\n                ctx.constants.delete(k);\n        }\n        ctx.constantCounter = constantCounter;\n        ctx.varCounter = varCounter;\n        return emitRuntimeIsland(doc, ctx, schema, accessor);\n    }\n}")
                                                                    _stmt_stack[-1].append(value_770)
                                                                    value_771 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_771)
                                                                    value_772 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_772)
                                                                    def value_773():
                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                            return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                        def clone():
                                                                            return value_773()
                                                                        return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396), (state, ))
                                                                    value_774 = _roots.keep(value_773())
                                                                    value_775 = _Cell(value_774)
                                                                    _stmt_stack[-1].append(value_775)
                                                                    value_776 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_767, value_768, value_769, value_770, value_771, value_772, value_775)
                                                                    _stmt_stack[-1].append(value_776)
                                                                    value_777 = _Cell(value_776)
                                                                    _stmt_stack[-1].append(value_777)
                                                                    value_778 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_778)
                                                                    value_779 = _Cell(value_778)
                                                                    _stmt_stack[-1].append(value_779)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_780 = local_t2p_l1905_5545156cf8_3.get()
                                                                            _stmt_stack[-1].append(value_780)
                                                                            value_781 = _Cell(value_780)
                                                                            _stmt_stack[-1].append(value_781)
                                                                            value_782 = local_t2p_l1906_a90da381cf_4.get()
                                                                            _stmt_stack[-1].append(value_782)
                                                                            value_783 = _Cell(value_782)
                                                                            _stmt_stack[-1].append(value_783)
                                                                            value_784 = local_t2p_l1909_ee6cc7fb0c_10.get()
                                                                            _stmt_stack[-1].append(value_784)
                                                                            value_785 = _Cell(value_784)
                                                                            _stmt_stack[-1].append(value_785)
                                                                            value_786 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_785)
                                                                            _stmt_stack[-1].append(value_786)
                                                                            value_787 = _Cell(value_786)
                                                                            _stmt_stack[-1].append(value_787)
                                                                            value_788 = _Cell("valueType")
                                                                            _stmt_stack[-1].append(value_788)
                                                                            value_789 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_787, value_788)
                                                                            _stmt_stack[-1].append(value_789)
                                                                            value_790 = _Cell(value_789)
                                                                            _stmt_stack[-1].append(value_790)
                                                                            value_791 = local_t2p_l1939_9246affe1b_364
                                                                            value_792 = _Cell(value_791)
                                                                            _stmt_stack[-1].append(value_792)
                                                                            value_793 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_792)
                                                                            _stmt_stack[-1].append(value_793)
                                                                            value_794 = _Cell(value_793)
                                                                            _stmt_stack[-1].append(value_794)
                                                                            value_795 = _roots.keep(_Vector([value_781, value_783, value_790, value_794], 4))
                                                                            local_t2p_l1961_2b72974e14_795 = _roots.bind(_Cell(value_795))
                                                                        value_797 = _roots.keep(local_t2p_l1961_2b72974e14_795)
                                                                        value_798 = value_797
                                                                    value_799 = _Cell(value_798)
                                                                    _stmt_stack[-1].append(value_799)
                                                                    value_800 = _Cell("compileChild")
                                                                    _stmt_stack[-1].append(value_800)
                                                                    value_801 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_801)
                                                                    value_802 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_777, value_779, value_799, value_800, value_801)
                                                                    _stmt_stack[-1].append(value_802)
                                                                    value_803 = _Cell(value_802)
                                                                    _stmt_stack[-1].append(value_803)
                                                                    value_804 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_766, value_803)
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_805 = local_t2p_l1905_5545156cf8_3.get()
                                                                            local_t2p_l1962_a090753d35_805 = value_805
                                                                            _roots.scopes[-1].append(local_t2p_l1962_a090753d35_805)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_807 = local_t2p_l1962_a090753d35_805
                                                                            value_808 = _Cell(value_807)
                                                                            _stmt_stack[-1].append(value_808)
                                                                            value_809 = "write"
                                                                            value_810 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_809,))
                                                                            _stmt_stack[-1].append(value_810)
                                                                            value_811 = _Cell(value_810)
                                                                            _stmt_stack[-1].append(value_811)
                                                                            value_812 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_808, value_811)
                                                                            _stmt_stack[-1].append(value_812)
                                                                            local_t2p_l1963_76f0b6ca26_812 = value_812
                                                                            _roots.scopes[-1].append(local_t2p_l1963_76f0b6ca26_812)
                                                                        with _roots.heap.statement_context:
                                                                            value_814 = local_t2p_l1962_a090753d35_805
                                                                            value_815 = _Cell(value_814)
                                                                            _stmt_stack[-1].append(value_815)
                                                                            value_816 = local_t2p_l1963_76f0b6ca26_812
                                                                            value_817 = _Cell(value_816)
                                                                            _stmt_stack[-1].append(value_817)
                                                                            value_818 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_815, value_817)
                                                                            _stmt_stack[-1].append(value_818)
                                                                            local_t2p_l1964_7d83f17a53_818 = value_818
                                                                            _roots.scopes[-1].append(local_t2p_l1964_7d83f17a53_818)
                                                                        value_820 = local_t2p_l1964_7d83f17a53_818
                                                                        value_821 = _Cell(value_820)
                                                                        _stmt_stack[-1].append(value_821)
                                                                        value_822 = local_t2p_l1962_a090753d35_805
                                                                        value_823 = _Cell(value_822)
                                                                        _stmt_stack[-1].append(value_823)
                                                                        value_824 = local_t2p_l1963_76f0b6ca26_812
                                                                        value_825 = _Cell(value_824)
                                                                        _stmt_stack[-1].append(value_825)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_826 = ""
                                                                                value_827 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_826,))
                                                                                _stmt_stack[-1].append(value_827)
                                                                                value_828 = _Cell(value_827)
                                                                                _stmt_stack[-1].append(value_828)
                                                                                value_829 = local_t2p_l1911_b649cd1f4c_18.get()
                                                                                _stmt_stack[-1].append(value_829)
                                                                                value_830 = _Cell(value_829)
                                                                                _stmt_stack[-1].append(value_830)
                                                                                value_831 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_830)
                                                                                _stmt_stack[-1].append(value_831)
                                                                                value_832 = _Cell(value_831)
                                                                                _stmt_stack[-1].append(value_832)
                                                                                value_833 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_832)
                                                                                _stmt_stack[-1].append(value_833)
                                                                                value_834 = _Cell(value_833)
                                                                                _stmt_stack[-1].append(value_834)
                                                                                value_835 = "["
                                                                                value_836 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_835,))
                                                                                _stmt_stack[-1].append(value_836)
                                                                                value_837 = _Cell(value_836)
                                                                                _stmt_stack[-1].append(value_837)
                                                                                value_838 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_834, value_837)
                                                                                _stmt_stack[-1].append(value_838)
                                                                                value_839 = _Cell(value_838)
                                                                                _stmt_stack[-1].append(value_839)
                                                                                value_840 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_828, value_839)
                                                                                _stmt_stack[-1].append(value_840)
                                                                                value_841 = _Cell(value_840)
                                                                                _stmt_stack[-1].append(value_841)
                                                                                value_842 = local_t2p_l1938_52ba017917_360
                                                                                value_843 = _Cell(value_842)
                                                                                _stmt_stack[-1].append(value_843)
                                                                                value_844 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_843)
                                                                                _stmt_stack[-1].append(value_844)
                                                                                value_845 = _Cell(value_844)
                                                                                _stmt_stack[-1].append(value_845)
                                                                                value_846 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_845)
                                                                                _stmt_stack[-1].append(value_846)
                                                                                value_847 = _Cell(value_846)
                                                                                _stmt_stack[-1].append(value_847)
                                                                                value_848 = "] = "
                                                                                value_849 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_848,))
                                                                                _stmt_stack[-1].append(value_849)
                                                                                value_850 = _Cell(value_849)
                                                                                _stmt_stack[-1].append(value_850)
                                                                                value_851 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_847, value_850)
                                                                                _stmt_stack[-1].append(value_851)
                                                                                value_852 = _Cell(value_851)
                                                                                _stmt_stack[-1].append(value_852)
                                                                                value_853 = local_t2p_l1940_2435d75da1_368
                                                                                value_854 = _Cell(value_853)
                                                                                _stmt_stack[-1].append(value_854)
                                                                                value_855 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_854)
                                                                                _stmt_stack[-1].append(value_855)
                                                                                value_856 = _Cell(value_855)
                                                                                _stmt_stack[-1].append(value_856)
                                                                                value_857 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_856)
                                                                                _stmt_stack[-1].append(value_857)
                                                                                value_858 = _Cell(value_857)
                                                                                _stmt_stack[-1].append(value_858)
                                                                                value_859 = ";"
                                                                                value_860 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_859,))
                                                                                _stmt_stack[-1].append(value_860)
                                                                                value_861 = _Cell(value_860)
                                                                                _stmt_stack[-1].append(value_861)
                                                                                value_862 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_858, value_861)
                                                                                _stmt_stack[-1].append(value_862)
                                                                                value_863 = _Cell(value_862)
                                                                                _stmt_stack[-1].append(value_863)
                                                                                value_864 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_852, value_863)
                                                                                _stmt_stack[-1].append(value_864)
                                                                                value_865 = _Cell(value_864)
                                                                                _stmt_stack[-1].append(value_865)
                                                                                value_866 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_841, value_865)
                                                                                _stmt_stack[-1].append(value_866)
                                                                                value_867 = _Cell(value_866)
                                                                                _stmt_stack[-1].append(value_867)
                                                                                value_868 = _roots.keep(_Vector([value_867], 1))
                                                                                local_t2p_l1965_cec1d26e1f_868 = _roots.bind(_Cell(value_868))
                                                                            value_870 = _roots.keep(local_t2p_l1965_cec1d26e1f_868)
                                                                            value_871 = value_870
                                                                        value_872 = _Cell(value_871)
                                                                        _stmt_stack[-1].append(value_872)
                                                                        value_873 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_821, value_823, value_825, value_872)
                                                                        _stmt_stack[-1].append(value_873)
                                                                        value_874 = value_873
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_875 = local_t2p_l1933_0e7d03d5a6_331.get()
                                                                _stmt_stack[-1].append(value_875)
                                                                value_876 = _Cell(value_875)
                                                                _stmt_stack[-1].append(value_876)
                                                                value_877 = local_t2p_l1934_a5aa7af499_336
                                                                value_878 = value_877 + 1.0
                                                                value_879 = _Cell(value_878)
                                                                _stmt_stack[-1].append(value_879)
                                                                value_880 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_876, value_879)
                                                                local_t2p_l1934_a5aa7af499_336 = value_880
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_340()
                                        except _Thrown as value_339:
                                            if value_339.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l1966_03eb18d02c_880 = _roots.bind(_Cell(value_339.value))
                                                    with _roots.heap.statement_context:
                                                        value_882 = None
                                                        try:
                                                            try:
                                                                def value_884():
                                                                    nonlocal local_t2p_l1934_a5aa7af499_336
                                                                    with _roots.heap.statement_context:
                                                                        value_885 = local_t2p_l1933_0e7d03d5a6_331.get()
                                                                        _stmt_stack[-1].append(value_885)
                                                                        value_886 = _Cell(value_885)
                                                                        _stmt_stack[-1].append(value_886)
                                                                        value_887 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_886)
                                                                value_884()
                                                            except _Thrown as value_883:
                                                                if value_883.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l1967_f4d726422e_887 = _roots.bind(_Cell(value_883.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_883:
                                                            value_882 = value_883
                                                        if not isinstance(value_882, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_882):
                                                                    pass
                                                            except BaseException as value_883:
                                                                value_882 = value_883
                                                        if value_882 is not None:
                                                            raise value_882
                                                    with _roots.heap.statement_context:
                                                        value_889 = local_t2p_l1966_03eb18d02c_880.get()
                                                        _stmt_stack[-1].append(value_889)
                                                        raise _Thrown("_exception_e18b50ad06c684", value_889, True)
                                            else:
                                                raise
                                    except BaseException as value_339:
                                        value_338 = value_339
                                    if not isinstance(value_338, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_338):
                                                def value_890():
                                                    nonlocal local_t2p_l1934_a5aa7af499_336
                                                    with _roots.heap.statement_context:
                                                        value_891 = local_t2p_l1933_0e7d03d5a6_331.get()
                                                        _stmt_stack[-1].append(value_891)
                                                        value_892 = _Cell(value_891)
                                                        _stmt_stack[-1].append(value_892)
                                                        value_893 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_892)
                                                value_890()
                                        except BaseException as value_339:
                                            value_338 = value_339
                                    if value_338 is not None:
                                        raise value_338
                        _stmt_stack.append([])
                        try:
                            value_894 = local_t2p_l1931_a8be34675c_315
                            value_895 = _Cell(value_894)
                            _stmt_stack[-1].append(value_895)
                            value_896 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185")
                            _stmt_stack[-1].append(value_896)
                            value_897 = _Cell("addConstant")
                            _stmt_stack[-1].append(value_897)
                            value_898 = _Cell(2.0)
                            _stmt_stack[-1].append(value_898)
                            value_899 = _Cell("function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}")
                            _stmt_stack[-1].append(value_899)
                            value_900 = _Cell(True)
                            _stmt_stack[-1].append(value_900)
                            value_901 = _Cell(True)
                            _stmt_stack[-1].append(value_901)
                            def value_902():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_902()
                                return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
                            value_903 = _roots.keep(value_902())
                            value_904 = _Cell(value_903)
                            _stmt_stack[-1].append(value_904)
                            value_905 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_896, value_897, value_898, value_899, value_900, value_901, value_904)
                            _stmt_stack[-1].append(value_905)
                            value_906 = _Cell(value_905)
                            _stmt_stack[-1].append(value_906)
                            value_907 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_907)
                            value_908 = _Cell(value_907)
                            _stmt_stack[-1].append(value_908)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_909 = local_t2p_l1906_a90da381cf_4.get()
                                    _stmt_stack[-1].append(value_909)
                                    value_910 = _Cell(value_909)
                                    _stmt_stack[-1].append(value_910)
                                    value_911 = _Cell("Set")
                                    _stmt_stack[-1].append(value_911)
                                    value_912 = _Cell(True)
                                    _stmt_stack[-1].append(value_912)
                                    value_913 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_911, value_912)
                                    _stmt_stack[-1].append(value_913)
                                    value_914 = _Cell(value_913)
                                    _stmt_stack[-1].append(value_914)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_915 = local_t2p_l1930_d101fcf8e2_311.get()
                                            _stmt_stack[-1].append(value_915)
                                            value_916 = _Cell(value_915)
                                            _stmt_stack[-1].append(value_916)
                                            value_917 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_916)
                                            _stmt_stack[-1].append(value_917)
                                            value_918 = _Cell(value_917)
                                            _stmt_stack[-1].append(value_918)
                                            value_919 = _roots.keep(_Vector([value_918], 1))
                                            local_t2p_l1968_aa7fe8e065_919 = _roots.bind(_Cell(value_919))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_921 = _roots.keep(local_t2p_l1968_aa7fe8e065_919)
                                        value_922 = value_921
                                    value_923 = _Cell(value_922)
                                    _stmt_stack[-1].append(value_923)
                                    value_924 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_914, value_923)
                                    _stmt_stack[-1].append(value_924)
                                    value_925 = _Cell(value_924)
                                    _stmt_stack[-1].append(value_925)
                                    value_926 = _roots.keep(_Vector([value_910, value_925], 2))
                                    local_t2p_l1969_f58017f353_926 = _roots.bind(_Cell(value_926))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_928 = _roots.keep(local_t2p_l1969_f58017f353_926)
                                value_929 = value_928
                            value_930 = _Cell(value_929)
                            _stmt_stack[-1].append(value_930)
                            value_931 = _Cell("addConstant")
                            _stmt_stack[-1].append(value_931)
                            value_932 = _Cell(True)
                            _stmt_stack[-1].append(value_932)
                            value_933 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_906, value_908, value_930, value_931, value_932)
                            _stmt_stack[-1].append(value_933)
                            value_934 = _Cell(value_933)
                            _stmt_stack[-1].append(value_934)
                            value_935 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_895, value_934)
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_936 = local_t2p_l1905_5545156cf8_3.get()
                                    local_t2p_l1970_b71adb3bff_936 = value_936
                                    _roots.scopes[-1].append(local_t2p_l1970_b71adb3bff_936)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_938 = local_t2p_l1970_b71adb3bff_936
                                    value_939 = _Cell(value_938)
                                    _stmt_stack[-1].append(value_939)
                                    value_940 = "write"
                                    value_941 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_940,))
                                    _stmt_stack[-1].append(value_941)
                                    value_942 = _Cell(value_941)
                                    _stmt_stack[-1].append(value_942)
                                    value_943 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_939, value_942)
                                    _stmt_stack[-1].append(value_943)
                                    local_t2p_l1971_717629dd55_943 = value_943
                                    _roots.scopes[-1].append(local_t2p_l1971_717629dd55_943)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_945 = local_t2p_l1970_b71adb3bff_936
                                    value_946 = _Cell(value_945)
                                    _stmt_stack[-1].append(value_946)
                                    value_947 = local_t2p_l1971_717629dd55_943
                                    value_948 = _Cell(value_947)
                                    _stmt_stack[-1].append(value_948)
                                    value_949 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_946, value_948)
                                    _stmt_stack[-1].append(value_949)
                                    local_t2p_l1972_777f13de07_949 = value_949
                                    _roots.scopes[-1].append(local_t2p_l1972_777f13de07_949)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_951 = local_t2p_l1972_777f13de07_949
                                value_952 = _Cell(value_951)
                                _stmt_stack[-1].append(value_952)
                                value_953 = local_t2p_l1970_b71adb3bff_936
                                value_954 = _Cell(value_953)
                                _stmt_stack[-1].append(value_954)
                                value_955 = local_t2p_l1971_717629dd55_943
                                value_956 = _Cell(value_955)
                                _stmt_stack[-1].append(value_956)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_957 = "for (const "
                                        value_958 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_957,))
                                        _stmt_stack[-1].append(value_958)
                                        value_959 = _Cell(value_958)
                                        _stmt_stack[-1].append(value_959)
                                        value_960 = local_t2p_l1912_3acad03da0_22
                                        value_961 = _Cell(value_960)
                                        _stmt_stack[-1].append(value_961)
                                        value_962 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_961)
                                        _stmt_stack[-1].append(value_962)
                                        value_963 = _Cell(value_962)
                                        _stmt_stack[-1].append(value_963)
                                        value_964 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_963)
                                        _stmt_stack[-1].append(value_964)
                                        value_965 = _Cell(value_964)
                                        _stmt_stack[-1].append(value_965)
                                        value_966 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_959, value_965)
                                        _stmt_stack[-1].append(value_966)
                                        value_967 = _Cell(value_966)
                                        _stmt_stack[-1].append(value_967)
                                        value_968 = " in "
                                        value_969 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_968,))
                                        _stmt_stack[-1].append(value_969)
                                        value_970 = _Cell(value_969)
                                        _stmt_stack[-1].append(value_970)
                                        value_971 = local_t2p_l1908_5cafaa0419_6.get()
                                        _stmt_stack[-1].append(value_971)
                                        value_972 = _Cell(value_971)
                                        _stmt_stack[-1].append(value_972)
                                        value_973 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_972)
                                        _stmt_stack[-1].append(value_973)
                                        value_974 = _Cell(value_973)
                                        _stmt_stack[-1].append(value_974)
                                        value_975 = ") {"
                                        value_976 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_975,))
                                        _stmt_stack[-1].append(value_976)
                                        value_977 = _Cell(value_976)
                                        _stmt_stack[-1].append(value_977)
                                        value_978 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_974, value_977)
                                        _stmt_stack[-1].append(value_978)
                                        value_979 = _Cell(value_978)
                                        _stmt_stack[-1].append(value_979)
                                        value_980 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_970, value_979)
                                        _stmt_stack[-1].append(value_980)
                                        value_981 = _Cell(value_980)
                                        _stmt_stack[-1].append(value_981)
                                        value_982 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_967, value_981)
                                        _stmt_stack[-1].append(value_982)
                                        value_983 = _Cell(value_982)
                                        _stmt_stack[-1].append(value_983)
                                        value_984 = _roots.keep(_Vector([value_983], 1))
                                        local_t2p_l1973_2f094d1985_984 = _roots.bind(_Cell(value_984))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_986 = _roots.keep(local_t2p_l1973_2f094d1985_984)
                                    value_987 = value_986
                                value_988 = _Cell(value_987)
                                _stmt_stack[-1].append(value_988)
                                value_989 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_952, value_954, value_956, value_988)
                                _stmt_stack[-1].append(value_989)
                                value_990 = value_989
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_991 = local_t2p_l1905_5545156cf8_3.get()
                                    local_t2p_l1974_d7cbbe605a_991 = value_991
                                    _roots.scopes[-1].append(local_t2p_l1974_d7cbbe605a_991)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_993 = local_t2p_l1974_d7cbbe605a_991
                                    value_994 = _Cell(value_993)
                                    _stmt_stack[-1].append(value_994)
                                    value_995 = "indented"
                                    value_996 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_995,))
                                    _stmt_stack[-1].append(value_996)
                                    value_997 = _Cell(value_996)
                                    _stmt_stack[-1].append(value_997)
                                    value_998 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_994, value_997)
                                    _stmt_stack[-1].append(value_998)
                                    local_t2p_l1975_bfdb10d27a_998 = value_998
                                    _roots.scopes[-1].append(local_t2p_l1975_bfdb10d27a_998)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_1000 = local_t2p_l1974_d7cbbe605a_991
                                    value_1001 = _Cell(value_1000)
                                    _stmt_stack[-1].append(value_1001)
                                    value_1002 = local_t2p_l1975_bfdb10d27a_998
                                    value_1003 = _Cell(value_1002)
                                    _stmt_stack[-1].append(value_1003)
                                    value_1004 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1001, value_1003)
                                    _stmt_stack[-1].append(value_1004)
                                    local_t2p_l1976_c970d5e38d_1004 = value_1004
                                    _roots.scopes[-1].append(local_t2p_l1976_c970d5e38d_1004)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1006 = local_t2p_l1976_c970d5e38d_1004
                                value_1007 = _Cell(value_1006)
                                _stmt_stack[-1].append(value_1007)
                                value_1008 = local_t2p_l1974_d7cbbe605a_991
                                value_1009 = _Cell(value_1008)
                                _stmt_stack[-1].append(value_1009)
                                value_1010 = local_t2p_l1975_bfdb10d27a_998
                                value_1011 = _Cell(value_1010)
                                _stmt_stack[-1].append(value_1011)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_1012 = _Cell("")
                                        _stmt_stack[-1].append(value_1012)
                                        value_1013 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_1013)
                                        value_1014 = _Cell("(d) => {\n            d.write(`if (${knownKeysConst}.has(${kVar})) continue;`);\n            if (recordDef.mode === \"loose\") {\n                d.write(`if (${kVar} !== \"__proto__\") ${outputVar}[${kVar}] = ${accessor}[${kVar}];`);\n            }\n            else {\n                d.write(`return INVALID;`);\n            }\n        }")
                                        _stmt_stack[-1].append(value_1014)
                                        value_1015 = _Cell(False)
                                        _stmt_stack[-1].append(value_1015)
                                        value_1016 = _Cell(True)
                                        _stmt_stack[-1].append(value_1016)
                                        value_1017 = local_t2p_l1908_5cafaa0419_6.get()
                                        _stmt_stack[-1].append(value_1017)
                                        value_1018 = _Cell(value_1017)
                                        _stmt_stack[-1].append(value_1018)
                                        value_1019 = local_t2p_l1911_b649cd1f4c_18.get()
                                        _stmt_stack[-1].append(value_1019)
                                        value_1020 = _Cell(value_1019)
                                        _stmt_stack[-1].append(value_1020)
                                        value_1021 = local_t2p_l1912_3acad03da0_22
                                        value_1022 = _Cell(value_1021)
                                        _stmt_stack[-1].append(value_1022)
                                        value_1023 = local_t2p_l1914_35bf4bfbae_30
                                        value_1024 = _Cell(value_1023)
                                        _stmt_stack[-1].append(value_1024)
                                        value_1025 = local_t2p_l1931_a8be34675c_315
                                        value_1026 = _Cell(value_1025)
                                        _stmt_stack[-1].append(value_1026)
                                        def value_1027(capture0, capture1, capture2, capture3, capture4):
                                            def invoke(argument5, argument6, argument7, argument8):
                                                return unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_a7cacc6a21(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                                            def clone():
                                                value_1028 = capture0.get()
                                                value_1029 = _storage._copy_e18b50ad06c684(value_1028, True)
                                                value_1030 = _Cell(value_1029)
                                                value_1031 = capture1.get()
                                                value_1032 = _Cell(value_1031)
                                                value_1033 = capture2.get()
                                                value_1034 = _Cell(value_1033)
                                                value_1035 = capture3.get()
                                                value_1036 = _Cell(value_1035)
                                                value_1037 = capture4.get()
                                                value_1038 = _Cell(value_1037)
                                                return value_1027(value_1030, value_1032, value_1034, value_1036, value_1038)
                                            return _Function(unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_a7cacc6a21, invoke, clone, state._function_code(unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_a7cacc6a21), (state, capture0, capture1, capture2, capture3, capture4,))
                                        value_1039 = _roots.keep(value_1027(value_1018, value_1020, value_1022, value_1024, value_1026))
                                        value_1040 = _Cell(value_1039)
                                        _stmt_stack[-1].append(value_1040)
                                        value_1041 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1012, value_1013, value_1014, value_1015, value_1016, value_1040)
                                        _stmt_stack[-1].append(value_1041)
                                        value_1042 = _Cell(value_1041)
                                        _stmt_stack[-1].append(value_1042)
                                        value_1043 = _roots.keep(_Vector([value_1042], 1))
                                        local_t2p_l1977_65456ad143_1043 = _roots.bind(_Cell(value_1043))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1045 = _roots.keep(local_t2p_l1977_65456ad143_1043)
                                    value_1046 = value_1045
                                value_1047 = _Cell(value_1046)
                                _stmt_stack[-1].append(value_1047)
                                value_1048 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1007, value_1009, value_1011, value_1047)
                                _stmt_stack[-1].append(value_1048)
                                value_1049 = value_1048
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_1050 = local_t2p_l1905_5545156cf8_3.get()
                                    local_t2p_l1978_833417d2ba_1050 = value_1050
                                    _roots.scopes[-1].append(local_t2p_l1978_833417d2ba_1050)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1052 = local_t2p_l1978_833417d2ba_1050
                                    value_1053 = _Cell(value_1052)
                                    _stmt_stack[-1].append(value_1053)
                                    value_1054 = "write"
                                    value_1055 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1054,))
                                    _stmt_stack[-1].append(value_1055)
                                    value_1056 = _Cell(value_1055)
                                    _stmt_stack[-1].append(value_1056)
                                    value_1057 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1053, value_1056)
                                    _stmt_stack[-1].append(value_1057)
                                    local_t2p_l1979_35e71cff7b_1057 = value_1057
                                    _roots.scopes[-1].append(local_t2p_l1979_35e71cff7b_1057)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_1059 = local_t2p_l1978_833417d2ba_1050
                                    value_1060 = _Cell(value_1059)
                                    _stmt_stack[-1].append(value_1060)
                                    value_1061 = local_t2p_l1979_35e71cff7b_1057
                                    value_1062 = _Cell(value_1061)
                                    _stmt_stack[-1].append(value_1062)
                                    value_1063 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1060, value_1062)
                                    _stmt_stack[-1].append(value_1063)
                                    local_t2p_l1980_83959ea4b5_1063 = value_1063
                                    _roots.scopes[-1].append(local_t2p_l1980_83959ea4b5_1063)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1065 = local_t2p_l1980_83959ea4b5_1063
                                value_1066 = _Cell(value_1065)
                                _stmt_stack[-1].append(value_1066)
                                value_1067 = local_t2p_l1978_833417d2ba_1050
                                value_1068 = _Cell(value_1067)
                                _stmt_stack[-1].append(value_1068)
                                value_1069 = local_t2p_l1979_35e71cff7b_1057
                                value_1070 = _Cell(value_1069)
                                _stmt_stack[-1].append(value_1070)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1071 = "}"
                                        value_1072 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1071,))
                                        value_1073 = _Cell(value_1072)
                                        value_1074 = _Vector([value_1073], 1)
                                        local_t2p_l1981_c0379a5fc1_1074 = _roots.bind(_Cell(value_1074))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1076 = _roots.keep(local_t2p_l1981_c0379a5fc1_1074)
                                    value_1077 = value_1076
                                value_1078 = _Cell(value_1077)
                                _stmt_stack[-1].append(value_1078)
                                value_1079 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1066, value_1068, value_1070, value_1078)
                                _stmt_stack[-1].append(value_1079)
                                value_1080 = value_1079
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1081 = local_t2p_l1911_b649cd1f4c_18.get()
                            _stmt_stack[-1].append(value_1081)
                            value_1082 = _Cell(value_1081)
                            _stmt_stack[-1].append(value_1082)
                            value_1083 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1082)
                            _stmt_stack[-1].append(value_1083)
                            raise _Return(value_1083)
                        except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_1084 = local_t2p_l1916_6e9684e532_38.get()
                _stmt_stack[-1].append(value_1084)
                value_1085 = _Cell(value_1084)
                _stmt_stack[-1].append(value_1085)
                value_1086 = local_t2p_l1909_ee6cc7fb0c_10.get()
                _stmt_stack[-1].append(value_1086)
                value_1087 = _Cell(value_1086)
                _stmt_stack[-1].append(value_1087)
                value_1088 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1087)
                _stmt_stack[-1].append(value_1088)
                value_1089 = _Cell(value_1088)
                _stmt_stack[-1].append(value_1089)
                value_1090 = _Cell("keyType")
                _stmt_stack[-1].append(value_1090)
                value_1091 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1089, value_1090)
                _stmt_stack[-1].append(value_1091)
                value_1092 = _Cell(value_1091)
                _stmt_stack[-1].append(value_1092)
                value_1093 = _Cell("_zod")
                _stmt_stack[-1].append(value_1093)
                value_1094 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1092, value_1093)
                _stmt_stack[-1].append(value_1094)
                value_1095 = _Cell(value_1094)
                _stmt_stack[-1].append(value_1095)
                value_1096 = _Cell("def")
                _stmt_stack[-1].append(value_1096)
                value_1097 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1095, value_1096)
                _stmt_stack[-1].append(value_1097)
                value_1098 = _Cell(value_1097)
                _stmt_stack[-1].append(value_1098)
                value_1099 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1085, value_1098)
            except (_Return, _Thrown) as _stmt_error:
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
                value_1100 = local_t2p_l1917_77e9bf6a1a_42
                value_1101 = _Cell(value_1100)
                _stmt_stack[-1].append(value_1101)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1102 = local_t2p_l1916_6e9684e532_38.get()
                        _stmt_stack[-1].append(value_1102)
                        value_1103 = _Cell(value_1102)
                        _stmt_stack[-1].append(value_1103)
                        value_1104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1103)
                        _stmt_stack[-1].append(value_1104)
                        value_1105 = _Cell(value_1104)
                        _stmt_stack[-1].append(value_1105)
                        value_1106 = _Cell("type")
                        _stmt_stack[-1].append(value_1106)
                        value_1107 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1105, value_1106)
                        _stmt_stack[-1].append(value_1107)
                        value_1108 = _Cell(value_1107)
                        _stmt_stack[-1].append(value_1108)
                        value_1109 = "string"
                        value_1110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1109,))
                        _stmt_stack[-1].append(value_1110)
                        value_1111 = _Cell(value_1110)
                        _stmt_stack[-1].append(value_1111)
                        value_1112 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1108, value_1111)
                        value_1113 = value_1112
                        value_1114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1113,))
                        _stmt_stack[-1].append(value_1114)
                        local_t2p_l1982_6cf48d280e_1114 = _roots.bind(_Cell(value_1114))
                    except (_Return, _Thrown) as _stmt_error:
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
                        while True:
                            try:
                                value_1116 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_1116:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_1117 = local_t2p_l1982_6cf48d280e_1114.get()
                                    _stmt_stack[-1].append(value_1117)
                                    value_1118 = _Cell(value_1117)
                                    _stmt_stack[-1].append(value_1118)
                                    value_1119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1118)
                                    if value_1119:
                                        def value_1120():
                                            _stmt_stack.append([])
                                            try:
                                                value_1121 = local_t2p_l1916_6e9684e532_38.get()
                                                _stmt_stack[-1].append(value_1121)
                                                value_1122 = _Cell(value_1121)
                                                _stmt_stack[-1].append(value_1122)
                                                value_1123 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1122)
                                                _stmt_stack[-1].append(value_1123)
                                                value_1124 = _Cell(value_1123)
                                                _stmt_stack[-1].append(value_1124)
                                                value_1125 = _Cell("format")
                                                _stmt_stack[-1].append(value_1125)
                                                value_1126 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1124, value_1125)
                                                _stmt_stack[-1].append(value_1126)
                                                value_1127 = _Cell(value_1126)
                                                _stmt_stack[-1].append(value_1127)
                                                value_1128 = _Cell("undefined")
                                                _stmt_stack[-1].append(value_1128)
                                                value_1129 = _Cell(True)
                                                _stmt_stack[-1].append(value_1129)
                                                value_1130 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1128, value_1129)
                                                _stmt_stack[-1].append(value_1130)
                                                value_1131 = _Cell(value_1130)
                                                _stmt_stack[-1].append(value_1131)
                                                value_1132 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1127, value_1131)
                                                value_1133 = value_1132
                                                value_1134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1133,))
                                                _stmt_stack[-1].append(value_1134)
                                                local_t2p_l1982_6cf48d280e_1114.value = value_1134
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1120()
                                    else:
                                        def value_1135():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1135()
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_1136 = local_t2p_l1982_6cf48d280e_1114.get()
                                    _stmt_stack[-1].append(value_1136)
                                    value_1137 = _Cell(value_1136)
                                    _stmt_stack[-1].append(value_1137)
                                    value_1138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1137)
                                    if value_1138:
                                        def value_1139():
                                            _stmt_stack.append([])
                                            try:
                                                value_1140 = local_t2p_l1916_6e9684e532_38.get()
                                                _stmt_stack[-1].append(value_1140)
                                                value_1141 = _Cell(value_1140)
                                                _stmt_stack[-1].append(value_1141)
                                                value_1142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1141)
                                                _stmt_stack[-1].append(value_1142)
                                                value_1143 = _Cell(value_1142)
                                                _stmt_stack[-1].append(value_1143)
                                                value_1144 = _Cell("coerce")
                                                _stmt_stack[-1].append(value_1144)
                                                value_1145 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1143, value_1144)
                                                _stmt_stack[-1].append(value_1145)
                                                value_1146 = _Cell(value_1145)
                                                _stmt_stack[-1].append(value_1146)
                                                value_1147 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1146)
                                                value_1148 = not (value_1147)
                                                value_1149 = value_1148
                                                value_1150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1149,))
                                                _stmt_stack[-1].append(value_1150)
                                                local_t2p_l1982_6cf48d280e_1114.value = value_1150
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1139()
                                    else:
                                        def value_1151():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1151()
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_1152 = local_t2p_l1982_6cf48d280e_1114.get()
                                    _stmt_stack[-1].append(value_1152)
                                    value_1153 = _Cell(value_1152)
                                    _stmt_stack[-1].append(value_1153)
                                    value_1154 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1153)
                                    if value_1154:
                                        def value_1155():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1156 = local_t2p_l1916_6e9684e532_38.get()
                                                                _stmt_stack[-1].append(value_1156)
                                                                value_1157 = _Cell(value_1156)
                                                                _stmt_stack[-1].append(value_1157)
                                                                value_1158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1157)
                                                                _stmt_stack[-1].append(value_1158)
                                                                value_1159 = _Cell(value_1158)
                                                                _stmt_stack[-1].append(value_1159)
                                                                value_1160 = _Cell("checks")
                                                                _stmt_stack[-1].append(value_1160)
                                                                value_1161 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1159, value_1160)
                                                                _stmt_stack[-1].append(value_1161)
                                                                local_t2p_l1983_bde9d906fe_1161 = value_1161
                                                                _roots.scopes[-1].append(local_t2p_l1983_bde9d906fe_1161)
                                                            value_1163 = local_t2p_l1983_bde9d906fe_1161
                                                            value_1164 = value_1163.tag
                                                            value_1165 = value_1164 == 0
                                                            value_1166 = value_1165
                                                            if not value_1165:
                                                                value_1167 = local_t2p_l1983_bde9d906fe_1161
                                                                value_1168 = value_1167.tag
                                                                value_1169 = value_1168 == 1
                                                                value_1166 = value_1169
                                                            if value_1166:
                                                                value_1171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_1171)
                                                                value_1170 = value_1171
                                                            else:
                                                                value_1172 = local_t2p_l1983_bde9d906fe_1161
                                                                value_1173 = _Cell(value_1172)
                                                                _stmt_stack[-1].append(value_1173)
                                                                value_1174 = _Cell("length")
                                                                _stmt_stack[-1].append(value_1174)
                                                                value_1175 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1173, value_1174)
                                                                _stmt_stack[-1].append(value_1175)
                                                                value_1170 = value_1175
                                                            value_1176 = _roots.keep(value_1170)
                                                        local_t2p_l1984_2b51bcf4b0_1176 = value_1176
                                                        _roots.scopes[-1].append(local_t2p_l1984_2b51bcf4b0_1176)
                                                    value_1178 = local_t2p_l1984_2b51bcf4b0_1176
                                                    value_1179 = value_1178.tag
                                                    value_1180 = value_1179 == 0
                                                    value_1181 = value_1180
                                                    if not value_1180:
                                                        value_1182 = local_t2p_l1984_2b51bcf4b0_1176
                                                        value_1183 = value_1182.tag
                                                        value_1184 = value_1183 == 1
                                                        value_1181 = value_1184
                                                    if value_1181:
                                                        value_1186 = 0.0
                                                        value_1187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1186,))
                                                        _stmt_stack[-1].append(value_1187)
                                                        value_1185 = value_1187
                                                    else:
                                                        value_1188 = local_t2p_l1984_2b51bcf4b0_1176
                                                        value_1185 = value_1188
                                                    value_1189 = _roots.keep(value_1185)
                                                value_1190 = _Cell(value_1189)
                                                _stmt_stack[-1].append(value_1190)
                                                value_1191 = 0.0
                                                value_1192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1191,))
                                                _stmt_stack[-1].append(value_1192)
                                                value_1193 = _Cell(value_1192)
                                                _stmt_stack[-1].append(value_1193)
                                                value_1194 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1190, value_1193)
                                                value_1195 = value_1194
                                                value_1196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1195,))
                                                _stmt_stack[-1].append(value_1196)
                                                local_t2p_l1982_6cf48d280e_1114.value = value_1196
                                        value_1155()
                                    else:
                                        def value_1197():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1197()
                                _stmt_stack.append([])
                                try:
                                    raise _Break()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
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
                    value_1198 = local_t2p_l1982_6cf48d280e_1114.get()
                    _stmt_stack[-1].append(value_1198)
                    value_1199 = value_1198
                value_1200 = _Cell(value_1199)
                _stmt_stack[-1].append(value_1200)
                value_1201 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1101, value_1200)
            _stmt_stack.append([])
            try:
                value_1202 = local_t2p_l1917_77e9bf6a1a_42
                value_1203 = _Cell(value_1202)
                _stmt_stack[-1].append(value_1203)
                value_1204 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1203)
                _stmt_stack[-1].append(value_1204)
                value_1205 = _Cell(value_1204)
                _stmt_stack[-1].append(value_1205)
                value_1206 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1205)
                value_1207 = not (value_1206)
                value_1208 = value_1207
                value_1209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1208,))
                _stmt_stack[-1].append(value_1209)
                value_1210 = _Cell(value_1209)
                _stmt_stack[-1].append(value_1210)
                value_1211 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1210)
                if value_1211:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1212 = _Cell("isLoose")
                            _stmt_stack[-1].append(value_1212)
                            value_1213 = _Cell(False)
                            _stmt_stack[-1].append(value_1213)
                            value_1214 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1212, value_1213)
                            _stmt_stack[-1].append(value_1214)
                            local_t2p_l1985_5cf8a280ac_1214 = value_1214
                            _roots.scopes[-1].append(local_t2p_l1985_5cf8a280ac_1214)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1216 = _Cell("keyFn")
                            _stmt_stack[-1].append(value_1216)
                            value_1217 = _Cell(False)
                            _stmt_stack[-1].append(value_1217)
                            value_1218 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1216, value_1217)
                            _stmt_stack[-1].append(value_1218)
                            local_t2p_l1986_f10bbc911d_1218 = value_1218
                            _roots.scopes[-1].append(local_t2p_l1986_f10bbc911d_1218)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1220 = _Cell("keyFast")
                            _stmt_stack[-1].append(value_1220)
                            value_1221 = _Cell(False)
                            _stmt_stack[-1].append(value_1221)
                            value_1222 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1220, value_1221)
                            _stmt_stack[-1].append(value_1222)
                            local_t2p_l1987_b6d538e9cc_1222 = value_1222
                            _roots.scopes[-1].append(local_t2p_l1987_b6d538e9cc_1222)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1224 = _Cell("numericConst")
                            _stmt_stack[-1].append(value_1224)
                            value_1225 = _Cell(False)
                            _stmt_stack[-1].append(value_1225)
                            value_1226 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1224, value_1225)
                            _stmt_stack[-1].append(value_1226)
                            local_t2p_l1988_484bf9175f_1226 = value_1226
                            _roots.scopes[-1].append(local_t2p_l1988_484bf9175f_1226)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1228 = _Cell("outKeyVar")
                            _stmt_stack[-1].append(value_1228)
                            value_1229 = _Cell(False)
                            _stmt_stack[-1].append(value_1229)
                            value_1230 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1228, value_1229)
                            _stmt_stack[-1].append(value_1230)
                            local_t2p_l1989_b097d7e915_1230 = value_1230
                            _roots.scopes[-1].append(local_t2p_l1989_b097d7e915_1230)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1232 = local_t2p_l1985_5cf8a280ac_1214
                            value_1233 = _Cell(value_1232)
                            _stmt_stack[-1].append(value_1233)
                            value_1234 = local_t2p_l1909_ee6cc7fb0c_10.get()
                            _stmt_stack[-1].append(value_1234)
                            value_1235 = _Cell(value_1234)
                            _stmt_stack[-1].append(value_1235)
                            value_1236 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1235)
                            _stmt_stack[-1].append(value_1236)
                            value_1237 = _Cell(value_1236)
                            _stmt_stack[-1].append(value_1237)
                            value_1238 = _Cell("mode")
                            _stmt_stack[-1].append(value_1238)
                            value_1239 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1237, value_1238)
                            _stmt_stack[-1].append(value_1239)
                            value_1240 = _Cell(value_1239)
                            _stmt_stack[-1].append(value_1240)
                            value_1241 = "loose"
                            value_1242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1241,))
                            _stmt_stack[-1].append(value_1242)
                            value_1243 = _Cell(value_1242)
                            _stmt_stack[-1].append(value_1243)
                            value_1244 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1240, value_1243)
                            value_1245 = value_1244
                            value_1246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1245,))
                            _stmt_stack[-1].append(value_1246)
                            value_1247 = _Cell(value_1246)
                            _stmt_stack[-1].append(value_1247)
                            value_1248 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1233, value_1247)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1249 = local_t2p_l1986_f10bbc911d_1218
                            value_1250 = _Cell(value_1249)
                            _stmt_stack[-1].append(value_1250)
                            value_1251 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:8138")
                            _stmt_stack[-1].append(value_1251)
                            value_1252 = _Cell("compileFn")
                            _stmt_stack[-1].append(value_1252)
                            value_1253 = _Cell(2.0)
                            _stmt_stack[-1].append(value_1253)
                            value_1254 = _Cell("function compileFn(schema, options) {\n    // Cycle-breaking is keyed on the parse context, which generated code never receives. `shape` can be a getter that throws (z.pick() with an unrecognized mask key), so treat \"can't tell\" as recursive.\n    let recursive = true;\n    try {\n        recursive = isRecursiveSchema(schema);\n    }\n    catch { }\n    if (recursive) {\n        throw new ZodCompileUnsupportedError(\"a schema whose subtree contains a reference cycle\");\n    }\n    const ctx = {\n        constants: new Map(),\n        constantCounter: 0,\n        varCounter: 0,\n        definite: true,\n    };\n    const doc = new Doc([\"input\"]);\n    const outputAccessor = generateCheck(doc, ctx, schema, \"input\", !options?.assertOnly);\n    // In assert mode a root that built nothing has already returned INVALID on every failure, so reaching the end means valid.\n    doc.write(outputAccessor === null ? `return true;` : `return ${outputAccessor};`);\n    // Build the function with hoisted constants Always include INVALID as the first constant\n    const constantNames = [\"INVALID\", ...ctx.constants.keys()];\n    const constantValues = [INVALID, ...ctx.constants.values()];\n    const code = doc.content.join(\"\\n\");\n    const fullCode = options?.debug\n        ? constantNames.length > 0\n            ? `// Constants: ${constantNames.join(\", \")}\\n${code}`\n            : code\n        : \"\";\n    const F = Function;\n    const factoryCode = `return (input) => {\\n${code}\\n}`;\n    let fn;\n    try {\n        const factory = new F(...constantNames, factoryCode);\n        fn = factory(...constantValues);\n    }\n    catch (err) {\n        // Malformed generated code (or a CSP environment rejecting `new Function`) surfaces as a typed error so the global shim falls back to the runtime instead of crashing with a raw SyntaxError/EvalError.\n        throw new ZodCompileUnsupportedError(`this schema (generated code failed to evaluate: ${err.message})`);\n    }\n    if (options?.debug) {\n        fn.code = fullCode;\n    }\n    fn.definite = ctx.definite;\n    return fn;\n}")
                            _stmt_stack[-1].append(value_1254)
                            value_1255 = _Cell(True)
                            _stmt_stack[-1].append(value_1255)
                            value_1256 = _Cell(True)
                            _stmt_stack[-1].append(value_1256)
                            def value_1257():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_5e4dd1c6f3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_1257()
                                return _Function(unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_5e4dd1c6f3, invoke, clone, state._function_code(unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_5e4dd1c6f3), (state, ))
                            value_1258 = _roots.keep(value_1257())
                            value_1259 = _Cell(value_1258)
                            _stmt_stack[-1].append(value_1259)
                            value_1260 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1251, value_1252, value_1253, value_1254, value_1255, value_1256, value_1259)
                            _stmt_stack[-1].append(value_1260)
                            value_1261 = _Cell(value_1260)
                            _stmt_stack[-1].append(value_1261)
                            value_1262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_1262)
                            value_1263 = _Cell(value_1262)
                            _stmt_stack[-1].append(value_1263)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1264 = local_t2p_l1909_ee6cc7fb0c_10.get()
                                    _stmt_stack[-1].append(value_1264)
                                    value_1265 = _Cell(value_1264)
                                    _stmt_stack[-1].append(value_1265)
                                    value_1266 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1265)
                                    _stmt_stack[-1].append(value_1266)
                                    value_1267 = _Cell(value_1266)
                                    _stmt_stack[-1].append(value_1267)
                                    value_1268 = _Cell("keyType")
                                    _stmt_stack[-1].append(value_1268)
                                    value_1269 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1267, value_1268)
                                    _stmt_stack[-1].append(value_1269)
                                    value_1270 = _Cell(value_1269)
                                    _stmt_stack[-1].append(value_1270)
                                    value_1271 = _roots.keep(_Vector([value_1270], 1))
                                    local_t2p_l1990_3d7817d003_1271 = _roots.bind(_Cell(value_1271))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1273 = _roots.keep(local_t2p_l1990_3d7817d003_1271)
                                value_1274 = value_1273
                            value_1275 = _Cell(value_1274)
                            _stmt_stack[-1].append(value_1275)
                            value_1276 = _Cell("compileFn")
                            _stmt_stack[-1].append(value_1276)
                            value_1277 = _Cell(True)
                            _stmt_stack[-1].append(value_1277)
                            value_1278 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1261, value_1263, value_1275, value_1276, value_1277)
                            _stmt_stack[-1].append(value_1278)
                            value_1279 = _Cell(value_1278)
                            _stmt_stack[-1].append(value_1279)
                            value_1280 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1250, value_1279)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1281 = local_t2p_l1986_f10bbc911d_1218
                            value_1282 = _Cell(value_1281)
                            _stmt_stack[-1].append(value_1282)
                            value_1283 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1282)
                            _stmt_stack[-1].append(value_1283)
                            value_1284 = _Cell(value_1283)
                            _stmt_stack[-1].append(value_1284)
                            value_1285 = _Cell("definite")
                            _stmt_stack[-1].append(value_1285)
                            value_1286 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1284, value_1285)
                            _stmt_stack[-1].append(value_1286)
                            value_1287 = _Cell(value_1286)
                            _stmt_stack[-1].append(value_1287)
                            value_1288 = False
                            value_1289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1288,))
                            _stmt_stack[-1].append(value_1289)
                            value_1290 = _Cell(value_1289)
                            _stmt_stack[-1].append(value_1290)
                            value_1291 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1287, value_1290)
                            value_1292 = value_1291
                            value_1293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1292,))
                            _stmt_stack[-1].append(value_1293)
                            value_1294 = _Cell(value_1293)
                            _stmt_stack[-1].append(value_1294)
                            value_1295 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1294)
                            if value_1295:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_1296 = local_t2p_l1906_a90da381cf_4.get()
                                            local_t2p_l1991_c8a5228dd7_1296 = _roots.bind(_Cell(value_1296))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_1298 = "definite"
                                            value_1299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1298,))
                                            local_t2p_l1992_067d0656f1_1299 = _roots.bind(_Cell(value_1299))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_1301():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_1302 = False
                                                    value_1303 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1302,))
                                                    local_t2p_l1993_5c4acc44af_1303 = value_1303
                                                    _roots.scopes[-1].append(local_t2p_l1993_5c4acc44af_1303)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_1305 = local_t2p_l1991_c8a5228dd7_1296.get()
                                                    _stmt_stack[-1].append(value_1305)
                                                    value_1306 = _Cell(value_1305)
                                                    _stmt_stack[-1].append(value_1306)
                                                    value_1307 = local_t2p_l1992_067d0656f1_1299.get()
                                                    _stmt_stack[-1].append(value_1307)
                                                    value_1308 = _Cell(value_1307)
                                                    _stmt_stack[-1].append(value_1308)
                                                    value_1309 = local_t2p_l1993_5c4acc44af_1303
                                                    value_1310 = _Cell(value_1309)
                                                    _stmt_stack[-1].append(value_1310)
                                                    value_1311 = _Cell(True)
                                                    _stmt_stack[-1].append(value_1311)
                                                    value_1312 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1306, value_1308, value_1310, value_1311)
                                                value_1313 = local_t2p_l1993_5c4acc44af_1303
                                                value_1314 = value_1313
                                            return value_1314
                                        value_1315 = _roots.keep(value_1301())
                                        value_1316 = value_1315
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_1317 = local_t2p_l1987_b6d538e9cc_1222
                            value_1318 = _Cell(value_1317)
                            _stmt_stack[-1].append(value_1318)
                            value_1319 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185")
                            _stmt_stack[-1].append(value_1319)
                            value_1320 = _Cell("addConstant")
                            _stmt_stack[-1].append(value_1320)
                            value_1321 = _Cell(2.0)
                            _stmt_stack[-1].append(value_1321)
                            value_1322 = _Cell("function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}")
                            _stmt_stack[-1].append(value_1322)
                            value_1323 = _Cell(True)
                            _stmt_stack[-1].append(value_1323)
                            value_1324 = _Cell(True)
                            _stmt_stack[-1].append(value_1324)
                            def value_1325():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_1325()
                                return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
                            value_1326 = _roots.keep(value_1325())
                            value_1327 = _Cell(value_1326)
                            _stmt_stack[-1].append(value_1327)
                            value_1328 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1319, value_1320, value_1321, value_1322, value_1323, value_1324, value_1327)
                            _stmt_stack[-1].append(value_1328)
                            value_1329 = _Cell(value_1328)
                            _stmt_stack[-1].append(value_1329)
                            value_1330 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_1330)
                            value_1331 = _Cell(value_1330)
                            _stmt_stack[-1].append(value_1331)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1332 = local_t2p_l1906_a90da381cf_4.get()
                                    _stmt_stack[-1].append(value_1332)
                                    value_1333 = _Cell(value_1332)
                                    _stmt_stack[-1].append(value_1333)
                                    value_1334 = local_t2p_l1986_f10bbc911d_1218
                                    value_1335 = _Cell(value_1334)
                                    _stmt_stack[-1].append(value_1335)
                                    value_1336 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1335)
                                    _stmt_stack[-1].append(value_1336)
                                    value_1337 = _Cell(value_1336)
                                    _stmt_stack[-1].append(value_1337)
                                    value_1338 = _roots.keep(_Vector([value_1333, value_1337], 2))
                                    local_t2p_l1994_71b75ba5a0_1338 = _roots.bind(_Cell(value_1338))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1340 = _roots.keep(local_t2p_l1994_71b75ba5a0_1338)
                                value_1341 = value_1340
                            value_1342 = _Cell(value_1341)
                            _stmt_stack[-1].append(value_1342)
                            value_1343 = _Cell("addConstant")
                            _stmt_stack[-1].append(value_1343)
                            value_1344 = _Cell(True)
                            _stmt_stack[-1].append(value_1344)
                            value_1345 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1329, value_1331, value_1342, value_1343, value_1344)
                            _stmt_stack[-1].append(value_1345)
                            value_1346 = _Cell(value_1345)
                            _stmt_stack[-1].append(value_1346)
                            value_1347 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1318, value_1346)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1348 = local_t2p_l1988_484bf9175f_1226
                            value_1349 = _Cell(value_1348)
                            _stmt_stack[-1].append(value_1349)
                            value_1350 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185")
                            _stmt_stack[-1].append(value_1350)
                            value_1351 = _Cell("addConstant")
                            _stmt_stack[-1].append(value_1351)
                            value_1352 = _Cell(2.0)
                            _stmt_stack[-1].append(value_1352)
                            value_1353 = _Cell("function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}")
                            _stmt_stack[-1].append(value_1353)
                            value_1354 = _Cell(True)
                            _stmt_stack[-1].append(value_1354)
                            value_1355 = _Cell(True)
                            _stmt_stack[-1].append(value_1355)
                            def value_1356():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_1356()
                                return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
                            value_1357 = _roots.keep(value_1356())
                            value_1358 = _Cell(value_1357)
                            _stmt_stack[-1].append(value_1358)
                            value_1359 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1350, value_1351, value_1352, value_1353, value_1354, value_1355, value_1358)
                            _stmt_stack[-1].append(value_1359)
                            value_1360 = _Cell(value_1359)
                            _stmt_stack[-1].append(value_1360)
                            value_1361 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_1361)
                            value_1362 = _Cell(value_1361)
                            _stmt_stack[-1].append(value_1362)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1363 = local_t2p_l1906_a90da381cf_4.get()
                                    _stmt_stack[-1].append(value_1363)
                                    value_1364 = _Cell(value_1363)
                                    _stmt_stack[-1].append(value_1364)
                                    value_1365 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                                    _stmt_stack[-1].append(value_1365)
                                    value_1366 = _Cell(value_1365)
                                    _stmt_stack[-1].append(value_1366)
                                    value_1367 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_1366)
                                    _stmt_stack[-1].append(value_1367)
                                    value_1368 = _Cell(value_1367)
                                    _stmt_stack[-1].append(value_1368)
                                    value_1369 = _Cell("number")
                                    _stmt_stack[-1].append(value_1369)
                                    value_1370 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1368, value_1369)
                                    _stmt_stack[-1].append(value_1370)
                                    value_1371 = _Cell(value_1370)
                                    _stmt_stack[-1].append(value_1371)
                                    value_1372 = _roots.keep(_Vector([value_1364, value_1371], 2))
                                    local_t2p_l1995_68253e7ea1_1372 = _roots.bind(_Cell(value_1372))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1374 = _roots.keep(local_t2p_l1995_68253e7ea1_1372)
                                value_1375 = value_1374
                            value_1376 = _Cell(value_1375)
                            _stmt_stack[-1].append(value_1376)
                            value_1377 = _Cell("addConstant")
                            _stmt_stack[-1].append(value_1377)
                            value_1378 = _Cell(True)
                            _stmt_stack[-1].append(value_1378)
                            value_1379 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1360, value_1362, value_1376, value_1377, value_1378)
                            _stmt_stack[-1].append(value_1379)
                            value_1380 = _Cell(value_1379)
                            _stmt_stack[-1].append(value_1380)
                            value_1381 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1349, value_1380)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1382 = local_t2p_l1989_b097d7e915_1230
                            value_1383 = _Cell(value_1382)
                            _stmt_stack[-1].append(value_1383)
                            value_1384 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                            _stmt_stack[-1].append(value_1384)
                            value_1385 = _Cell("newVar")
                            _stmt_stack[-1].append(value_1385)
                            value_1386 = _Cell(1.0)
                            _stmt_stack[-1].append(value_1386)
                            value_1387 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                            _stmt_stack[-1].append(value_1387)
                            value_1388 = _Cell(True)
                            _stmt_stack[-1].append(value_1388)
                            value_1389 = _Cell(True)
                            _stmt_stack[-1].append(value_1389)
                            def value_1390():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_1390()
                                return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                            value_1391 = _roots.keep(value_1390())
                            value_1392 = _Cell(value_1391)
                            _stmt_stack[-1].append(value_1392)
                            value_1393 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1384, value_1385, value_1386, value_1387, value_1388, value_1389, value_1392)
                            _stmt_stack[-1].append(value_1393)
                            value_1394 = _Cell(value_1393)
                            _stmt_stack[-1].append(value_1394)
                            value_1395 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_1395)
                            value_1396 = _Cell(value_1395)
                            _stmt_stack[-1].append(value_1396)
                            with _roots.heap.scope_context:
                                try:
                                    value_1397 = local_t2p_l1906_a90da381cf_4.get()
                                    value_1398 = _Cell(value_1397)
                                    value_1399 = _Vector([value_1398], 1)
                                    local_t2p_l1996_356c446084_1399 = _roots.bind(_Cell(value_1399))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1401 = _roots.keep(local_t2p_l1996_356c446084_1399)
                                value_1402 = value_1401
                            value_1403 = _Cell(value_1402)
                            _stmt_stack[-1].append(value_1403)
                            value_1404 = _Cell("newVar")
                            _stmt_stack[-1].append(value_1404)
                            value_1405 = _Cell(True)
                            _stmt_stack[-1].append(value_1405)
                            value_1406 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1394, value_1396, value_1403, value_1404, value_1405)
                            _stmt_stack[-1].append(value_1406)
                            value_1407 = _Cell(value_1406)
                            _stmt_stack[-1].append(value_1407)
                            value_1408 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1383, value_1407)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1409 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:80817")
                            _stmt_stack[-1].append(value_1409)
                            value_1410 = _Cell("emitOwnKeys")
                            _stmt_stack[-1].append(value_1410)
                            value_1411 = _Cell(6.0)
                            _stmt_stack[-1].append(value_1411)
                            value_1412 = _Cell("function emitOwnKeys(doc, ctx, accessor, kVar, body, onSymbol) {\n    const propIsEnumerableConst = addConstant(ctx, Object.prototype.propertyIsEnumerable);\n    const symsVar = newVar(ctx);\n    const keysVar = newVar(ctx);\n    const iVar = newVar(ctx);\n    doc.write(`const ${symsVar} = Object.getOwnPropertySymbols(${accessor});`);\n    doc.write(`const ${keysVar} = Object.getOwnPropertyNames(${accessor});`);\n    doc.write(`for (let ${iVar} = 0; ${iVar} < ${keysVar}.length; ${iVar}++) {`);\n    doc.indented((d) => {\n        d.write(`const ${kVar} = ${keysVar}[${iVar}];`);\n        d.write(`if (${kVar} === \"__proto__\" || !${propIsEnumerableConst}.call(${accessor}, ${kVar})) continue;`);\n        body(d);\n    });\n    doc.write(`}`);\n    doc.write(`for (let ${iVar} = 0; ${iVar} < ${symsVar}.length; ${iVar}++) {`);\n    doc.indented((d) => {\n        d.write(`const ${kVar} = ${symsVar}[${iVar}];`);\n        d.write(`if (!${propIsEnumerableConst}.call(${accessor}, ${kVar})) continue;`);\n        if (onSymbol)\n            d.write(onSymbol);\n        else\n            body(d);\n    });\n    doc.write(`}`);\n}")
                            _stmt_stack[-1].append(value_1412)
                            value_1413 = _Cell(True)
                            _stmt_stack[-1].append(value_1413)
                            value_1414 = _Cell(True)
                            _stmt_stack[-1].append(value_1414)
                            def value_1415():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_90e5fc1a16(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_1415()
                                return _Function(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_90e5fc1a16, invoke, clone, state._function_code(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_90e5fc1a16), (state, ))
                            value_1416 = _roots.keep(value_1415())
                            value_1417 = _Cell(value_1416)
                            _stmt_stack[-1].append(value_1417)
                            value_1418 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1409, value_1410, value_1411, value_1412, value_1413, value_1414, value_1417)
                            _stmt_stack[-1].append(value_1418)
                            value_1419 = _Cell(value_1418)
                            _stmt_stack[-1].append(value_1419)
                            value_1420 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_1420)
                            value_1421 = _Cell(value_1420)
                            _stmt_stack[-1].append(value_1421)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1422 = local_t2p_l1905_5545156cf8_3.get()
                                    _stmt_stack[-1].append(value_1422)
                                    value_1423 = _Cell(value_1422)
                                    _stmt_stack[-1].append(value_1423)
                                    value_1424 = local_t2p_l1906_a90da381cf_4.get()
                                    _stmt_stack[-1].append(value_1424)
                                    value_1425 = _Cell(value_1424)
                                    _stmt_stack[-1].append(value_1425)
                                    value_1426 = local_t2p_l1908_5cafaa0419_6.get()
                                    _stmt_stack[-1].append(value_1426)
                                    value_1427 = _Cell(value_1426)
                                    _stmt_stack[-1].append(value_1427)
                                    value_1428 = local_t2p_l1912_3acad03da0_22
                                    value_1429 = _Cell(value_1428)
                                    _stmt_stack[-1].append(value_1429)
                                    value_1430 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1429)
                                    _stmt_stack[-1].append(value_1430)
                                    value_1431 = _Cell(value_1430)
                                    _stmt_stack[-1].append(value_1431)
                                    value_1432 = _Cell("")
                                    _stmt_stack[-1].append(value_1432)
                                    value_1433 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_1433)
                                    value_1434 = _Cell("(d) => {\n            d.write(`let ${outKeyVar} = ${keyFast}(${kVar});`);\n            // Numeric-string retry, mirroring the runtime: a key the schema rejects as a string is tried again as a number, so z.record(z.number(), …) matches the numeric keys JavaScript stringified on the way in.\n            d.write(`if (${outKeyVar} === INVALID && typeof ${kVar} === \"string\" && ${numericConst}.test(${kVar})) ${outKeyVar} = ${keyFast}(Number(${kVar}));`);\n            if (isLoose) {\n                // A loose record keeps a key its schema rejects, copying the value across unvalidated rather than failing the parse.\n                d.write(`if (${outKeyVar} === INVALID) { ${outputVar}[${kVar}] = ${accessor}[${kVar}]; continue; }`);\n            }\n            else {\n                d.write(`if (${outKeyVar} === INVALID) return INVALID;`);\n            }\n            // The guard above tested the input key, but the schema can normalize an ordinary key into __proto__; re-check the one actually written under.\n            d.write(`if (${outKeyVar} === \"__proto__\") continue;`);\n            // Read once: the raw expression would be evaluated again by the output write below, so an accessor could return an unvalidated second value.\n            const valueVar = newVar(ctx);\n            d.write(`const ${valueVar} = ${accessor}[${kVar}];`);\n            const valOutput = compileChild(d, ctx, def.valueType, valueVar);\n            d.write(`${outputVar}[${outKeyVar}] = ${valOutput};`);\n        }")
                                    _stmt_stack[-1].append(value_1434)
                                    value_1435 = _Cell(False)
                                    _stmt_stack[-1].append(value_1435)
                                    value_1436 = _Cell(True)
                                    _stmt_stack[-1].append(value_1436)
                                    value_1437 = local_t2p_l1906_a90da381cf_4.get()
                                    _stmt_stack[-1].append(value_1437)
                                    value_1438 = _Cell(value_1437)
                                    _stmt_stack[-1].append(value_1438)
                                    value_1439 = local_t2p_l1908_5cafaa0419_6.get()
                                    _stmt_stack[-1].append(value_1439)
                                    value_1440 = _Cell(value_1439)
                                    _stmt_stack[-1].append(value_1440)
                                    value_1441 = local_t2p_l1909_ee6cc7fb0c_10.get()
                                    _stmt_stack[-1].append(value_1441)
                                    value_1442 = _Cell(value_1441)
                                    _stmt_stack[-1].append(value_1442)
                                    value_1443 = local_t2p_l1911_b649cd1f4c_18.get()
                                    _stmt_stack[-1].append(value_1443)
                                    value_1444 = _Cell(value_1443)
                                    _stmt_stack[-1].append(value_1444)
                                    value_1445 = local_t2p_l1912_3acad03da0_22
                                    value_1446 = _Cell(value_1445)
                                    _stmt_stack[-1].append(value_1446)
                                    value_1447 = local_t2p_l1985_5cf8a280ac_1214
                                    value_1448 = _Cell(value_1447)
                                    _stmt_stack[-1].append(value_1448)
                                    value_1449 = local_t2p_l1987_b6d538e9cc_1222
                                    value_1450 = _Cell(value_1449)
                                    _stmt_stack[-1].append(value_1450)
                                    value_1451 = local_t2p_l1988_484bf9175f_1226
                                    value_1452 = _Cell(value_1451)
                                    _stmt_stack[-1].append(value_1452)
                                    value_1453 = local_t2p_l1989_b097d7e915_1230
                                    value_1454 = _Cell(value_1453)
                                    _stmt_stack[-1].append(value_1454)
                                    def value_1455(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                                        def invoke(argument9, argument10, argument11, argument12):
                                            return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_344a5ffbaf(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10), _Cell(argument11), _Cell(argument12))
                                        def clone():
                                            value_1456 = capture0.get()
                                            value_1457 = _storage._copy_e18b50ad06c684(value_1456, True)
                                            value_1458 = _Cell(value_1457)
                                            value_1459 = capture1.get()
                                            value_1460 = _storage._copy_e18b50ad06c684(value_1459, True)
                                            value_1461 = _Cell(value_1460)
                                            value_1462 = capture2.get()
                                            value_1463 = _Cell(value_1462)
                                            value_1464 = capture3.get()
                                            value_1465 = _Cell(value_1464)
                                            value_1466 = capture4.get()
                                            value_1467 = _Cell(value_1466)
                                            value_1468 = capture5.get()
                                            value_1469 = _Cell(value_1468)
                                            value_1470 = capture6.get()
                                            value_1471 = _Cell(value_1470)
                                            value_1472 = capture7.get()
                                            value_1473 = _Cell(value_1472)
                                            value_1474 = capture8.get()
                                            value_1475 = _Cell(value_1474)
                                            return value_1455(value_1458, value_1461, value_1463, value_1465, value_1467, value_1469, value_1471, value_1473, value_1475)
                                        return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_344a5ffbaf, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_344a5ffbaf), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                                    value_1476 = _roots.keep(value_1455(value_1438, value_1440, value_1442, value_1444, value_1446, value_1448, value_1450, value_1452, value_1454))
                                    value_1477 = _Cell(value_1476)
                                    _stmt_stack[-1].append(value_1477)
                                    value_1478 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1432, value_1433, value_1434, value_1435, value_1436, value_1477)
                                    _stmt_stack[-1].append(value_1478)
                                    value_1479 = _Cell(value_1478)
                                    _stmt_stack[-1].append(value_1479)
                                    value_1480 = _roots.keep(_Vector([value_1423, value_1425, value_1427, value_1431, value_1479], 5))
                                    local_t2p_l1997_acde40acd6_1480 = _roots.bind(_Cell(value_1480))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1482 = _roots.keep(local_t2p_l1997_acde40acd6_1480)
                                value_1483 = value_1482
                            value_1484 = _Cell(value_1483)
                            _stmt_stack[-1].append(value_1484)
                            value_1485 = _Cell("emitOwnKeys")
                            _stmt_stack[-1].append(value_1485)
                            value_1486 = _Cell(True)
                            _stmt_stack[-1].append(value_1486)
                            value_1487 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1419, value_1421, value_1484, value_1485, value_1486)
                            _stmt_stack[-1].append(value_1487)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1488 = local_t2p_l1911_b649cd1f4c_18.get()
                            _stmt_stack[-1].append(value_1488)
                            value_1489 = _Cell(value_1488)
                            _stmt_stack[-1].append(value_1489)
                            value_1490 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1489)
                            _stmt_stack[-1].append(value_1490)
                            raise _Return(value_1490)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_1491 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:80817")
                _stmt_stack[-1].append(value_1491)
                value_1492 = _Cell("emitOwnKeys")
                _stmt_stack[-1].append(value_1492)
                value_1493 = _Cell(6.0)
                _stmt_stack[-1].append(value_1493)
                value_1494 = _Cell("function emitOwnKeys(doc, ctx, accessor, kVar, body, onSymbol) {\n    const propIsEnumerableConst = addConstant(ctx, Object.prototype.propertyIsEnumerable);\n    const symsVar = newVar(ctx);\n    const keysVar = newVar(ctx);\n    const iVar = newVar(ctx);\n    doc.write(`const ${symsVar} = Object.getOwnPropertySymbols(${accessor});`);\n    doc.write(`const ${keysVar} = Object.getOwnPropertyNames(${accessor});`);\n    doc.write(`for (let ${iVar} = 0; ${iVar} < ${keysVar}.length; ${iVar}++) {`);\n    doc.indented((d) => {\n        d.write(`const ${kVar} = ${keysVar}[${iVar}];`);\n        d.write(`if (${kVar} === \"__proto__\" || !${propIsEnumerableConst}.call(${accessor}, ${kVar})) continue;`);\n        body(d);\n    });\n    doc.write(`}`);\n    doc.write(`for (let ${iVar} = 0; ${iVar} < ${symsVar}.length; ${iVar}++) {`);\n    doc.indented((d) => {\n        d.write(`const ${kVar} = ${symsVar}[${iVar}];`);\n        d.write(`if (!${propIsEnumerableConst}.call(${accessor}, ${kVar})) continue;`);\n        if (onSymbol)\n            d.write(onSymbol);\n        else\n            body(d);\n    });\n    doc.write(`}`);\n}")
                _stmt_stack[-1].append(value_1494)
                value_1495 = _Cell(True)
                _stmt_stack[-1].append(value_1495)
                value_1496 = _Cell(True)
                _stmt_stack[-1].append(value_1496)
                def value_1497():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_90e5fc1a16(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1497()
                    return _Function(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_90e5fc1a16, invoke, clone, state._function_code(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_90e5fc1a16), (state, ))
                value_1498 = _roots.keep(value_1497())
                value_1499 = _Cell(value_1498)
                _stmt_stack[-1].append(value_1499)
                value_1500 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1491, value_1492, value_1493, value_1494, value_1495, value_1496, value_1499)
                _stmt_stack[-1].append(value_1500)
                value_1501 = _Cell(value_1500)
                _stmt_stack[-1].append(value_1501)
                value_1502 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1502)
                value_1503 = _Cell(value_1502)
                _stmt_stack[-1].append(value_1503)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1504 = local_t2p_l1905_5545156cf8_3.get()
                        _stmt_stack[-1].append(value_1504)
                        value_1505 = _Cell(value_1504)
                        _stmt_stack[-1].append(value_1505)
                        value_1506 = local_t2p_l1906_a90da381cf_4.get()
                        _stmt_stack[-1].append(value_1506)
                        value_1507 = _Cell(value_1506)
                        _stmt_stack[-1].append(value_1507)
                        value_1508 = local_t2p_l1908_5cafaa0419_6.get()
                        _stmt_stack[-1].append(value_1508)
                        value_1509 = _Cell(value_1508)
                        _stmt_stack[-1].append(value_1509)
                        value_1510 = local_t2p_l1912_3acad03da0_22
                        value_1511 = _Cell(value_1510)
                        _stmt_stack[-1].append(value_1511)
                        value_1512 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1511)
                        _stmt_stack[-1].append(value_1512)
                        value_1513 = _Cell(value_1512)
                        _stmt_stack[-1].append(value_1513)
                        value_1514 = _Cell("")
                        _stmt_stack[-1].append(value_1514)
                        value_1515 = _Cell(1.0)
                        _stmt_stack[-1].append(value_1515)
                        value_1516 = _Cell("(d) => {\n        d.write(`const ${valVar} = ${accessor}[${kVar}];`);\n        const valOutput = compileChild(d, ctx, def.valueType, valVar);\n        d.write(`${outputVar}[${kVar}] = ${valOutput};`);\n    }")
                        _stmt_stack[-1].append(value_1516)
                        value_1517 = _Cell(False)
                        _stmt_stack[-1].append(value_1517)
                        value_1518 = _Cell(True)
                        _stmt_stack[-1].append(value_1518)
                        value_1519 = local_t2p_l1906_a90da381cf_4.get()
                        _stmt_stack[-1].append(value_1519)
                        value_1520 = _Cell(value_1519)
                        _stmt_stack[-1].append(value_1520)
                        value_1521 = local_t2p_l1908_5cafaa0419_6.get()
                        _stmt_stack[-1].append(value_1521)
                        value_1522 = _Cell(value_1521)
                        _stmt_stack[-1].append(value_1522)
                        value_1523 = local_t2p_l1909_ee6cc7fb0c_10.get()
                        _stmt_stack[-1].append(value_1523)
                        value_1524 = _Cell(value_1523)
                        _stmt_stack[-1].append(value_1524)
                        value_1525 = local_t2p_l1911_b649cd1f4c_18.get()
                        _stmt_stack[-1].append(value_1525)
                        value_1526 = _Cell(value_1525)
                        _stmt_stack[-1].append(value_1526)
                        value_1527 = local_t2p_l1912_3acad03da0_22
                        value_1528 = _Cell(value_1527)
                        _stmt_stack[-1].append(value_1528)
                        value_1529 = local_t2p_l1913_c6d270a1f2_26
                        value_1530 = _Cell(value_1529)
                        _stmt_stack[-1].append(value_1530)
                        def value_1531(capture0, capture1, capture2, capture3, capture4, capture5):
                            def invoke(argument6, argument7, argument8, argument9):
                                return unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_dd2cbca742(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7), _Cell(argument8), _Cell(argument9))
                            def clone():
                                value_1532 = capture0.get()
                                value_1533 = _storage._copy_e18b50ad06c684(value_1532, True)
                                value_1534 = _Cell(value_1533)
                                value_1535 = capture1.get()
                                value_1536 = _storage._copy_e18b50ad06c684(value_1535, True)
                                value_1537 = _Cell(value_1536)
                                value_1538 = capture2.get()
                                value_1539 = _Cell(value_1538)
                                value_1540 = capture3.get()
                                value_1541 = _Cell(value_1540)
                                value_1542 = capture4.get()
                                value_1543 = _Cell(value_1542)
                                value_1544 = capture5.get()
                                value_1545 = _Cell(value_1544)
                                return value_1531(value_1534, value_1537, value_1539, value_1541, value_1543, value_1545)
                            return _Function(unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_dd2cbca742, invoke, clone, state._function_code(unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_dd2cbca742), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                        value_1546 = _roots.keep(value_1531(value_1520, value_1522, value_1524, value_1526, value_1528, value_1530))
                        value_1547 = _Cell(value_1546)
                        _stmt_stack[-1].append(value_1547)
                        value_1548 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1514, value_1515, value_1516, value_1517, value_1518, value_1547)
                        _stmt_stack[-1].append(value_1548)
                        value_1549 = _Cell(value_1548)
                        _stmt_stack[-1].append(value_1549)
                        value_1550 = "return INVALID;"
                        value_1551 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1550,))
                        _stmt_stack[-1].append(value_1551)
                        value_1552 = _Cell(value_1551)
                        _stmt_stack[-1].append(value_1552)
                        value_1553 = _roots.keep(_Vector([value_1505, value_1507, value_1509, value_1513, value_1549, value_1552], 6))
                        local_t2p_l1998_b44d98d499_1553 = _roots.bind(_Cell(value_1553))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1555 = _roots.keep(local_t2p_l1998_b44d98d499_1553)
                    value_1556 = value_1555
                value_1557 = _Cell(value_1556)
                _stmt_stack[-1].append(value_1557)
                value_1558 = _Cell("emitOwnKeys")
                _stmt_stack[-1].append(value_1558)
                value_1559 = _Cell(True)
                _stmt_stack[-1].append(value_1559)
                value_1560 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1501, value_1503, value_1557, value_1558, value_1559)
                _stmt_stack[-1].append(value_1560)
            except (_Return, _Thrown) as _stmt_error:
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
                value_1561 = local_t2p_l1911_b649cd1f4c_18.get()
                _stmt_stack[-1].append(value_1561)
                value_1562 = _Cell(value_1561)
                _stmt_stack[-1].append(value_1562)
                value_1563 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1562)
                _stmt_stack[-1].append(value_1563)
                raise _Return(value_1563)
            except (_Return, _Thrown) as _stmt_error:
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
                value_1564 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1564)
                raise _Return(value_1564)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0ad52b97e6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0ad52b97e6(state, local_t2p_l2433_d9b92b555e_0, local_t2p_l2434_8b4f865e85_1, local_t2p_l2435_e2d637ac33_2, local_t2p_l2436_95b0ca7cbf_3, local_t2p_l2437_5a2191b9b0_4, local_t2p_l2438_489e55d1fb_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0ad52b97e6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ad52b97e6, unit_444b26dc5b65, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ad52b97e6:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_b as unit_444b26dc5b65
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ad52b97e6 = True
    with state._heap.frame(state, (local_t2p_l2433_d9b92b555e_0, local_t2p_l2434_8b4f865e85_1, local_t2p_l2435_e2d637ac33_2, local_t2p_l2436_95b0ca7cbf_3, local_t2p_l2437_5a2191b9b0_4, local_t2p_l2438_489e55d1fb_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2433_d9b92b555e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2434_8b4f865e85_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2438_489e55d1fb_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2435_e2d637ac33_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2436_95b0ca7cbf_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2438_489e55d1fb_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l2438_489e55d1fb_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_4846a223aa(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
                _stmt_stack[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_813da74500 = False
def fn____npm_cache_packages_e149b34141797f1bdf_813da74500(state, local_t2p_l2500_fc8fcd43c5_0, local_t2p_l2501_fd99b11bf2_1, local_t2p_l2502_fdcfea9e7c_2, local_t2p_l2503_c261f21df5_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_813da74500"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_813da74500, unit_932fa0dc201b, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_813da74500:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_813da74500 = True
    with state._heap.frame(state, (local_t2p_l2500_fc8fcd43c5_0, local_t2p_l2501_fd99b11bf2_1, local_t2p_l2502_fdcfea9e7c_2, local_t2p_l2503_c261f21df5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2501_fd99b11bf2_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2503_c261f21df5_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2500_fc8fcd43c5_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2503_c261f21df5_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2503_c261f21df5_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2503_c261f21df5_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2503_c261f21df5_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_23f99d97f4(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1d9697f3c8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1d9697f3c8(state, local_t2p_l2720_85a5ab0bdf_0, local_t2p_l2721_d5b2e90a01_1, local_t2p_l2722_c8511b3ffc_2, local_t2p_l2723_335b374f26_3, local_t2p_l2724_7a41f7a24a_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1d9697f3c8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d9697f3c8, unit_232313f05355, unit_27fa1200fdb8, unit_5f1acd6a945c, unit_8bbb157562b1, unit_932fa0dc201b, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d9697f3c8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d9697f3c8 = True
    with state._heap.frame(state, (local_t2p_l2720_85a5ab0bdf_0, local_t2p_l2721_d5b2e90a01_1, local_t2p_l2722_c8511b3ffc_2, local_t2p_l2723_335b374f26_3, local_t2p_l2724_7a41f7a24a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2724_7a41f7a24a_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_7)
                value_9 = value_8
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = "symbol"
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_11, value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_18)
                if value_19:
                    value_21 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185")
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell("addConstant")
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell(2.0)
                    _stmt_stack[-1].append(value_23)
                    value_24 = _Cell("function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}")
                    _stmt_stack[-1].append(value_24)
                    value_25 = _Cell(True)
                    _stmt_stack[-1].append(value_25)
                    value_26 = _Cell(True)
                    _stmt_stack[-1].append(value_26)
                    def value_27():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_27()
                        return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
                    value_28 = _roots.keep(value_27())
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_21, value_22, value_23, value_24, value_25, value_26, value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = local_t2p_l2720_85a5ab0bdf_0.get()
                            value_35 = _Cell(value_34)
                            value_36 = local_t2p_l2724_7a41f7a24a_4.get()
                            value_37 = _Cell(value_36)
                            value_38 = _Vector([value_35, value_37], 2)
                            local_t2p_l2725_184d5c3999_38 = _roots.bind(_Cell(value_38))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l2725_184d5c3999_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = _Cell("addConstant")
                    _stmt_stack[-1].append(value_43)
                    value_44 = _Cell(True)
                    _stmt_stack[-1].append(value_44)
                    value_45 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_31, value_33, value_42, value_43, value_44)
                    _stmt_stack[-1].append(value_45)
                    value_20 = value_45
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_46 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_47)
                            _stmt_stack[-1].append(value_48)
                            local_t2p_l2726_5408b73ac5_48 = value_48
                            _roots.scopes[-1].append(local_t2p_l2726_5408b73ac5_48)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_50 = local_t2p_l2726_5408b73ac5_48
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = "esc"
                            value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_51, value_54)
                            _stmt_stack[-1].append(value_55)
                            local_t2p_l2727_3707101972_55 = value_55
                            _roots.scopes[-1].append(local_t2p_l2727_3707101972_55)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_57 = local_t2p_l2726_5408b73ac5_48
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = local_t2p_l2727_3707101972_55
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_58, value_60)
                            _stmt_stack[-1].append(value_61)
                            local_t2p_l2728_20eb83c28a_61 = value_61
                            _roots.scopes[-1].append(local_t2p_l2728_20eb83c28a_61)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_63 = local_t2p_l2728_20eb83c28a_61
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = local_t2p_l2726_5408b73ac5_48
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = local_t2p_l2727_3707101972_55
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        with _roots.heap.scope_context:
                            try:
                                value_69 = local_t2p_l2724_7a41f7a24a_4.get()
                                value_70 = _Cell(value_69)
                                value_71 = _Vector([value_70], 1)
                                local_t2p_l2729_4acbf1fbfd_71 = _roots.bind(_Cell(value_71))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_73 = _roots.keep(local_t2p_l2729_4acbf1fbfd_71)
                            value_74 = value_73
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_64, value_66, value_68, value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = value_76
                    value_20 = value_77
                _roots.operands[0].append(value_20)
                return value_20
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3ccfcf018b = False
def fn____npm_cache_packages_e149b34141797f1bdf_3ccfcf018b(state, local_t2p_l2750_14e7bdb24f_0, local_t2p_l2751_aff6bbbb2e_1, local_t2p_l2752_685f9fc9f1_2, local_t2p_l2753_88e58148f8_3, local_t2p_l2754_1df047e3be_4, local_t2p_l2755_79742ea864_5, local_t2p_l2756_a687941855_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3ccfcf018b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ccfcf018b, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_d8c8de904049, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ccfcf018b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_7 as unit_d8c8de904049
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ccfcf018b = True
    with state._heap.frame(state, (local_t2p_l2750_14e7bdb24f_0, local_t2p_l2751_aff6bbbb2e_1, local_t2p_l2752_685f9fc9f1_2, local_t2p_l2753_88e58148f8_3, local_t2p_l2754_1df047e3be_4, local_t2p_l2755_79742ea864_5, local_t2p_l2756_a687941855_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("outputAccessor")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l2757_7ba9223c18_10 = value_10
                _roots.scopes[-1].append(local_t2p_l2757_7ba9223c18_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l2757_7ba9223c18_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:11456")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("compileChild")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(4.0)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("function compileChild(doc, ctx, schema, accessor, needsValue = true) {\n    const contentLen = doc.content.length;\n    const constantCount = ctx.constants.size;\n    const constantCounter = ctx.constantCounter;\n    const varCounter = ctx.varCounter;\n    try {\n        return generateCheck(doc, ctx, schema, accessor, needsValue);\n    }\n    catch (err) {\n        if (!(err instanceof ZodCompileUnsupportedError) || !err.islandable)\n            throw err;\n        doc.content.length = contentLen;\n        if (ctx.constants.size > constantCount) {\n            const trailing = Array.from(ctx.constants.keys()).slice(constantCount);\n            for (const k of trailing)\n                ctx.constants.delete(k);\n        }\n        ctx.constantCounter = constantCounter;\n        ctx.varCounter = varCounter;\n        return emitRuntimeIsland(doc, ctx, schema, accessor);\n    }\n}")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                def value_20():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_20()
                    return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396), (state, ))
                value_21 = _roots.keep(value_20())
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_14, value_15, value_16, value_17, value_18, value_19, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l2756_a687941855_6.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l2750_14e7bdb24f_0.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l2751_aff6bbbb2e_1.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l2752_685f9fc9f1_2.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _roots.keep(_Vector([value_28, value_30, value_34, value_38], 4))
                        local_t2p_l2758_f5d91774b8_39 = _roots.bind(_Cell(value_39))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = _roots.keep(local_t2p_l2758_f5d91774b8_39)
                    value_42 = value_41
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("compileChild")
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(True)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_24, value_26, value_43, value_44, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_47)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_49 = local_t2p_l2756_a687941855_6.get()
                        local_t2p_l2759_472d1a6e05_49 = value_49
                        _roots.scopes[-1].append(local_t2p_l2759_472d1a6e05_49)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l2759_472d1a6e05_49
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = "write"
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_52, value_55)
                        _stmt_stack[-1].append(value_56)
                        local_t2p_l2760_3893f0115c_56 = value_56
                        _roots.scopes[-1].append(local_t2p_l2760_3893f0115c_56)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_58 = local_t2p_l2759_472d1a6e05_49
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = local_t2p_l2760_3893f0115c_56
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_59, value_61)
                        _stmt_stack[-1].append(value_62)
                        local_t2p_l2761_29827b4a27_62 = value_62
                        _roots.scopes[-1].append(local_t2p_l2761_29827b4a27_62)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_64 = local_t2p_l2761_29827b4a27_62
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l2759_472d1a6e05_49
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = local_t2p_l2760_3893f0115c_56
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_70 = "return "
                            value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = local_t2p_l2757_7ba9223c18_10
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = ";"
                            value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_78, value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_72, value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = _roots.keep(_Vector([value_85], 1))
                            local_t2p_l2762_59a0f9d829_86 = _roots.bind(_Cell(value_86))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_88 = _roots.keep(local_t2p_l2762_59a0f9d829_86)
                        value_89 = value_88
                    value_90 = _Cell(value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_65, value_67, value_69, value_90)
                    _stmt_stack[-1].append(value_91)
                    value_92 = value_91
            except (_Return, _Thrown) as _stmt_error:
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
                value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_93)
                return value_93
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1252c9f3d7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1252c9f3d7(state, local_t2p_l2826_4d5ee6d41e_0, local_t2p_l2827_437ffdb266_1, local_t2p_l2828_43e9d7cc39_2, local_t2p_l2829_46c3f3d9ea_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1252c9f3d7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1252c9f3d7, unit_b0a1f694f5e0, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1252c9f3d7:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_1 as unit_b0a1f694f5e0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1252c9f3d7 = True
    with state._heap.frame(state, (local_t2p_l2826_4d5ee6d41e_0, local_t2p_l2827_437ffdb266_1, local_t2p_l2828_43e9d7cc39_2, local_t2p_l2829_46c3f3d9ea_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2827_437ffdb266_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2829_46c3f3d9ea_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2826_4d5ee6d41e_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2829_46c3f3d9ea_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_ec02cfde9b(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c44d7fe7a9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c44d7fe7a9(state, local_t2p_l3189_a2b5e28346_0, local_t2p_l3190_f6a9bad66b_1, local_t2p_l3191_8c5e46d609_2, local_t2p_l3192_06a636a8fc_3, local_t2p_l3193_041b641ba6_4, local_t2p_l3194_6a413ece88_5, local_t2p_l3195_833c4616c9_6, local_t2p_l3196_207b7dbd25_7, local_t2p_l3197_f2851362a1_8):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c44d7fe7a9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c44d7fe7a9, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_b33c606c9e38, unit_d79bc5f7d0bd, unit_d8c8de904049, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c44d7fe7a9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_7 as unit_d8c8de904049
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c44d7fe7a9 = True
    with state._heap.frame(state, (local_t2p_l3189_a2b5e28346_0, local_t2p_l3190_f6a9bad66b_1, local_t2p_l3191_8c5e46d609_2, local_t2p_l3192_06a636a8fc_3, local_t2p_l3193_041b641ba6_4, local_t2p_l3194_6a413ece88_5, local_t2p_l3195_833c4616c9_6, local_t2p_l3196_207b7dbd25_7, local_t2p_l3197_f2851362a1_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = _Cell("elemVar")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l3198_29602ec731_12 = value_12
                _roots.scopes[-1].append(local_t2p_l3198_29602ec731_12)
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = _Cell("elemOutput")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l3199_0194c6e4d2_16 = value_16
                _roots.scopes[-1].append(local_t2p_l3199_0194c6e4d2_16)
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l3198_29602ec731_12
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("newVar")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(1.0)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                def value_26():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_26()
                    return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                value_27 = _roots.keep(value_26())
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_20, value_21, value_22, value_23, value_24, value_25, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                with _roots.heap.scope_context:
                    try:
                        value_33 = local_t2p_l3189_a2b5e28346_0.get()
                        value_34 = _Cell(value_33)
                        value_35 = _Vector([value_34], 1)
                        local_t2p_l3200_6ee2bbf2f7_35 = _roots.bind(_Cell(value_35))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = _roots.keep(local_t2p_l3200_6ee2bbf2f7_35)
                    value_38 = value_37
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("newVar")
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(True)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_30, value_32, value_39, value_40, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_43)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_45 = local_t2p_l3197_f2851362a1_8.get()
                        local_t2p_l3201_5907389f62_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l3201_5907389f62_45)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l3201_5907389f62_45
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = "write"
                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_48, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l3202_703f550d76_52 = value_52
                        _roots.scopes[-1].append(local_t2p_l3202_703f550d76_52)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_54 = local_t2p_l3201_5907389f62_45
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l3202_703f550d76_52
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_55, value_57)
                        _stmt_stack[-1].append(value_58)
                        local_t2p_l3203_dc7cdf746b_58 = value_58
                        _roots.scopes[-1].append(local_t2p_l3203_dc7cdf746b_58)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_60 = local_t2p_l3203_dc7cdf746b_58
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = local_t2p_l3201_5907389f62_45
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l3202_703f550d76_52
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_66 = "const "
                            value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = local_t2p_l3198_29602ec731_12
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = " = "
                            value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_74, value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_68, value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = local_t2p_l3190_f6a9bad66b_1.get()
                            _stmt_stack[-1].append(value_82)
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = "["
                            value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_85, value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l3192_06a636a8fc_3.get()
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = "];"
                            value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_97,))
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_96, value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_90, value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_81, value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = _roots.keep(_Vector([value_105], 1))
                            local_t2p_l3204_6d3c2657b4_106 = _roots.bind(_Cell(value_106))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_108 = _roots.keep(local_t2p_l3204_6d3c2657b4_106)
                        value_109 = value_108
                    value_110 = _Cell(value_109)
                    _stmt_stack[-1].append(value_110)
                    value_111 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_61, value_63, value_65, value_110)
                    _stmt_stack[-1].append(value_111)
                    value_112 = value_111
            except (_Return, _Thrown) as _stmt_error:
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
                value_113 = local_t2p_l3199_0194c6e4d2_16
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:11456")
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell("compileChild")
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(4.0)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell("function compileChild(doc, ctx, schema, accessor, needsValue = true) {\n    const contentLen = doc.content.length;\n    const constantCount = ctx.constants.size;\n    const constantCounter = ctx.constantCounter;\n    const varCounter = ctx.varCounter;\n    try {\n        return generateCheck(doc, ctx, schema, accessor, needsValue);\n    }\n    catch (err) {\n        if (!(err instanceof ZodCompileUnsupportedError) || !err.islandable)\n            throw err;\n        doc.content.length = contentLen;\n        if (ctx.constants.size > constantCount) {\n            const trailing = Array.from(ctx.constants.keys()).slice(constantCount);\n            for (const k of trailing)\n                ctx.constants.delete(k);\n        }\n        ctx.constantCounter = constantCounter;\n        ctx.varCounter = varCounter;\n        return emitRuntimeIsland(doc, ctx, schema, accessor);\n    }\n}")
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(True)
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(True)
                _stmt_stack[-1].append(value_120)
                def value_121():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_121()
                    return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396), (state, ))
                value_122 = _roots.keep(value_121())
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_115, value_116, value_117, value_118, value_119, value_120, value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_128 = local_t2p_l3197_f2851362a1_8.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l3189_a2b5e28346_0.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l3193_041b641ba6_4.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = local_t2p_l3198_29602ec731_12
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = _roots.keep(_Vector([value_129, value_131, value_135, value_139], 4))
                        local_t2p_l3205_57510d8be1_140 = _roots.bind(_Cell(value_140))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_142 = _roots.keep(local_t2p_l3205_57510d8be1_140)
                    value_143 = value_142
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell("compileChild")
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(True)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_125, value_127, value_144, value_145, value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_114, value_148)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_150 = local_t2p_l3197_f2851362a1_8.get()
                        local_t2p_l3206_86e2320245_150 = value_150
                        _roots.scopes[-1].append(local_t2p_l3206_86e2320245_150)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_152 = local_t2p_l3206_86e2320245_150
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = "write"
                        value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_154,))
                        _stmt_stack[-1].append(value_155)
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_153, value_156)
                        _stmt_stack[-1].append(value_157)
                        local_t2p_l3207_a50bf9ca46_157 = value_157
                        _roots.scopes[-1].append(local_t2p_l3207_a50bf9ca46_157)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_159 = local_t2p_l3206_86e2320245_150
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = local_t2p_l3207_a50bf9ca46_157
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_160, value_162)
                        _stmt_stack[-1].append(value_163)
                        local_t2p_l3208_8c1ef64650_163 = value_163
                        _roots.scopes[-1].append(local_t2p_l3208_8c1ef64650_163)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_165 = local_t2p_l3208_8c1ef64650_163
                    value_166 = _Cell(value_165)
                    _stmt_stack[-1].append(value_166)
                    value_167 = local_t2p_l3206_86e2320245_150
                    value_168 = _Cell(value_167)
                    _stmt_stack[-1].append(value_168)
                    value_169 = local_t2p_l3207_a50bf9ca46_157
                    value_170 = _Cell(value_169)
                    _stmt_stack[-1].append(value_170)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_171 = ""
                            value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_171,))
                            _stmt_stack[-1].append(value_172)
                            value_173 = _Cell(value_172)
                            _stmt_stack[-1].append(value_173)
                            value_174 = local_t2p_l3191_8c5e46d609_2.get()
                            _stmt_stack[-1].append(value_174)
                            value_175 = _Cell(value_174)
                            _stmt_stack[-1].append(value_175)
                            value_176 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_175)
                            _stmt_stack[-1].append(value_176)
                            value_177 = _Cell(value_176)
                            _stmt_stack[-1].append(value_177)
                            value_178 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_177)
                            _stmt_stack[-1].append(value_178)
                            value_179 = _Cell(value_178)
                            _stmt_stack[-1].append(value_179)
                            value_180 = "["
                            value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_180,))
                            _stmt_stack[-1].append(value_181)
                            value_182 = _Cell(value_181)
                            _stmt_stack[-1].append(value_182)
                            value_183 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_179, value_182)
                            _stmt_stack[-1].append(value_183)
                            value_184 = _Cell(value_183)
                            _stmt_stack[-1].append(value_184)
                            value_185 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_173, value_184)
                            _stmt_stack[-1].append(value_185)
                            value_186 = _Cell(value_185)
                            _stmt_stack[-1].append(value_186)
                            value_187 = local_t2p_l3192_06a636a8fc_3.get()
                            _stmt_stack[-1].append(value_187)
                            value_188 = _Cell(value_187)
                            _stmt_stack[-1].append(value_188)
                            value_189 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_188)
                            _stmt_stack[-1].append(value_189)
                            value_190 = _Cell(value_189)
                            _stmt_stack[-1].append(value_190)
                            value_191 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_190)
                            _stmt_stack[-1].append(value_191)
                            value_192 = _Cell(value_191)
                            _stmt_stack[-1].append(value_192)
                            value_193 = "] = "
                            value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_193,))
                            _stmt_stack[-1].append(value_194)
                            value_195 = _Cell(value_194)
                            _stmt_stack[-1].append(value_195)
                            value_196 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_192, value_195)
                            _stmt_stack[-1].append(value_196)
                            value_197 = _Cell(value_196)
                            _stmt_stack[-1].append(value_197)
                            value_198 = local_t2p_l3199_0194c6e4d2_16
                            value_199 = _Cell(value_198)
                            _stmt_stack[-1].append(value_199)
                            value_200 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_199)
                            _stmt_stack[-1].append(value_200)
                            value_201 = _Cell(value_200)
                            _stmt_stack[-1].append(value_201)
                            value_202 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_201)
                            _stmt_stack[-1].append(value_202)
                            value_203 = _Cell(value_202)
                            _stmt_stack[-1].append(value_203)
                            value_204 = ";"
                            value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_204,))
                            _stmt_stack[-1].append(value_205)
                            value_206 = _Cell(value_205)
                            _stmt_stack[-1].append(value_206)
                            value_207 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_203, value_206)
                            _stmt_stack[-1].append(value_207)
                            value_208 = _Cell(value_207)
                            _stmt_stack[-1].append(value_208)
                            value_209 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_197, value_208)
                            _stmt_stack[-1].append(value_209)
                            value_210 = _Cell(value_209)
                            _stmt_stack[-1].append(value_210)
                            value_211 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_186, value_210)
                            _stmt_stack[-1].append(value_211)
                            value_212 = _Cell(value_211)
                            _stmt_stack[-1].append(value_212)
                            value_213 = _roots.keep(_Vector([value_212], 1))
                            local_t2p_l3209_b4a043f9b4_213 = _roots.bind(_Cell(value_213))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_215 = _roots.keep(local_t2p_l3209_b4a043f9b4_213)
                        value_216 = value_215
                    value_217 = _Cell(value_216)
                    _stmt_stack[-1].append(value_217)
                    value_218 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_166, value_168, value_170, value_217)
                    _stmt_stack[-1].append(value_218)
                    value_219 = value_218
            except (_Return, _Thrown) as _stmt_error:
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
                value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_220)
                return value_220
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_335cf1da6c = False
def fn____npm_cache_packages_e149b34141797f1bdf_335cf1da6c(state, local_t2p_l3378_58aed99cc7_0, local_t2p_l3379_48cb190f7e_1, local_t2p_l3380_1cb33f4ac3_2, local_t2p_l3381_f96a8287c5_3, local_t2p_l3382_7dea389c6c_4, local_t2p_l3383_f5da89935e_5, local_t2p_l3384_6e52bfec22_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_335cf1da6c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_335cf1da6c, unit_232313f05355, unit_67ea2f6cc884, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_335cf1da6c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_335cf1da6c = True
    with state._heap.frame(state, (local_t2p_l3378_58aed99cc7_0, local_t2p_l3379_48cb190f7e_1, local_t2p_l3380_1cb33f4ac3_2, local_t2p_l3381_f96a8287c5_3, local_t2p_l3382_7dea389c6c_4, local_t2p_l3383_f5da89935e_5, local_t2p_l3384_6e52bfec22_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("branchOutput")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l3385_0b80a254b6_10 = value_10
                _roots.scopes[-1].append(local_t2p_l3385_0b80a254b6_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l3385_0b80a254b6_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:34243")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("generateCheck")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(4.0)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("function generateCheck(doc, ctx, schema, accessor, needsValue = true) {\n    const def = schema._zod.def;\n    const type = def.type;\n    // A coercing schema would compile to the bare type test and reject what it should convert; inside a union that reads as a rejected branch, so refuse at codegen.\n    if (def.coerce) {\n        throw new ZodCompileUnsupportedError(`coercion (z.coerce.${type}())`);\n    }\n    // A node builds its output when its caller reads one, or when it carries checks of its own, since a check reads what was built. One polarity for the whole walk: this is what the node does, and it is what its children are told they need.\n    const buildsValue = needsValue || !!def.checks?.length;\n    let typeAccessor;\n    switch (type) {\n        case \"string\":\n            typeAccessor = generateStringCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"number\":\n            typeAccessor = generateNumberCheck(doc, schema, accessor);\n            break;\n        case \"boolean\":\n            typeAccessor = generateBooleanCheck(doc, accessor);\n            break;\n        case \"bigint\":\n            typeAccessor = generateBigIntCheck(doc, schema, accessor);\n            break;\n        case \"symbol\":\n            typeAccessor = generateSymbolCheck(doc, accessor);\n            break;\n        case \"undefined\":\n            typeAccessor = generateUndefinedCheck(doc, accessor);\n            break;\n        case \"null\":\n            typeAccessor = generateNullCheck(doc, accessor);\n            break;\n        case \"any\":\n        case \"unknown\":\n            // No check needed - pass through\n            typeAccessor = accessor;\n            break;\n        case \"never\":\n            doc.write(\"return INVALID;\");\n            typeAccessor = accessor;\n            break;\n        case \"void\":\n            typeAccessor = generateVoidCheck(doc, accessor);\n            break;\n        case \"nan\":\n            typeAccessor = generateNaNCheck(doc, accessor);\n            break;\n        case \"date\":\n            typeAccessor = generateDateCheck(doc, accessor);\n            break;\n        case \"object\":\n            typeAccessor = generateObjectCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"optional\":\n            typeAccessor = generateOptionalCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"nullable\":\n            typeAccessor = generateNullableCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"array\":\n            typeAccessor = generateArrayCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"literal\":\n            typeAccessor = generateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"enum\":\n            typeAccessor = generateEnumCheck(doc, ctx, schema, accessor);\n            break;\n        case \"readonly\": {\n            const innerOut = generateWrapperCheck(doc, ctx, schema, accessor);\n            // Runtime freezes the parsed value (schemas.ts handleReadonlyResult).\n            const frozenVar = newVar(ctx);\n            doc.write(`const ${frozenVar} = Object.freeze(${innerOut});`);\n            typeAccessor = frozenVar;\n            break;\n        }\n        case \"success\":\n            // Runtime output is `issues.length === 0`. The fast path only reaches\n            // here when the inner check passed (failure returns INVALID and the\n            // runtime fallback reproduces the inner issues), so the output is\n            // always `true`.\n            generateWrapperCheck(doc, ctx, schema, accessor);\n            typeAccessor = \"true\";\n            break;\n        case \"default\":\n        case \"prefault\":\n            typeAccessor = generateDefaultCheck(doc, ctx, schema, accessor);\n            break;\n        case \"nonoptional\":\n            typeAccessor = generateNonOptionalCheck(doc, ctx, schema, accessor);\n            break;\n        case \"tuple\":\n            typeAccessor = generateTupleCheck(doc, ctx, schema, accessor);\n            break;\n        case \"union\":\n            typeAccessor = generateUnionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"intersection\":\n            typeAccessor = generateIntersectionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"record\":\n            typeAccessor = generateRecordCheck(doc, ctx, schema, accessor);\n            break;\n        case \"map\":\n            typeAccessor = generateMapCheck(doc, ctx, schema, accessor);\n            break;\n        case \"set\":\n            typeAccessor = generateSetCheck(doc, ctx, schema, accessor);\n            break;\n        case \"file\":\n            typeAccessor = generateFileCheck(doc, accessor);\n            break;\n        case \"template_literal\":\n            typeAccessor = generateTemplateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"lazy\":\n            typeAccessor = generateLazyCheck(doc, ctx, schema, accessor);\n            break;\n        case \"pipe\":\n            typeAccessor = generatePipeCheck(doc, ctx, schema, accessor);\n            break;\n        case \"custom\":\n            typeAccessor = generateCustomCheck(doc, ctx, schema, accessor);\n            break;\n        case \"transform\":\n            typeAccessor = generateTransformCheck(doc, ctx, schema, accessor);\n            break;\n        case \"catch\":\n            typeAccessor = generateCatchCheck(doc, ctx, schema, accessor);\n            break;\n        default: {\n            void type;\n            throw new ZodCompileUnsupportedError(`schema type ${type}`);\n        }\n    }\n    // a node that built nothing has no checks to run: not building requires an empty check list\n    if (typeAccessor === null)\n        return null;\n    // Generate checks after the type-specific validation (may transform value)\n    return generateChecks(doc, ctx, schema, typeAccessor);\n}")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                def value_20():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_20()
                    return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d), (state, ))
                value_21 = _roots.keep(value_20())
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_14, value_15, value_16, value_17, value_18, value_19, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l3384_6e52bfec22_6.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l3378_58aed99cc7_0.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l3380_1cb33f4ac3_2.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l3379_48cb190f7e_1.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _roots.keep(_Vector([value_28, value_30, value_34, value_36], 4))
                        local_t2p_l3386_3f66ed46ab_37 = _roots.bind(_Cell(value_37))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_39 = _roots.keep(local_t2p_l3386_3f66ed46ab_37)
                    value_40 = value_39
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell("generateCheck")
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(True)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_24, value_26, value_41, value_42, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_45)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_47 = local_t2p_l3384_6e52bfec22_6.get()
                        local_t2p_l3387_ae16cd964f_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l3387_ae16cd964f_47)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l3387_ae16cd964f_47
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = "write"
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_50, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l3388_65cb7297a8_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l3388_65cb7297a8_54)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_56 = local_t2p_l3387_ae16cd964f_47
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l3388_65cb7297a8_54
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_57, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l3389_fb5bc52b41_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l3389_fb5bc52b41_60)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = local_t2p_l3389_fb5bc52b41_60
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l3387_ae16cd964f_47
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l3388_65cb7297a8_54
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_68 = "return "
                            value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = local_t2p_l3385_0b80a254b6_10
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = ";"
                            value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_76, value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_70, value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = _roots.keep(_Vector([value_83], 1))
                            local_t2p_l3390_22cc3b2b6c_84 = _roots.bind(_Cell(value_84))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_86 = _roots.keep(local_t2p_l3390_22cc3b2b6c_84)
                        value_87 = value_86
                    value_88 = _Cell(value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_63, value_65, value_67, value_88)
                    _stmt_stack[-1].append(value_89)
                    value_90 = value_89
            except (_Return, _Thrown) as _stmt_error:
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
                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_91)
                return value_91
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a518184216 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a518184216(state, local_t2p_l3644_6c97c1463e_0, local_t2p_l3645_6f77e07672_1, local_t2p_l3646_44624b2281_2, local_t2p_l3647_1bed75e947_3, local_t2p_l3648_a174e131e7_4, local_t2p_l3649_ec9a710ef4_5, local_t2p_l3650_c51fcd0a87_6, local_t2p_l3651_f4f1aec9b2_7, local_t2p_l3652_5680101a34_8):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a518184216"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a518184216, unit_b33c606c9e38, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a518184216:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a518184216 = True
    with state._heap.frame(state, (local_t2p_l3644_6c97c1463e_0, local_t2p_l3645_6f77e07672_1, local_t2p_l3646_44624b2281_2, local_t2p_l3647_1bed75e947_3, local_t2p_l3648_a174e131e7_4, local_t2p_l3649_ec9a710ef4_5, local_t2p_l3650_c51fcd0a87_6, local_t2p_l3651_f4f1aec9b2_7, local_t2p_l3652_5680101a34_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l3644_6c97c1463e_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3645_6f77e07672_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3646_44624b2281_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3647_1bed75e947_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l3648_a174e131e7_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l3652_5680101a34_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l3649_ec9a710ef4_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l3650_c51fcd0a87_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l3652_5680101a34_8.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(0.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_4779b6b636(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ea861b0e1e = False
def fn____npm_cache_packages_e149b34141797f1bdf_ea861b0e1e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ea861b0e1e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ea861b0e1e, unit_2fd2b32da27f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ea861b0e1e:
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ea861b0e1e = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e940a98acd.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
