# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_7a7feb24b1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7a7feb24b1(state, local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, local_t2p_l55_88de113ff7_2, local_t2p_l56_3eec12e389_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7a7feb24b1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7a7feb24b1, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b4c1e60142c7, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7a7feb24b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_b as unit_b4c1e60142c7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7a7feb24b1 = True
    with state._heap.frame(state, (local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, local_t2p_l55_88de113ff7_2, local_t2p_l56_3eec12e389_3,)) as _roots:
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
                local_t2p_l57_b6d032597d_7 = value_7
                _roots.scopes[-1].append(local_t2p_l57_b6d032597d_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l57_b6d032597d_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l56_3eec12e389_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("_zod")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("def")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_20 = local_t2p_l57_b6d032597d_7
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("type")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_23, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = "pipe"
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_26, value_29)
                        value_31 = value_30
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l58_6c79e4146d_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = local_t2p_l58_6c79e4146d_32
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_35)
                    if value_36:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_38 = local_t2p_l57_b6d032597d_7
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell("in")
                                _stmt_stack[-1].append(value_42)
                                value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_41, value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell("_zod")
                                _stmt_stack[-1].append(value_45)
                                value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_44, value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell("traits")
                                _stmt_stack[-1].append(value_48)
                                value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_47, value_48)
                                _stmt_stack[-1].append(value_49)
                                local_t2p_l59_1390630493_49 = value_49
                                _roots.scopes[-1].append(local_t2p_l59_1390630493_49)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_51 = local_t2p_l59_1390630493_49
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = "has"
                                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                                _stmt_stack[-1].append(value_54)
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_52, value_55)
                                _stmt_stack[-1].append(value_56)
                                local_t2p_l60_9f8a8b22eb_56 = value_56
                                _roots.scopes[-1].append(local_t2p_l60_9f8a8b22eb_56)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_58 = local_t2p_l59_1390630493_49
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = local_t2p_l60_9f8a8b22eb_56
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_59, value_61)
                                _stmt_stack[-1].append(value_62)
                                local_t2p_l61_2f58a2b6a6_62 = value_62
                                _roots.scopes[-1].append(local_t2p_l61_2f58a2b6a6_62)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_64 = local_t2p_l61_2f58a2b6a6_62
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = local_t2p_l59_1390630493_49
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = local_t2p_l60_9f8a8b22eb_56
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            with _roots.heap.scope_context:
                                try:
                                    value_70 = "$ZodTransform"
                                    value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
                                    value_72 = _Cell(value_71)
                                    value_73 = _Vector([value_72], 1)
                                    local_t2p_l62_b3013a9588_73 = _roots.bind(_Cell(value_73))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_75 = _roots.keep(local_t2p_l62_b3013a9588_73)
                                value_76 = value_75
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_65, value_67, value_69, value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = value_78
                        value_37 = value_79
                    else:
                        value_80 = local_t2p_l58_6c79e4146d_32
                        value_37 = value_80
                    value_81 = _roots.keep(value_37)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_82)
                if value_83:
                    _stmt_stack.append([])
                    try:
                        value_84 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_json_schema_processors_js:15374")
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell("inputOptin")
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(1.0)
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell("function inputOptin(schema) {\n    const def = schema._zod.def;\n    if (def.type === \"pipe\" && def.in._zod.traits.has(\"$ZodTransform\")) {\n        return inputOptin(def.out);\n    }\n    if (def.type === \"catch\") {\n        return inputOptin(def.innerType);\n    }\n    return schema._zod.optin;\n}")
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(True)
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(True)
                        _stmt_stack[-1].append(value_89)
                        def value_90():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_bd6fe2e23d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_90()
                            return _Function(unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_bd6fe2e23d, invoke, clone, state._function_code(unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_bd6fe2e23d), (state, ))
                        value_91 = _roots.keep(value_90())
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_84, value_85, value_86, value_87, value_88, value_89, value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_97 = local_t2p_l57_b6d032597d_7
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = _Cell(value_99)
                                _stmt_stack[-1].append(value_100)
                                value_101 = _Cell("out")
                                _stmt_stack[-1].append(value_101)
                                value_102 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_100, value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = _roots.keep(_Vector([value_103], 1))
                                local_t2p_l63_db453540ac_104 = _roots.bind(_Cell(value_104))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_106 = _roots.keep(local_t2p_l63_db453540ac_104)
                            value_107 = value_106
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell("inputOptin")
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(True)
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_94, value_96, value_108, value_109, value_110)
                        _stmt_stack[-1].append(value_111)
                        _roots.operands[0].append(value_111)
                        return value_111
                    except (_Return, _Thrown) as _stmt_error:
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
                value_112 = local_t2p_l57_b6d032597d_7
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell("type")
                _stmt_stack[-1].append(value_116)
                value_117 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_115, value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = "catch"
                value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_119,))
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_118, value_121)
                value_123 = value_122
                value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_123,))
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_125)
                if value_126:
                    _stmt_stack.append([])
                    try:
                        value_127 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_json_schema_processors_js:15374")
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell("inputOptin")
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(1.0)
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell("function inputOptin(schema) {\n    const def = schema._zod.def;\n    if (def.type === \"pipe\" && def.in._zod.traits.has(\"$ZodTransform\")) {\n        return inputOptin(def.out);\n    }\n    if (def.type === \"catch\") {\n        return inputOptin(def.innerType);\n    }\n    return schema._zod.optin;\n}")
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(True)
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell(True)
                        _stmt_stack[-1].append(value_132)
                        def value_133():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_bd6fe2e23d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_133()
                            return _Function(unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_bd6fe2e23d, invoke, clone, state._function_code(unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_bd6fe2e23d), (state, ))
                        value_134 = _roots.keep(value_133())
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_127, value_128, value_129, value_130, value_131, value_132, value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_140 = local_t2p_l57_b6d032597d_7
                                value_141 = _Cell(value_140)
                                _stmt_stack[-1].append(value_141)
                                value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_141)
                                _stmt_stack[-1].append(value_142)
                                value_143 = _Cell(value_142)
                                _stmt_stack[-1].append(value_143)
                                value_144 = _Cell("innerType")
                                _stmt_stack[-1].append(value_144)
                                value_145 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_143, value_144)
                                _stmt_stack[-1].append(value_145)
                                value_146 = _Cell(value_145)
                                _stmt_stack[-1].append(value_146)
                                value_147 = _roots.keep(_Vector([value_146], 1))
                                local_t2p_l64_adcd6ff785_147 = _roots.bind(_Cell(value_147))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_149 = _roots.keep(local_t2p_l64_adcd6ff785_147)
                            value_150 = value_149
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell("inputOptin")
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell(True)
                        _stmt_stack[-1].append(value_153)
                        value_154 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_137, value_139, value_151, value_152, value_153)
                        _stmt_stack[-1].append(value_154)
                        _roots.operands[0].append(value_154)
                        return value_154
                    except (_Return, _Thrown) as _stmt_error:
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
                value_155 = local_t2p_l56_3eec12e389_3.get()
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell("_zod")
                _stmt_stack[-1].append(value_157)
                value_158 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_156, value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell("optin")
                _stmt_stack[-1].append(value_160)
                value_161 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_159, value_160)
                _stmt_stack[-1].append(value_161)
                _roots.operands[0].append(value_161)
                return value_161
            except (_Return, _Thrown) as _stmt_error:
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
                value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_162)
                return value_162
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_db5bee61f8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_db5bee61f8(state, local_t2p_l267_652bd99482_0, local_t2p_l268_7121389634_1, local_t2p_l269_2fffba3d24_2, local_t2p_l270_e75ef8568a_3, local_t2p_l271_bf8de92c10_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_db5bee61f8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_db5bee61f8, unit_0ff292b212bb, unit_1cd8e40752bf, unit_232313f05355, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_db5bee61f8:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_db5bee61f8 = True
    with state._heap.frame(state, (local_t2p_l267_652bd99482_0, local_t2p_l268_7121389634_1, local_t2p_l269_2fffba3d24_2, local_t2p_l270_e75ef8568a_3, local_t2p_l271_bf8de92c10_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("ctx")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l272_de3e04135b_8 = value_8
                _roots.scopes[-1].append(local_t2p_l272_de3e04135b_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l270_e75ef8568a_3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = "_idmap"
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_11, value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_18)
                if value_19:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_20 = _Cell("registry")
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(False)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                            _stmt_stack[-1].append(value_22)
                            local_t2p_l273_599ca134c8_22 = value_22
                            _roots.scopes[-1].append(local_t2p_l273_599ca134c8_22)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_24 = _Cell("ctx")
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(False)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                            _stmt_stack[-1].append(value_26)
                            local_t2p_l274_814c01004e_26 = _roots.bind(_Cell(value_26))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_28 = _Cell("defs")
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(False)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_28, value_29)
                            _stmt_stack[-1].append(value_30)
                            local_t2p_l275_13f950b6f8_30 = _roots.bind(_Cell(value_30))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_32 = _Cell("schemas")
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(False)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_32, value_33)
                            _stmt_stack[-1].append(value_34)
                            local_t2p_l276_55f02fefb6_34 = _roots.bind(_Cell(value_34))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_36 = _Cell("external")
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(False)
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_36, value_37)
                            _stmt_stack[-1].append(value_38)
                            local_t2p_l277_0aa4415d08_38 = value_38
                            _roots.scopes[-1].append(local_t2p_l277_0aa4415d08_38)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_40 = local_t2p_l273_599ca134c8_22
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = local_t2p_l270_e75ef8568a_3.get()
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_41, value_43)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_45 = local_t2p_l274_814c01004e_26.get()
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell("initializeContext")
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell("initializeContext")
                            _stmt_stack[-1].append(value_50)
                            value_51 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_48, value_49, value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_55 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_55)
                                            local_t2p_l278_ed361bf816_55 = value_55
                                            _roots.scopes[-1].append(local_t2p_l278_ed361bf816_55)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_57 = local_t2p_l278_ed361bf816_55
                                            value_58 = _Cell(value_57)
                                            _stmt_stack[-1].append(value_58)
                                            value_59 = local_t2p_l271_bf8de92c10_4.get()
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = _Cell(value_59)
                                            _stmt_stack[-1].append(value_60)
                                            value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_58, value_60)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_62 = local_t2p_l278_ed361bf816_55
                                            value_63 = _Cell(value_62)
                                            _stmt_stack[-1].append(value_63)
                                            value_64 = _Cell("processors")
                                            _stmt_stack[-1].append(value_64)
                                            value_65 = state.global____npm_cache_packages_e149b34141797f1bdf_9d08c8f596.get()
                                            _stmt_stack[-1].append(value_65)
                                            value_66 = _Cell(value_65)
                                            _stmt_stack[-1].append(value_66)
                                            value_67 = _Cell("allProcessors")
                                            _stmt_stack[-1].append(value_67)
                                            value_68 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_66, value_67)
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = _Cell(value_68)
                                            _stmt_stack[-1].append(value_69)
                                            value_70 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_63, value_64, value_69)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_71 = local_t2p_l278_ed361bf816_55
                                        value_72 = value_71
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _roots.keep(_Vector([value_73], 1))
                                    local_t2p_l279_6d31a1df08_74 = _roots.bind(_Cell(value_74))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_76 = _roots.keep(local_t2p_l279_6d31a1df08_74)
                                value_77 = value_76
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell("initializeContext")
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(True)
                            _stmt_stack[-1].append(value_80)
                            value_81 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_52, value_54, value_78, value_79, value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_46, value_82)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_84 = local_t2p_l275_13f950b6f8_30.get()
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_86 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_86)
                                    local_t2p_l280_ccb2842d97_86 = value_86
                                    _roots.scopes[-1].append(local_t2p_l280_ccb2842d97_86)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_88 = local_t2p_l280_ccb2842d97_86
                                value_89 = value_88
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_85, value_90)
                        except (_Return, _Thrown) as _stmt_error:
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
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_92 = local_t2p_l273_599ca134c8_22
                                            value_93 = _Cell(value_92)
                                            _stmt_stack[-1].append(value_93)
                                            value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_93)
                                            _stmt_stack[-1].append(value_94)
                                            value_95 = _Cell(value_94)
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = _Cell("_idmap")
                                            _stmt_stack[-1].append(value_96)
                                            value_97 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_95, value_96)
                                            _stmt_stack[-1].append(value_97)
                                            local_t2p_l281_864fd093f5_97 = value_97
                                            _roots.scopes[-1].append(local_t2p_l281_864fd093f5_97)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_99 = local_t2p_l281_864fd093f5_97
                                            value_100 = _Cell(value_99)
                                            _stmt_stack[-1].append(value_100)
                                            value_101 = "entries"
                                            value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
                                            _stmt_stack[-1].append(value_102)
                                            value_103 = _Cell(value_102)
                                            _stmt_stack[-1].append(value_103)
                                            value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_100, value_103)
                                            _stmt_stack[-1].append(value_104)
                                            local_t2p_l282_eccd916f33_104 = value_104
                                            _roots.scopes[-1].append(local_t2p_l282_eccd916f33_104)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_106 = local_t2p_l281_864fd093f5_97
                                            value_107 = _Cell(value_106)
                                            _stmt_stack[-1].append(value_107)
                                            value_108 = local_t2p_l282_eccd916f33_104
                                            value_109 = _Cell(value_108)
                                            _stmt_stack[-1].append(value_109)
                                            value_110 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_107, value_109)
                                            _stmt_stack[-1].append(value_110)
                                            local_t2p_l283_a60f7df81f_110 = value_110
                                            _roots.scopes[-1].append(local_t2p_l283_a60f7df81f_110)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_112 = local_t2p_l283_a60f7df81f_110
                                        value_113 = _Cell(value_112)
                                        _stmt_stack[-1].append(value_113)
                                        value_114 = local_t2p_l281_864fd093f5_97
                                        value_115 = _Cell(value_114)
                                        _stmt_stack[-1].append(value_115)
                                        value_116 = local_t2p_l282_eccd916f33_104
                                        value_117 = _Cell(value_116)
                                        _stmt_stack[-1].append(value_117)
                                        def value_118():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_119 = _Vector([], 0)
                                                    local_t2p_l284_dfa7d30a39_119 = _roots.bind(_Cell(value_119))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_121 = _roots.keep(local_t2p_l284_dfa7d30a39_119)
                                                value_122 = value_121
                                            return value_122
                                        value_123 = _roots.keep(value_118())
                                        value_124 = _Cell(value_123)
                                        _stmt_stack[-1].append(value_124)
                                        value_125 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_113, value_115, value_117, value_124)
                                        _stmt_stack[-1].append(value_125)
                                        value_126 = value_125
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_127)
                                    _stmt_stack[-1].append(value_128)
                                    local_t2p_l285_2425caa580_128 = _roots.bind(_Cell(value_128))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_130 = local_t2p_l285_2425caa580_128.get()
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_131, value_132)
                                    local_t2p_l286_8dc26dbca8_133 = value_133
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_135 = None
                                    try:
                                        try:
                                            def value_137():
                                                nonlocal local_t2p_l286_8dc26dbca8_133
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_138 = local_t2p_l286_8dc26dbca8_133
                                                            value_139 = value_138 >= 0.0
                                                            value_140 = value_139
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_140:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_141 = local_t2p_l285_2425caa580_128.get()
                                                                    _stmt_stack[-1].append(value_141)
                                                                    value_142 = _Cell(value_141)
                                                                    _stmt_stack[-1].append(value_142)
                                                                    value_143 = local_t2p_l286_8dc26dbca8_133
                                                                    value_144 = _Cell(value_143)
                                                                    _stmt_stack[-1].append(value_144)
                                                                    value_145 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_142, value_144)
                                                                    _stmt_stack[-1].append(value_145)
                                                                    local_t2p_l287_01dde00aec_145 = value_145
                                                                    _roots.scopes[-1].append(local_t2p_l287_01dde00aec_145)
                                                                with _roots.heap.statement_context:
                                                                    value_147 = _Cell("_")
                                                                    _stmt_stack[-1].append(value_147)
                                                                    value_148 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_148)
                                                                    value_149 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_147, value_148)
                                                                    _stmt_stack[-1].append(value_149)
                                                                    local_t2p_l288_8122bdc4d3_149 = value_149
                                                                    _roots.scopes[-1].append(local_t2p_l288_8122bdc4d3_149)
                                                                with _roots.heap.statement_context:
                                                                    value_151 = _Cell("schema")
                                                                    _stmt_stack[-1].append(value_151)
                                                                    value_152 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_152)
                                                                    value_153 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_151, value_152)
                                                                    _stmt_stack[-1].append(value_153)
                                                                    local_t2p_l289_4cb4af9464_153 = value_153
                                                                    _roots.scopes[-1].append(local_t2p_l289_4cb4af9464_153)
                                                                with _roots.heap.statement_context:
                                                                    value_155 = local_t2p_l287_01dde00aec_145
                                                                    value_156 = _Cell(value_155)
                                                                    _stmt_stack[-1].append(value_156)
                                                                    value_157 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_156)
                                                                    _stmt_stack[-1].append(value_157)
                                                                    local_t2p_l290_3751000242_157 = _roots.bind(_Cell(value_157))
                                                                with _roots.heap.statement_context:
                                                                    value_159 = local_t2p_l288_8122bdc4d3_149
                                                                    value_160 = _Cell(value_159)
                                                                    _stmt_stack[-1].append(value_160)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            local_t2p_l291_5809a249c8_160 = _roots.bind(_Cell(None, False))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_162 = None
                                                                            try:
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_164 = local_t2p_l290_3751000242_157.get()
                                                                                        _stmt_stack[-1].append(value_164)
                                                                                        value_165 = _Cell(value_164)
                                                                                        _stmt_stack[-1].append(value_165)
                                                                                        value_166 = _Cell(0.0)
                                                                                        _stmt_stack[-1].append(value_166)
                                                                                        value_167 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_165, value_166)
                                                                                        _stmt_stack[-1].append(value_167)
                                                                                        local_t2p_l291_5809a249c8_160.value = value_167
                                                                                except _Thrown as value_163:
                                                                                    if value_163.type_key == "_exception_e18b50ad06c684":
                                                                                        with _roots.heap.scope_context:
                                                                                            local_t2p_l292_88a9b18506_167 = _roots.bind(_Cell(value_163.value))
                                                                                            with _roots.heap.statement_context:
                                                                                                value_169 = None
                                                                                                try:
                                                                                                    try:
                                                                                                        def value_171():
                                                                                                            nonlocal local_t2p_l286_8dc26dbca8_133
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_172 = None
                                                                                                                try:
                                                                                                                    try:
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_174 = local_t2p_l290_3751000242_157.get()
                                                                                                                            _stmt_stack[-1].append(value_174)
                                                                                                                            value_175 = _Cell(value_174)
                                                                                                                            _stmt_stack[-1].append(value_175)
                                                                                                                            value_176 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_175)
                                                                                                                    except _Thrown as value_173:
                                                                                                                        if value_173.type_key == "_exception_e18b50ad06c684":
                                                                                                                            with _roots.heap.scope_context:
                                                                                                                                local_t2p_l293_f687b2b006_176 = _roots.bind(_Cell(value_173.value))
                                                                                                                        else:
                                                                                                                            raise
                                                                                                                except BaseException as value_173:
                                                                                                                    value_172 = value_173
                                                                                                                if not isinstance(value_172, (_Exit, _Abort)):
                                                                                                                    try:
                                                                                                                        with _Unwinding(state, value_172):
                                                                                                                            pass
                                                                                                                    except BaseException as value_173:
                                                                                                                        value_172 = value_173
                                                                                                                if value_172 is not None:
                                                                                                                    raise value_172
                                                                                                        value_171()
                                                                                                    except _Thrown as value_170:
                                                                                                        if value_170.type_key == "_exception_e18b50ad06c684":
                                                                                                            with _roots.heap.scope_context:
                                                                                                                local_t2p_l294_45012bf809_177 = _roots.bind(_Cell(value_170.value))
                                                                                                        else:
                                                                                                            raise
                                                                                                except BaseException as value_170:
                                                                                                    value_169 = value_170
                                                                                                if not isinstance(value_169, (_Exit, _Abort)):
                                                                                                    try:
                                                                                                        with _Unwinding(state, value_169):
                                                                                                            pass
                                                                                                    except BaseException as value_170:
                                                                                                        value_169 = value_170
                                                                                                if value_169 is not None:
                                                                                                    raise value_169
                                                                                            with _roots.heap.statement_context:
                                                                                                value_179 = local_t2p_l292_88a9b18506_167.get()
                                                                                                _stmt_stack[-1].append(value_179)
                                                                                                raise _Thrown("_exception_e18b50ad06c684", value_179, True)
                                                                                    else:
                                                                                        raise
                                                                            except BaseException as value_163:
                                                                                value_162 = value_163
                                                                            if not isinstance(value_162, (_Exit, _Abort)):
                                                                                try:
                                                                                    with _Unwinding(state, value_162):
                                                                                        pass
                                                                                except BaseException as value_163:
                                                                                    value_162 = value_163
                                                                            if value_162 is not None:
                                                                                raise value_162
                                                                        value_180 = local_t2p_l291_5809a249c8_160.get()
                                                                        _stmt_stack[-1].append(value_180)
                                                                        value_181 = value_180
                                                                    value_182 = _Cell(value_181)
                                                                    _stmt_stack[-1].append(value_182)
                                                                    value_183 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_160, value_182)
                                                                with _roots.heap.statement_context:
                                                                    value_184 = local_t2p_l289_4cb4af9464_153
                                                                    value_185 = _Cell(value_184)
                                                                    _stmt_stack[-1].append(value_185)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            local_t2p_l295_2000fa4f39_185 = _roots.bind(_Cell(None, False))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_187 = None
                                                                            try:
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_189 = local_t2p_l290_3751000242_157.get()
                                                                                        _stmt_stack[-1].append(value_189)
                                                                                        value_190 = _Cell(value_189)
                                                                                        _stmt_stack[-1].append(value_190)
                                                                                        value_191 = _Cell(1.0)
                                                                                        _stmt_stack[-1].append(value_191)
                                                                                        value_192 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_190, value_191)
                                                                                        _stmt_stack[-1].append(value_192)
                                                                                        local_t2p_l295_2000fa4f39_185.value = value_192
                                                                                except _Thrown as value_188:
                                                                                    if value_188.type_key == "_exception_e18b50ad06c684":
                                                                                        with _roots.heap.scope_context:
                                                                                            local_t2p_l296_e9b6d1fa5b_192 = _roots.bind(_Cell(value_188.value))
                                                                                            with _roots.heap.statement_context:
                                                                                                value_194 = None
                                                                                                try:
                                                                                                    try:
                                                                                                        def value_196():
                                                                                                            nonlocal local_t2p_l286_8dc26dbca8_133
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_197 = None
                                                                                                                try:
                                                                                                                    try:
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_199 = local_t2p_l290_3751000242_157.get()
                                                                                                                            _stmt_stack[-1].append(value_199)
                                                                                                                            value_200 = _Cell(value_199)
                                                                                                                            _stmt_stack[-1].append(value_200)
                                                                                                                            value_201 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_200)
                                                                                                                    except _Thrown as value_198:
                                                                                                                        if value_198.type_key == "_exception_e18b50ad06c684":
                                                                                                                            with _roots.heap.scope_context:
                                                                                                                                local_t2p_l297_2848b409cc_201 = _roots.bind(_Cell(value_198.value))
                                                                                                                        else:
                                                                                                                            raise
                                                                                                                except BaseException as value_198:
                                                                                                                    value_197 = value_198
                                                                                                                if not isinstance(value_197, (_Exit, _Abort)):
                                                                                                                    try:
                                                                                                                        with _Unwinding(state, value_197):
                                                                                                                            pass
                                                                                                                    except BaseException as value_198:
                                                                                                                        value_197 = value_198
                                                                                                                if value_197 is not None:
                                                                                                                    raise value_197
                                                                                                        value_196()
                                                                                                    except _Thrown as value_195:
                                                                                                        if value_195.type_key == "_exception_e18b50ad06c684":
                                                                                                            with _roots.heap.scope_context:
                                                                                                                local_t2p_l298_485020c907_202 = _roots.bind(_Cell(value_195.value))
                                                                                                        else:
                                                                                                            raise
                                                                                                except BaseException as value_195:
                                                                                                    value_194 = value_195
                                                                                                if not isinstance(value_194, (_Exit, _Abort)):
                                                                                                    try:
                                                                                                        with _Unwinding(state, value_194):
                                                                                                            pass
                                                                                                    except BaseException as value_195:
                                                                                                        value_194 = value_195
                                                                                                if value_194 is not None:
                                                                                                    raise value_194
                                                                                            with _roots.heap.statement_context:
                                                                                                value_204 = local_t2p_l296_e9b6d1fa5b_192.get()
                                                                                                _stmt_stack[-1].append(value_204)
                                                                                                raise _Thrown("_exception_e18b50ad06c684", value_204, True)
                                                                                    else:
                                                                                        raise
                                                                            except BaseException as value_188:
                                                                                value_187 = value_188
                                                                            if not isinstance(value_187, (_Exit, _Abort)):
                                                                                try:
                                                                                    with _Unwinding(state, value_187):
                                                                                        pass
                                                                                except BaseException as value_188:
                                                                                    value_187 = value_188
                                                                            if value_187 is not None:
                                                                                raise value_187
                                                                        value_205 = local_t2p_l295_2000fa4f39_185.get()
                                                                        _stmt_stack[-1].append(value_205)
                                                                        value_206 = value_205
                                                                    value_207 = _Cell(value_206)
                                                                    _stmt_stack[-1].append(value_207)
                                                                    value_208 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_185, value_207)
                                                                with _roots.heap.statement_context:
                                                                    value_209 = local_t2p_l290_3751000242_157.get()
                                                                    _stmt_stack[-1].append(value_209)
                                                                    value_210 = _Cell(value_209)
                                                                    _stmt_stack[-1].append(value_210)
                                                                    value_211 = _Cell(2.0)
                                                                    _stmt_stack[-1].append(value_211)
                                                                    value_212 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_210, value_211)
                                                                with _roots.heap.statement_context:
                                                                    value_213 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                                                                    _stmt_stack[-1].append(value_213)
                                                                    value_214 = _Cell(value_213)
                                                                    _stmt_stack[-1].append(value_214)
                                                                    value_215 = _Cell("processSchema")
                                                                    _stmt_stack[-1].append(value_215)
                                                                    value_216 = _Cell("processSchema")
                                                                    _stmt_stack[-1].append(value_216)
                                                                    value_217 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_214, value_215, value_216)
                                                                    _stmt_stack[-1].append(value_217)
                                                                    value_218 = _Cell(value_217)
                                                                    _stmt_stack[-1].append(value_218)
                                                                    value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_219)
                                                                    value_220 = _Cell(value_219)
                                                                    _stmt_stack[-1].append(value_220)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_221 = local_t2p_l289_4cb4af9464_153
                                                                            value_222 = _Cell(value_221)
                                                                            _stmt_stack[-1].append(value_222)
                                                                            value_223 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_222)
                                                                            _stmt_stack[-1].append(value_223)
                                                                            value_224 = _Cell(value_223)
                                                                            _stmt_stack[-1].append(value_224)
                                                                            value_225 = local_t2p_l274_814c01004e_26.get()
                                                                            _stmt_stack[-1].append(value_225)
                                                                            value_226 = _Cell(value_225)
                                                                            _stmt_stack[-1].append(value_226)
                                                                            value_227 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_226)
                                                                            _stmt_stack[-1].append(value_227)
                                                                            value_228 = _Cell(value_227)
                                                                            _stmt_stack[-1].append(value_228)
                                                                            value_229 = _roots.keep(_Vector([value_224, value_228], 2))
                                                                            local_t2p_l299_75376850f1_229 = _roots.bind(_Cell(value_229))
                                                                        value_231 = _roots.keep(local_t2p_l299_75376850f1_229)
                                                                        value_232 = value_231
                                                                    value_233 = _Cell(value_232)
                                                                    _stmt_stack[-1].append(value_233)
                                                                    value_234 = _Cell("processSchema")
                                                                    _stmt_stack[-1].append(value_234)
                                                                    value_235 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_235)
                                                                    value_236 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_218, value_220, value_233, value_234, value_235)
                                                                    _stmt_stack[-1].append(value_236)
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_237 = local_t2p_l285_2425caa580_128.get()
                                                                _stmt_stack[-1].append(value_237)
                                                                value_238 = _Cell(value_237)
                                                                _stmt_stack[-1].append(value_238)
                                                                value_239 = local_t2p_l286_8dc26dbca8_133
                                                                value_240 = value_239 + 1.0
                                                                value_241 = _Cell(value_240)
                                                                _stmt_stack[-1].append(value_241)
                                                                value_242 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_238, value_241)
                                                                local_t2p_l286_8dc26dbca8_133 = value_242
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_137()
                                        except _Thrown as value_136:
                                            if value_136.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l300_5837fcac6d_242 = _roots.bind(_Cell(value_136.value))
                                                    with _roots.heap.statement_context:
                                                        value_244 = None
                                                        try:
                                                            try:
                                                                def value_246():
                                                                    nonlocal local_t2p_l286_8dc26dbca8_133
                                                                    with _roots.heap.statement_context:
                                                                        value_247 = local_t2p_l285_2425caa580_128.get()
                                                                        _stmt_stack[-1].append(value_247)
                                                                        value_248 = _Cell(value_247)
                                                                        _stmt_stack[-1].append(value_248)
                                                                        value_249 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_248)
                                                                value_246()
                                                            except _Thrown as value_245:
                                                                if value_245.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l301_ffbfeb1fe0_249 = _roots.bind(_Cell(value_245.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_245:
                                                            value_244 = value_245
                                                        if not isinstance(value_244, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_244):
                                                                    pass
                                                            except BaseException as value_245:
                                                                value_244 = value_245
                                                        if value_244 is not None:
                                                            raise value_244
                                                    with _roots.heap.statement_context:
                                                        value_251 = local_t2p_l300_5837fcac6d_242.get()
                                                        _stmt_stack[-1].append(value_251)
                                                        raise _Thrown("_exception_e18b50ad06c684", value_251, True)
                                            else:
                                                raise
                                    except BaseException as value_136:
                                        value_135 = value_136
                                    if not isinstance(value_135, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_135):
                                                def value_252():
                                                    nonlocal local_t2p_l286_8dc26dbca8_133
                                                    with _roots.heap.statement_context:
                                                        value_253 = local_t2p_l285_2425caa580_128.get()
                                                        _stmt_stack[-1].append(value_253)
                                                        value_254 = _Cell(value_253)
                                                        _stmt_stack[-1].append(value_254)
                                                        value_255 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_254)
                                                value_252()
                                        except BaseException as value_136:
                                            value_135 = value_136
                                    if value_135 is not None:
                                        raise value_135
                        _stmt_stack.append([])
                        try:
                            value_256 = local_t2p_l276_55f02fefb6_34.get()
                            _stmt_stack[-1].append(value_256)
                            value_257 = _Cell(value_256)
                            _stmt_stack[-1].append(value_257)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_258 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_258)
                                    local_t2p_l302_10e8864d93_258 = value_258
                                    _roots.scopes[-1].append(local_t2p_l302_10e8864d93_258)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_260 = local_t2p_l302_10e8864d93_258
                                value_261 = value_260
                            value_262 = _Cell(value_261)
                            _stmt_stack[-1].append(value_262)
                            value_263 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_257, value_262)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_264 = local_t2p_l277_0aa4415d08_38
                            value_265 = _Cell(value_264)
                            _stmt_stack[-1].append(value_265)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_266 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_266)
                                    local_t2p_l303_3e82642130_266 = value_266
                                    _roots.scopes[-1].append(local_t2p_l303_3e82642130_266)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_268 = local_t2p_l303_3e82642130_266
                                    value_269 = _Cell(value_268)
                                    _stmt_stack[-1].append(value_269)
                                    value_270 = _Cell("registry")
                                    _stmt_stack[-1].append(value_270)
                                    value_271 = local_t2p_l273_599ca134c8_22
                                    value_272 = _Cell(value_271)
                                    _stmt_stack[-1].append(value_272)
                                    value_273 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_272)
                                    _stmt_stack[-1].append(value_273)
                                    value_274 = _Cell(value_273)
                                    _stmt_stack[-1].append(value_274)
                                    value_275 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_269, value_270, value_274)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_276 = local_t2p_l303_3e82642130_266
                                    value_277 = _Cell(value_276)
                                    _stmt_stack[-1].append(value_277)
                                    value_278 = _Cell("uri")
                                    _stmt_stack[-1].append(value_278)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_279 = local_t2p_l271_bf8de92c10_4.get()
                                            local_t2p_l304_f7bf752b09_279 = value_279
                                            _roots.scopes[-1].append(local_t2p_l304_f7bf752b09_279)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_281 = local_t2p_l304_f7bf752b09_279
                                        value_282 = value_281.tag
                                        value_283 = value_282 == 0
                                        value_284 = value_283
                                        if not value_283:
                                            value_285 = local_t2p_l304_f7bf752b09_279
                                            value_286 = value_285.tag
                                            value_287 = value_286 == 1
                                            value_284 = value_287
                                        if value_284:
                                            value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_289)
                                            value_288 = value_289
                                        else:
                                            value_290 = local_t2p_l304_f7bf752b09_279
                                            value_291 = _Cell(value_290)
                                            _stmt_stack[-1].append(value_291)
                                            value_292 = _Cell("uri")
                                            _stmt_stack[-1].append(value_292)
                                            value_293 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_291, value_292)
                                            _stmt_stack[-1].append(value_293)
                                            value_288 = value_293
                                        value_294 = _roots.keep(value_288)
                                    value_295 = _Cell(value_294)
                                    _stmt_stack[-1].append(value_295)
                                    value_296 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_277, value_278, value_295)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_297 = local_t2p_l303_3e82642130_266
                                    value_298 = _Cell(value_297)
                                    _stmt_stack[-1].append(value_298)
                                    value_299 = _Cell("defs")
                                    _stmt_stack[-1].append(value_299)
                                    value_300 = local_t2p_l275_13f950b6f8_30.get()
                                    _stmt_stack[-1].append(value_300)
                                    value_301 = _Cell(value_300)
                                    _stmt_stack[-1].append(value_301)
                                    value_302 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_301)
                                    _stmt_stack[-1].append(value_302)
                                    value_303 = _Cell(value_302)
                                    _stmt_stack[-1].append(value_303)
                                    value_304 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_298, value_299, value_303)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_305 = local_t2p_l303_3e82642130_266
                                value_306 = value_305
                            value_307 = _Cell(value_306)
                            _stmt_stack[-1].append(value_307)
                            value_308 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_265, value_307)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_309 = local_t2p_l274_814c01004e_26.get()
                                    _stmt_stack[-1].append(value_309)
                                    value_310 = _Cell(value_309)
                                    _stmt_stack[-1].append(value_310)
                                    value_311 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_310)
                                    _stmt_stack[-1].append(value_311)
                                    local_t2p_l305_b60955803d_311 = value_311
                                    _roots.scopes[-1].append(local_t2p_l305_b60955803d_311)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_313 = "external"
                                    value_314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_313,))
                                    local_t2p_l306_e215249c92_314 = value_314
                                    _roots.scopes[-1].append(local_t2p_l306_e215249c92_314)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_316 = local_t2p_l277_0aa4415d08_38
                                        value_317 = _Cell(value_316)
                                        _stmt_stack[-1].append(value_317)
                                        value_318 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_317)
                                        _stmt_stack[-1].append(value_318)
                                        local_t2p_l307_165bfd6498_318 = value_318
                                        _roots.scopes[-1].append(local_t2p_l307_165bfd6498_318)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_320 = local_t2p_l305_b60955803d_311
                                        value_321 = _Cell(value_320)
                                        _stmt_stack[-1].append(value_321)
                                        value_322 = local_t2p_l306_e215249c92_314
                                        value_323 = _Cell(value_322)
                                        _stmt_stack[-1].append(value_323)
                                        value_324 = local_t2p_l307_165bfd6498_318
                                        value_325 = _Cell(value_324)
                                        _stmt_stack[-1].append(value_325)
                                        value_326 = _Cell(True)
                                        _stmt_stack[-1].append(value_326)
                                        value_327 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_321, value_323, value_325, value_326)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_328 = local_t2p_l307_165bfd6498_318
                                    value_329 = value_328
                                value_330 = _roots.keep(value_329)
                        except (_Return, _Thrown) as _stmt_error:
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
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_331 = local_t2p_l273_599ca134c8_22
                                            value_332 = _Cell(value_331)
                                            _stmt_stack[-1].append(value_332)
                                            value_333 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_332)
                                            _stmt_stack[-1].append(value_333)
                                            value_334 = _Cell(value_333)
                                            _stmt_stack[-1].append(value_334)
                                            value_335 = _Cell("_idmap")
                                            _stmt_stack[-1].append(value_335)
                                            value_336 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_334, value_335)
                                            _stmt_stack[-1].append(value_336)
                                            local_t2p_l308_3e54626ab3_336 = value_336
                                            _roots.scopes[-1].append(local_t2p_l308_3e54626ab3_336)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_338 = local_t2p_l308_3e54626ab3_336
                                            value_339 = _Cell(value_338)
                                            _stmt_stack[-1].append(value_339)
                                            value_340 = "entries"
                                            value_341 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_340,))
                                            _stmt_stack[-1].append(value_341)
                                            value_342 = _Cell(value_341)
                                            _stmt_stack[-1].append(value_342)
                                            value_343 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_339, value_342)
                                            _stmt_stack[-1].append(value_343)
                                            local_t2p_l309_1a90556cb8_343 = value_343
                                            _roots.scopes[-1].append(local_t2p_l309_1a90556cb8_343)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_345 = local_t2p_l308_3e54626ab3_336
                                            value_346 = _Cell(value_345)
                                            _stmt_stack[-1].append(value_346)
                                            value_347 = local_t2p_l309_1a90556cb8_343
                                            value_348 = _Cell(value_347)
                                            _stmt_stack[-1].append(value_348)
                                            value_349 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_346, value_348)
                                            _stmt_stack[-1].append(value_349)
                                            local_t2p_l310_3975a271aa_349 = value_349
                                            _roots.scopes[-1].append(local_t2p_l310_3975a271aa_349)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_351 = local_t2p_l310_3975a271aa_349
                                        value_352 = _Cell(value_351)
                                        _stmt_stack[-1].append(value_352)
                                        value_353 = local_t2p_l308_3e54626ab3_336
                                        value_354 = _Cell(value_353)
                                        _stmt_stack[-1].append(value_354)
                                        value_355 = local_t2p_l309_1a90556cb8_343
                                        value_356 = _Cell(value_355)
                                        _stmt_stack[-1].append(value_356)
                                        def value_357():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_358 = _Vector([], 0)
                                                    local_t2p_l311_53ad2dc0e0_358 = _roots.bind(_Cell(value_358))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_360 = _roots.keep(local_t2p_l311_53ad2dc0e0_358)
                                                value_361 = value_360
                                            return value_361
                                        value_362 = _roots.keep(value_357())
                                        value_363 = _Cell(value_362)
                                        _stmt_stack[-1].append(value_363)
                                        value_364 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_352, value_354, value_356, value_363)
                                        _stmt_stack[-1].append(value_364)
                                        value_365 = value_364
                                    value_366 = _Cell(value_365)
                                    _stmt_stack[-1].append(value_366)
                                    value_367 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_366)
                                    _stmt_stack[-1].append(value_367)
                                    local_t2p_l312_ab6f8b126c_367 = _roots.bind(_Cell(value_367))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_369 = local_t2p_l312_ab6f8b126c_367.get()
                                    _stmt_stack[-1].append(value_369)
                                    value_370 = _Cell(value_369)
                                    _stmt_stack[-1].append(value_370)
                                    value_371 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_371)
                                    value_372 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_370, value_371)
                                    local_t2p_l313_f74b5ddcdd_372 = value_372
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_374 = None
                                    try:
                                        try:
                                            def value_376():
                                                nonlocal local_t2p_l313_f74b5ddcdd_372
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_377 = local_t2p_l313_f74b5ddcdd_372
                                                            value_378 = value_377 >= 0.0
                                                            value_379 = value_378
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_379:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_380 = local_t2p_l312_ab6f8b126c_367.get()
                                                                    _stmt_stack[-1].append(value_380)
                                                                    value_381 = _Cell(value_380)
                                                                    _stmt_stack[-1].append(value_381)
                                                                    value_382 = local_t2p_l313_f74b5ddcdd_372
                                                                    value_383 = _Cell(value_382)
                                                                    _stmt_stack[-1].append(value_383)
                                                                    value_384 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_381, value_383)
                                                                    _stmt_stack[-1].append(value_384)
                                                                    local_t2p_l314_1c638b37ab_384 = value_384
                                                                    _roots.scopes[-1].append(local_t2p_l314_1c638b37ab_384)
                                                                with _roots.heap.statement_context:
                                                                    value_386 = _Cell("key")
                                                                    _stmt_stack[-1].append(value_386)
                                                                    value_387 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_387)
                                                                    value_388 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_386, value_387)
                                                                    _stmt_stack[-1].append(value_388)
                                                                    local_t2p_l315_124c45f2b1_388 = value_388
                                                                    _roots.scopes[-1].append(local_t2p_l315_124c45f2b1_388)
                                                                with _roots.heap.statement_context:
                                                                    value_390 = _Cell("schema")
                                                                    _stmt_stack[-1].append(value_390)
                                                                    value_391 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_391)
                                                                    value_392 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_390, value_391)
                                                                    _stmt_stack[-1].append(value_392)
                                                                    local_t2p_l316_152145f1e3_392 = value_392
                                                                    _roots.scopes[-1].append(local_t2p_l316_152145f1e3_392)
                                                                with _roots.heap.statement_context:
                                                                    value_394 = local_t2p_l314_1c638b37ab_384
                                                                    value_395 = _Cell(value_394)
                                                                    _stmt_stack[-1].append(value_395)
                                                                    value_396 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_395)
                                                                    _stmt_stack[-1].append(value_396)
                                                                    local_t2p_l317_421895d534_396 = _roots.bind(_Cell(value_396))
                                                                with _roots.heap.statement_context:
                                                                    value_398 = local_t2p_l315_124c45f2b1_388
                                                                    value_399 = _Cell(value_398)
                                                                    _stmt_stack[-1].append(value_399)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            local_t2p_l318_9016ab678c_399 = _roots.bind(_Cell(None, False))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_401 = None
                                                                            try:
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_403 = local_t2p_l317_421895d534_396.get()
                                                                                        _stmt_stack[-1].append(value_403)
                                                                                        value_404 = _Cell(value_403)
                                                                                        _stmt_stack[-1].append(value_404)
                                                                                        value_405 = _Cell(0.0)
                                                                                        _stmt_stack[-1].append(value_405)
                                                                                        value_406 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_404, value_405)
                                                                                        _stmt_stack[-1].append(value_406)
                                                                                        local_t2p_l318_9016ab678c_399.value = value_406
                                                                                except _Thrown as value_402:
                                                                                    if value_402.type_key == "_exception_e18b50ad06c684":
                                                                                        with _roots.heap.scope_context:
                                                                                            local_t2p_l319_55f9447d0a_406 = _roots.bind(_Cell(value_402.value))
                                                                                            with _roots.heap.statement_context:
                                                                                                value_408 = None
                                                                                                try:
                                                                                                    try:
                                                                                                        def value_410():
                                                                                                            nonlocal local_t2p_l313_f74b5ddcdd_372
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_411 = None
                                                                                                                try:
                                                                                                                    try:
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_413 = local_t2p_l317_421895d534_396.get()
                                                                                                                            _stmt_stack[-1].append(value_413)
                                                                                                                            value_414 = _Cell(value_413)
                                                                                                                            _stmt_stack[-1].append(value_414)
                                                                                                                            value_415 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_414)
                                                                                                                    except _Thrown as value_412:
                                                                                                                        if value_412.type_key == "_exception_e18b50ad06c684":
                                                                                                                            with _roots.heap.scope_context:
                                                                                                                                local_t2p_l320_011cf9de93_415 = _roots.bind(_Cell(value_412.value))
                                                                                                                        else:
                                                                                                                            raise
                                                                                                                except BaseException as value_412:
                                                                                                                    value_411 = value_412
                                                                                                                if not isinstance(value_411, (_Exit, _Abort)):
                                                                                                                    try:
                                                                                                                        with _Unwinding(state, value_411):
                                                                                                                            pass
                                                                                                                    except BaseException as value_412:
                                                                                                                        value_411 = value_412
                                                                                                                if value_411 is not None:
                                                                                                                    raise value_411
                                                                                                        value_410()
                                                                                                    except _Thrown as value_409:
                                                                                                        if value_409.type_key == "_exception_e18b50ad06c684":
                                                                                                            with _roots.heap.scope_context:
                                                                                                                local_t2p_l321_fbd27d887b_416 = _roots.bind(_Cell(value_409.value))
                                                                                                        else:
                                                                                                            raise
                                                                                                except BaseException as value_409:
                                                                                                    value_408 = value_409
                                                                                                if not isinstance(value_408, (_Exit, _Abort)):
                                                                                                    try:
                                                                                                        with _Unwinding(state, value_408):
                                                                                                            pass
                                                                                                    except BaseException as value_409:
                                                                                                        value_408 = value_409
                                                                                                if value_408 is not None:
                                                                                                    raise value_408
                                                                                            with _roots.heap.statement_context:
                                                                                                value_418 = local_t2p_l319_55f9447d0a_406.get()
                                                                                                _stmt_stack[-1].append(value_418)
                                                                                                raise _Thrown("_exception_e18b50ad06c684", value_418, True)
                                                                                    else:
                                                                                        raise
                                                                            except BaseException as value_402:
                                                                                value_401 = value_402
                                                                            if not isinstance(value_401, (_Exit, _Abort)):
                                                                                try:
                                                                                    with _Unwinding(state, value_401):
                                                                                        pass
                                                                                except BaseException as value_402:
                                                                                    value_401 = value_402
                                                                            if value_401 is not None:
                                                                                raise value_401
                                                                        value_419 = local_t2p_l318_9016ab678c_399.get()
                                                                        _stmt_stack[-1].append(value_419)
                                                                        value_420 = value_419
                                                                    value_421 = _Cell(value_420)
                                                                    _stmt_stack[-1].append(value_421)
                                                                    value_422 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_399, value_421)
                                                                with _roots.heap.statement_context:
                                                                    value_423 = local_t2p_l316_152145f1e3_392
                                                                    value_424 = _Cell(value_423)
                                                                    _stmt_stack[-1].append(value_424)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            local_t2p_l322_de35ee4485_424 = _roots.bind(_Cell(None, False))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_426 = None
                                                                            try:
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_428 = local_t2p_l317_421895d534_396.get()
                                                                                        _stmt_stack[-1].append(value_428)
                                                                                        value_429 = _Cell(value_428)
                                                                                        _stmt_stack[-1].append(value_429)
                                                                                        value_430 = _Cell(1.0)
                                                                                        _stmt_stack[-1].append(value_430)
                                                                                        value_431 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_429, value_430)
                                                                                        _stmt_stack[-1].append(value_431)
                                                                                        local_t2p_l322_de35ee4485_424.value = value_431
                                                                                except _Thrown as value_427:
                                                                                    if value_427.type_key == "_exception_e18b50ad06c684":
                                                                                        with _roots.heap.scope_context:
                                                                                            local_t2p_l323_ed570822ba_431 = _roots.bind(_Cell(value_427.value))
                                                                                            with _roots.heap.statement_context:
                                                                                                value_433 = None
                                                                                                try:
                                                                                                    try:
                                                                                                        def value_435():
                                                                                                            nonlocal local_t2p_l313_f74b5ddcdd_372
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_436 = None
                                                                                                                try:
                                                                                                                    try:
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_438 = local_t2p_l317_421895d534_396.get()
                                                                                                                            _stmt_stack[-1].append(value_438)
                                                                                                                            value_439 = _Cell(value_438)
                                                                                                                            _stmt_stack[-1].append(value_439)
                                                                                                                            value_440 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_439)
                                                                                                                    except _Thrown as value_437:
                                                                                                                        if value_437.type_key == "_exception_e18b50ad06c684":
                                                                                                                            with _roots.heap.scope_context:
                                                                                                                                local_t2p_l324_b4cf9a5979_440 = _roots.bind(_Cell(value_437.value))
                                                                                                                        else:
                                                                                                                            raise
                                                                                                                except BaseException as value_437:
                                                                                                                    value_436 = value_437
                                                                                                                if not isinstance(value_436, (_Exit, _Abort)):
                                                                                                                    try:
                                                                                                                        with _Unwinding(state, value_436):
                                                                                                                            pass
                                                                                                                    except BaseException as value_437:
                                                                                                                        value_436 = value_437
                                                                                                                if value_436 is not None:
                                                                                                                    raise value_436
                                                                                                        value_435()
                                                                                                    except _Thrown as value_434:
                                                                                                        if value_434.type_key == "_exception_e18b50ad06c684":
                                                                                                            with _roots.heap.scope_context:
                                                                                                                local_t2p_l325_70cef00322_441 = _roots.bind(_Cell(value_434.value))
                                                                                                        else:
                                                                                                            raise
                                                                                                except BaseException as value_434:
                                                                                                    value_433 = value_434
                                                                                                if not isinstance(value_433, (_Exit, _Abort)):
                                                                                                    try:
                                                                                                        with _Unwinding(state, value_433):
                                                                                                            pass
                                                                                                    except BaseException as value_434:
                                                                                                        value_433 = value_434
                                                                                                if value_433 is not None:
                                                                                                    raise value_433
                                                                                            with _roots.heap.statement_context:
                                                                                                value_443 = local_t2p_l323_ed570822ba_431.get()
                                                                                                _stmt_stack[-1].append(value_443)
                                                                                                raise _Thrown("_exception_e18b50ad06c684", value_443, True)
                                                                                    else:
                                                                                        raise
                                                                            except BaseException as value_427:
                                                                                value_426 = value_427
                                                                            if not isinstance(value_426, (_Exit, _Abort)):
                                                                                try:
                                                                                    with _Unwinding(state, value_426):
                                                                                        pass
                                                                                except BaseException as value_427:
                                                                                    value_426 = value_427
                                                                            if value_426 is not None:
                                                                                raise value_426
                                                                        value_444 = local_t2p_l322_de35ee4485_424.get()
                                                                        _stmt_stack[-1].append(value_444)
                                                                        value_445 = value_444
                                                                    value_446 = _Cell(value_445)
                                                                    _stmt_stack[-1].append(value_446)
                                                                    value_447 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_424, value_446)
                                                                with _roots.heap.statement_context:
                                                                    value_448 = local_t2p_l317_421895d534_396.get()
                                                                    _stmt_stack[-1].append(value_448)
                                                                    value_449 = _Cell(value_448)
                                                                    _stmt_stack[-1].append(value_449)
                                                                    value_450 = _Cell(2.0)
                                                                    _stmt_stack[-1].append(value_450)
                                                                    value_451 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_449, value_450)
                                                                with _roots.heap.statement_context:
                                                                    value_452 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                                                                    _stmt_stack[-1].append(value_452)
                                                                    value_453 = _Cell(value_452)
                                                                    _stmt_stack[-1].append(value_453)
                                                                    value_454 = _Cell("extractDefs")
                                                                    _stmt_stack[-1].append(value_454)
                                                                    value_455 = _Cell("extractDefs")
                                                                    _stmt_stack[-1].append(value_455)
                                                                    value_456 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_453, value_454, value_455)
                                                                    _stmt_stack[-1].append(value_456)
                                                                    value_457 = _Cell(value_456)
                                                                    _stmt_stack[-1].append(value_457)
                                                                    value_458 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_458)
                                                                    value_459 = _Cell(value_458)
                                                                    _stmt_stack[-1].append(value_459)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_460 = local_t2p_l274_814c01004e_26.get()
                                                                            _stmt_stack[-1].append(value_460)
                                                                            value_461 = _Cell(value_460)
                                                                            _stmt_stack[-1].append(value_461)
                                                                            value_462 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_461)
                                                                            _stmt_stack[-1].append(value_462)
                                                                            value_463 = _Cell(value_462)
                                                                            _stmt_stack[-1].append(value_463)
                                                                            value_464 = local_t2p_l316_152145f1e3_392
                                                                            value_465 = _Cell(value_464)
                                                                            _stmt_stack[-1].append(value_465)
                                                                            value_466 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_465)
                                                                            _stmt_stack[-1].append(value_466)
                                                                            value_467 = _Cell(value_466)
                                                                            _stmt_stack[-1].append(value_467)
                                                                            value_468 = _roots.keep(_Vector([value_463, value_467], 2))
                                                                            local_t2p_l326_c078a6d1d4_468 = _roots.bind(_Cell(value_468))
                                                                        value_470 = _roots.keep(local_t2p_l326_c078a6d1d4_468)
                                                                        value_471 = value_470
                                                                    value_472 = _Cell(value_471)
                                                                    _stmt_stack[-1].append(value_472)
                                                                    value_473 = _Cell("extractDefs")
                                                                    _stmt_stack[-1].append(value_473)
                                                                    value_474 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_474)
                                                                    value_475 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_457, value_459, value_472, value_473, value_474)
                                                                    _stmt_stack[-1].append(value_475)
                                                                with _roots.heap.statement_context:
                                                                    value_476 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                    _stmt_stack[-1].append(value_476)
                                                                    value_477 = _Cell(value_476)
                                                                    _stmt_stack[-1].append(value_477)
                                                                    value_478 = _Cell("assignProp")
                                                                    _stmt_stack[-1].append(value_478)
                                                                    value_479 = _Cell("assignProp")
                                                                    _stmt_stack[-1].append(value_479)
                                                                    value_480 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_477, value_478, value_479)
                                                                    _stmt_stack[-1].append(value_480)
                                                                    value_481 = _Cell(value_480)
                                                                    _stmt_stack[-1].append(value_481)
                                                                    value_482 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_482)
                                                                    value_483 = _Cell(value_482)
                                                                    _stmt_stack[-1].append(value_483)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_484 = local_t2p_l276_55f02fefb6_34.get()
                                                                            _stmt_stack[-1].append(value_484)
                                                                            value_485 = _Cell(value_484)
                                                                            _stmt_stack[-1].append(value_485)
                                                                            value_486 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_485)
                                                                            _stmt_stack[-1].append(value_486)
                                                                            value_487 = _Cell(value_486)
                                                                            _stmt_stack[-1].append(value_487)
                                                                            value_488 = local_t2p_l315_124c45f2b1_388
                                                                            value_489 = _Cell(value_488)
                                                                            _stmt_stack[-1].append(value_489)
                                                                            value_490 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_489)
                                                                            _stmt_stack[-1].append(value_490)
                                                                            value_491 = _Cell(value_490)
                                                                            _stmt_stack[-1].append(value_491)
                                                                            value_492 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                                                                            _stmt_stack[-1].append(value_492)
                                                                            value_493 = _Cell(value_492)
                                                                            _stmt_stack[-1].append(value_493)
                                                                            value_494 = _Cell("finalize")
                                                                            _stmt_stack[-1].append(value_494)
                                                                            value_495 = _Cell("finalize")
                                                                            _stmt_stack[-1].append(value_495)
                                                                            value_496 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_493, value_494, value_495)
                                                                            _stmt_stack[-1].append(value_496)
                                                                            value_497 = _Cell(value_496)
                                                                            _stmt_stack[-1].append(value_497)
                                                                            value_498 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_498)
                                                                            value_499 = _Cell(value_498)
                                                                            _stmt_stack[-1].append(value_499)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_500 = local_t2p_l274_814c01004e_26.get()
                                                                                    _stmt_stack[-1].append(value_500)
                                                                                    value_501 = _Cell(value_500)
                                                                                    _stmt_stack[-1].append(value_501)
                                                                                    value_502 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_501)
                                                                                    _stmt_stack[-1].append(value_502)
                                                                                    value_503 = _Cell(value_502)
                                                                                    _stmt_stack[-1].append(value_503)
                                                                                    value_504 = local_t2p_l316_152145f1e3_392
                                                                                    value_505 = _Cell(value_504)
                                                                                    _stmt_stack[-1].append(value_505)
                                                                                    value_506 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_505)
                                                                                    _stmt_stack[-1].append(value_506)
                                                                                    value_507 = _Cell(value_506)
                                                                                    _stmt_stack[-1].append(value_507)
                                                                                    value_508 = _roots.keep(_Vector([value_503, value_507], 2))
                                                                                    local_t2p_l327_e6eb69a503_508 = _roots.bind(_Cell(value_508))
                                                                                value_510 = _roots.keep(local_t2p_l327_e6eb69a503_508)
                                                                                value_511 = value_510
                                                                            value_512 = _Cell(value_511)
                                                                            _stmt_stack[-1].append(value_512)
                                                                            value_513 = _Cell("finalize")
                                                                            _stmt_stack[-1].append(value_513)
                                                                            value_514 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_514)
                                                                            value_515 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_497, value_499, value_512, value_513, value_514)
                                                                            _stmt_stack[-1].append(value_515)
                                                                            value_516 = _Cell(value_515)
                                                                            _stmt_stack[-1].append(value_516)
                                                                            value_517 = _roots.keep(_Vector([value_487, value_491, value_516], 3))
                                                                            local_t2p_l328_670452ffce_517 = _roots.bind(_Cell(value_517))
                                                                        value_519 = _roots.keep(local_t2p_l328_670452ffce_517)
                                                                        value_520 = value_519
                                                                    value_521 = _Cell(value_520)
                                                                    _stmt_stack[-1].append(value_521)
                                                                    value_522 = _Cell("assignProp")
                                                                    _stmt_stack[-1].append(value_522)
                                                                    value_523 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_523)
                                                                    value_524 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_481, value_483, value_521, value_522, value_523)
                                                                    _stmt_stack[-1].append(value_524)
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_525 = local_t2p_l312_ab6f8b126c_367.get()
                                                                _stmt_stack[-1].append(value_525)
                                                                value_526 = _Cell(value_525)
                                                                _stmt_stack[-1].append(value_526)
                                                                value_527 = local_t2p_l313_f74b5ddcdd_372
                                                                value_528 = value_527 + 1.0
                                                                value_529 = _Cell(value_528)
                                                                _stmt_stack[-1].append(value_529)
                                                                value_530 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_526, value_529)
                                                                local_t2p_l313_f74b5ddcdd_372 = value_530
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_376()
                                        except _Thrown as value_375:
                                            if value_375.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l329_66e44cccec_530 = _roots.bind(_Cell(value_375.value))
                                                    with _roots.heap.statement_context:
                                                        value_532 = None
                                                        try:
                                                            try:
                                                                def value_534():
                                                                    nonlocal local_t2p_l313_f74b5ddcdd_372
                                                                    with _roots.heap.statement_context:
                                                                        value_535 = local_t2p_l312_ab6f8b126c_367.get()
                                                                        _stmt_stack[-1].append(value_535)
                                                                        value_536 = _Cell(value_535)
                                                                        _stmt_stack[-1].append(value_536)
                                                                        value_537 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_536)
                                                                value_534()
                                                            except _Thrown as value_533:
                                                                if value_533.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l330_a7a556d2e6_537 = _roots.bind(_Cell(value_533.value))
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
                                                    with _roots.heap.statement_context:
                                                        value_539 = local_t2p_l329_66e44cccec_530.get()
                                                        _stmt_stack[-1].append(value_539)
                                                        raise _Thrown("_exception_e18b50ad06c684", value_539, True)
                                            else:
                                                raise
                                    except BaseException as value_375:
                                        value_374 = value_375
                                    if not isinstance(value_374, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_374):
                                                def value_540():
                                                    nonlocal local_t2p_l313_f74b5ddcdd_372
                                                    with _roots.heap.statement_context:
                                                        value_541 = local_t2p_l312_ab6f8b126c_367.get()
                                                        _stmt_stack[-1].append(value_541)
                                                        value_542 = _Cell(value_541)
                                                        _stmt_stack[-1].append(value_542)
                                                        value_543 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_542)
                                                value_540()
                                        except BaseException as value_375:
                                            value_374 = value_375
                                    if value_374 is not None:
                                        raise value_374
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_544 = _Cell("Object")
                                    _stmt_stack[-1].append(value_544)
                                    value_545 = _Cell(True)
                                    _stmt_stack[-1].append(value_545)
                                    value_546 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_544, value_545)
                                    _stmt_stack[-1].append(value_546)
                                    local_t2p_l331_04a0b96ad3_546 = value_546
                                    _roots.scopes[-1].append(local_t2p_l331_04a0b96ad3_546)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_548 = local_t2p_l331_04a0b96ad3_546
                                    value_549 = _Cell(value_548)
                                    _stmt_stack[-1].append(value_549)
                                    value_550 = "keys"
                                    value_551 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_550,))
                                    _stmt_stack[-1].append(value_551)
                                    value_552 = _Cell(value_551)
                                    _stmt_stack[-1].append(value_552)
                                    value_553 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_549, value_552)
                                    _stmt_stack[-1].append(value_553)
                                    local_t2p_l332_2e8e5cea2c_553 = value_553
                                    _roots.scopes[-1].append(local_t2p_l332_2e8e5cea2c_553)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_555 = local_t2p_l331_04a0b96ad3_546
                                    value_556 = _Cell(value_555)
                                    _stmt_stack[-1].append(value_556)
                                    value_557 = local_t2p_l332_2e8e5cea2c_553
                                    value_558 = _Cell(value_557)
                                    _stmt_stack[-1].append(value_558)
                                    value_559 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_556, value_558)
                                    _stmt_stack[-1].append(value_559)
                                    local_t2p_l333_c4a0bbdee7_559 = value_559
                                    _roots.scopes[-1].append(local_t2p_l333_c4a0bbdee7_559)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_561 = local_t2p_l333_c4a0bbdee7_559
                                value_562 = _Cell(value_561)
                                _stmt_stack[-1].append(value_562)
                                value_563 = local_t2p_l331_04a0b96ad3_546
                                value_564 = _Cell(value_563)
                                _stmt_stack[-1].append(value_564)
                                value_565 = local_t2p_l332_2e8e5cea2c_553
                                value_566 = _Cell(value_565)
                                _stmt_stack[-1].append(value_566)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_567 = local_t2p_l275_13f950b6f8_30.get()
                                        _stmt_stack[-1].append(value_567)
                                        value_568 = _Cell(value_567)
                                        _stmt_stack[-1].append(value_568)
                                        value_569 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_568)
                                        _stmt_stack[-1].append(value_569)
                                        value_570 = _Cell(value_569)
                                        _stmt_stack[-1].append(value_570)
                                        value_571 = _roots.keep(_Vector([value_570], 1))
                                        local_t2p_l334_b526001ead_571 = _roots.bind(_Cell(value_571))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_573 = _roots.keep(local_t2p_l334_b526001ead_571)
                                    value_574 = value_573
                                value_575 = _Cell(value_574)
                                _stmt_stack[-1].append(value_575)
                                value_576 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_562, value_564, value_566, value_575)
                                _stmt_stack[-1].append(value_576)
                                value_577 = value_576
                            value_578 = _Cell(value_577)
                            _stmt_stack[-1].append(value_578)
                            value_579 = _Cell("length")
                            _stmt_stack[-1].append(value_579)
                            value_580 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_578, value_579)
                            _stmt_stack[-1].append(value_580)
                            value_581 = _Cell(value_580)
                            _stmt_stack[-1].append(value_581)
                            value_582 = 0.0
                            value_583 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_582,))
                            _stmt_stack[-1].append(value_583)
                            value_584 = _Cell(value_583)
                            _stmt_stack[-1].append(value_584)
                            value_585 = _Cell("Gt")
                            _stmt_stack[-1].append(value_585)
                            value_586 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_581, value_584, value_585)
                            value_587 = value_586
                            value_588 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_587,))
                            _stmt_stack[-1].append(value_588)
                            value_589 = _Cell(value_588)
                            _stmt_stack[-1].append(value_589)
                            value_590 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_589)
                            if value_590:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_591 = _Cell("defsSegment")
                                        _stmt_stack[-1].append(value_591)
                                        value_592 = _Cell(False)
                                        _stmt_stack[-1].append(value_592)
                                        value_593 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_591, value_592)
                                        _stmt_stack[-1].append(value_593)
                                        local_t2p_l335_a902c26e78_593 = _roots.bind(_Cell(value_593))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_595 = local_t2p_l335_a902c26e78_593.get()
                                        _stmt_stack[-1].append(value_595)
                                        value_596 = _Cell(value_595)
                                        _stmt_stack[-1].append(value_596)
                                        value_597 = local_t2p_l274_814c01004e_26.get()
                                        _stmt_stack[-1].append(value_597)
                                        value_598 = _Cell(value_597)
                                        _stmt_stack[-1].append(value_598)
                                        value_599 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_598)
                                        _stmt_stack[-1].append(value_599)
                                        value_600 = _Cell(value_599)
                                        _stmt_stack[-1].append(value_600)
                                        value_601 = _Cell("target")
                                        _stmt_stack[-1].append(value_601)
                                        value_602 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_600, value_601)
                                        _stmt_stack[-1].append(value_602)
                                        value_603 = _Cell(value_602)
                                        _stmt_stack[-1].append(value_603)
                                        value_604 = "draft-2020-12"
                                        value_605 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_604,))
                                        _stmt_stack[-1].append(value_605)
                                        value_606 = _Cell(value_605)
                                        _stmt_stack[-1].append(value_606)
                                        value_607 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_603, value_606)
                                        value_608 = value_607
                                        value_609 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_608,))
                                        _stmt_stack[-1].append(value_609)
                                        value_610 = _Cell(value_609)
                                        _stmt_stack[-1].append(value_610)
                                        value_611 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_610)
                                        if value_611:
                                            value_613 = "$defs"
                                            value_614 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_613,))
                                            _stmt_stack[-1].append(value_614)
                                            value_612 = value_614
                                        else:
                                            value_615 = "definitions"
                                            value_616 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_615,))
                                            _stmt_stack[-1].append(value_616)
                                            value_612 = value_616
                                        value_617 = _Cell(value_612)
                                        _stmt_stack[-1].append(value_617)
                                        value_618 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_596, value_617)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        def value_619():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_620 = local_t2p_l276_55f02fefb6_34.get()
                                                    _stmt_stack[-1].append(value_620)
                                                    value_621 = _Cell(value_620)
                                                    _stmt_stack[-1].append(value_621)
                                                    value_622 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_621)
                                                    _stmt_stack[-1].append(value_622)
                                                    local_t2p_l336_38fbb941ca_622 = value_622
                                                    _roots.scopes[-1].append(local_t2p_l336_38fbb941ca_622)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_624 = "__shared"
                                                    value_625 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_624,))
                                                    local_t2p_l337_e2a8cb9c5b_625 = value_625
                                                    _roots.scopes[-1].append(local_t2p_l337_e2a8cb9c5b_625)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_627 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                _stmt_stack[-1].append(value_627)
                                                                local_t2p_l338_73e917c1d2_627 = value_627
                                                                _roots.scopes[-1].append(local_t2p_l338_73e917c1d2_627)
                                                            with _roots.heap.statement_context:
                                                                value_629 = local_t2p_l338_73e917c1d2_627
                                                                value_630 = _Cell(value_629)
                                                                _stmt_stack[-1].append(value_630)
                                                                value_631 = local_t2p_l335_a902c26e78_593.get()
                                                                _stmt_stack[-1].append(value_631)
                                                                value_632 = _Cell(value_631)
                                                                _stmt_stack[-1].append(value_632)
                                                                value_633 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_632)
                                                                _stmt_stack[-1].append(value_633)
                                                                value_634 = _Cell(value_633)
                                                                _stmt_stack[-1].append(value_634)
                                                                value_635 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_634)
                                                                _stmt_stack[-1].append(value_635)
                                                                value_636 = _Cell(value_635)
                                                                _stmt_stack[-1].append(value_636)
                                                                value_637 = local_t2p_l275_13f950b6f8_30.get()
                                                                _stmt_stack[-1].append(value_637)
                                                                value_638 = _Cell(value_637)
                                                                _stmt_stack[-1].append(value_638)
                                                                value_639 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_638)
                                                                _stmt_stack[-1].append(value_639)
                                                                value_640 = _Cell(value_639)
                                                                _stmt_stack[-1].append(value_640)
                                                                value_641 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127157___f7eafb0beb(state, value_630, value_636, value_640)
                                                            value_642 = local_t2p_l338_73e917c1d2_627
                                                            value_643 = value_642
                                                        local_t2p_l339_697156627f_643 = value_643
                                                        _roots.scopes[-1].append(local_t2p_l339_697156627f_643)
                                                    with _roots.heap.statement_context:
                                                        value_645 = local_t2p_l336_38fbb941ca_622
                                                        value_646 = _Cell(value_645)
                                                        _stmt_stack[-1].append(value_646)
                                                        value_647 = local_t2p_l337_e2a8cb9c5b_625
                                                        value_648 = _Cell(value_647)
                                                        _stmt_stack[-1].append(value_648)
                                                        value_649 = local_t2p_l339_697156627f_643
                                                        value_650 = _Cell(value_649)
                                                        _stmt_stack[-1].append(value_650)
                                                        value_651 = _Cell(True)
                                                        _stmt_stack[-1].append(value_651)
                                                        value_652 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_646, value_648, value_650, value_651)
                                                    value_653 = local_t2p_l339_697156627f_643
                                                    value_654 = value_653
                                                value_655 = _roots.keep(value_654)
                                            return value_655
                                        value_656 = _roots.keep(value_619())
                            else:
                                pass
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_657 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_657)
                                    local_t2p_l340_8671252379_657 = value_657
                                    _roots.scopes[-1].append(local_t2p_l340_8671252379_657)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_659 = local_t2p_l340_8671252379_657
                                    value_660 = _Cell(value_659)
                                    _stmt_stack[-1].append(value_660)
                                    value_661 = _Cell("schemas")
                                    _stmt_stack[-1].append(value_661)
                                    value_662 = local_t2p_l276_55f02fefb6_34.get()
                                    _stmt_stack[-1].append(value_662)
                                    value_663 = _Cell(value_662)
                                    _stmt_stack[-1].append(value_663)
                                    value_664 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_663)
                                    _stmt_stack[-1].append(value_664)
                                    value_665 = _Cell(value_664)
                                    _stmt_stack[-1].append(value_665)
                                    value_666 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_660, value_661, value_665)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_667 = local_t2p_l340_8671252379_657
                                value_668 = value_667
                            raise _Return(value_668)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_669 = local_t2p_l272_de3e04135b_8
                value_670 = _Cell(value_669)
                _stmt_stack[-1].append(value_670)
                value_671 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_671)
                value_672 = _Cell(value_671)
                _stmt_stack[-1].append(value_672)
                value_673 = _Cell("initializeContext")
                _stmt_stack[-1].append(value_673)
                value_674 = _Cell("initializeContext")
                _stmt_stack[-1].append(value_674)
                value_675 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_672, value_673, value_674)
                _stmt_stack[-1].append(value_675)
                value_676 = _Cell(value_675)
                _stmt_stack[-1].append(value_676)
                value_677 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_677)
                value_678 = _Cell(value_677)
                _stmt_stack[-1].append(value_678)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_679 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_679)
                                local_t2p_l341_e05c5baa67_679 = value_679
                                _roots.scopes[-1].append(local_t2p_l341_e05c5baa67_679)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_681 = local_t2p_l341_e05c5baa67_679
                                value_682 = _Cell(value_681)
                                _stmt_stack[-1].append(value_682)
                                value_683 = local_t2p_l271_bf8de92c10_4.get()
                                _stmt_stack[-1].append(value_683)
                                value_684 = _Cell(value_683)
                                _stmt_stack[-1].append(value_684)
                                value_685 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_682, value_684)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_686 = local_t2p_l341_e05c5baa67_679
                                value_687 = _Cell(value_686)
                                _stmt_stack[-1].append(value_687)
                                value_688 = _Cell("processors")
                                _stmt_stack[-1].append(value_688)
                                value_689 = state.global____npm_cache_packages_e149b34141797f1bdf_9d08c8f596.get()
                                _stmt_stack[-1].append(value_689)
                                value_690 = _Cell(value_689)
                                _stmt_stack[-1].append(value_690)
                                value_691 = _Cell("allProcessors")
                                _stmt_stack[-1].append(value_691)
                                value_692 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_690, value_691)
                                _stmt_stack[-1].append(value_692)
                                value_693 = _Cell(value_692)
                                _stmt_stack[-1].append(value_693)
                                value_694 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_687, value_688, value_693)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_695 = local_t2p_l341_e05c5baa67_679
                            value_696 = value_695
                        value_697 = _Cell(value_696)
                        _stmt_stack[-1].append(value_697)
                        value_698 = _roots.keep(_Vector([value_697], 1))
                        local_t2p_l342_b343c6b969_698 = _roots.bind(_Cell(value_698))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_700 = _roots.keep(local_t2p_l342_b343c6b969_698)
                    value_701 = value_700
                value_702 = _Cell(value_701)
                _stmt_stack[-1].append(value_702)
                value_703 = _Cell("initializeContext")
                _stmt_stack[-1].append(value_703)
                value_704 = _Cell(True)
                _stmt_stack[-1].append(value_704)
                value_705 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_676, value_678, value_702, value_703, value_704)
                _stmt_stack[-1].append(value_705)
                value_706 = _Cell(value_705)
                _stmt_stack[-1].append(value_706)
                value_707 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_670, value_706)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_708 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_708)
                value_709 = _Cell(value_708)
                _stmt_stack[-1].append(value_709)
                value_710 = _Cell("processSchema")
                _stmt_stack[-1].append(value_710)
                value_711 = _Cell("processSchema")
                _stmt_stack[-1].append(value_711)
                value_712 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_709, value_710, value_711)
                _stmt_stack[-1].append(value_712)
                value_713 = _Cell(value_712)
                _stmt_stack[-1].append(value_713)
                value_714 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_714)
                value_715 = _Cell(value_714)
                _stmt_stack[-1].append(value_715)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_716 = local_t2p_l270_e75ef8568a_3.get()
                        _stmt_stack[-1].append(value_716)
                        value_717 = _Cell(value_716)
                        _stmt_stack[-1].append(value_717)
                        value_718 = local_t2p_l272_de3e04135b_8
                        value_719 = _Cell(value_718)
                        _stmt_stack[-1].append(value_719)
                        value_720 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_719)
                        _stmt_stack[-1].append(value_720)
                        value_721 = _Cell(value_720)
                        _stmt_stack[-1].append(value_721)
                        value_722 = _roots.keep(_Vector([value_717, value_721], 2))
                        local_t2p_l343_a5205c3b57_722 = _roots.bind(_Cell(value_722))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_724 = _roots.keep(local_t2p_l343_a5205c3b57_722)
                    value_725 = value_724
                value_726 = _Cell(value_725)
                _stmt_stack[-1].append(value_726)
                value_727 = _Cell("processSchema")
                _stmt_stack[-1].append(value_727)
                value_728 = _Cell(True)
                _stmt_stack[-1].append(value_728)
                value_729 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_713, value_715, value_726, value_727, value_728)
                _stmt_stack[-1].append(value_729)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_730 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_730)
                value_731 = _Cell(value_730)
                _stmt_stack[-1].append(value_731)
                value_732 = _Cell("extractDefs")
                _stmt_stack[-1].append(value_732)
                value_733 = _Cell("extractDefs")
                _stmt_stack[-1].append(value_733)
                value_734 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_731, value_732, value_733)
                _stmt_stack[-1].append(value_734)
                value_735 = _Cell(value_734)
                _stmt_stack[-1].append(value_735)
                value_736 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_736)
                value_737 = _Cell(value_736)
                _stmt_stack[-1].append(value_737)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_738 = local_t2p_l272_de3e04135b_8
                        value_739 = _Cell(value_738)
                        _stmt_stack[-1].append(value_739)
                        value_740 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_739)
                        _stmt_stack[-1].append(value_740)
                        value_741 = _Cell(value_740)
                        _stmt_stack[-1].append(value_741)
                        value_742 = local_t2p_l270_e75ef8568a_3.get()
                        _stmt_stack[-1].append(value_742)
                        value_743 = _Cell(value_742)
                        _stmt_stack[-1].append(value_743)
                        value_744 = _roots.keep(_Vector([value_741, value_743], 2))
                        local_t2p_l344_14dfc5db96_744 = _roots.bind(_Cell(value_744))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_746 = _roots.keep(local_t2p_l344_14dfc5db96_744)
                    value_747 = value_746
                value_748 = _Cell(value_747)
                _stmt_stack[-1].append(value_748)
                value_749 = _Cell("extractDefs")
                _stmt_stack[-1].append(value_749)
                value_750 = _Cell(True)
                _stmt_stack[-1].append(value_750)
                value_751 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_735, value_737, value_748, value_749, value_750)
                _stmt_stack[-1].append(value_751)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_752 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_752)
                value_753 = _Cell(value_752)
                _stmt_stack[-1].append(value_753)
                value_754 = _Cell("finalize")
                _stmt_stack[-1].append(value_754)
                value_755 = _Cell("finalize")
                _stmt_stack[-1].append(value_755)
                value_756 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_753, value_754, value_755)
                _stmt_stack[-1].append(value_756)
                value_757 = _Cell(value_756)
                _stmt_stack[-1].append(value_757)
                value_758 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_758)
                value_759 = _Cell(value_758)
                _stmt_stack[-1].append(value_759)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_760 = local_t2p_l272_de3e04135b_8
                        value_761 = _Cell(value_760)
                        _stmt_stack[-1].append(value_761)
                        value_762 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_761)
                        _stmt_stack[-1].append(value_762)
                        value_763 = _Cell(value_762)
                        _stmt_stack[-1].append(value_763)
                        value_764 = local_t2p_l270_e75ef8568a_3.get()
                        _stmt_stack[-1].append(value_764)
                        value_765 = _Cell(value_764)
                        _stmt_stack[-1].append(value_765)
                        value_766 = _roots.keep(_Vector([value_763, value_765], 2))
                        local_t2p_l345_3f7dd99a61_766 = _roots.bind(_Cell(value_766))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_768 = _roots.keep(local_t2p_l345_3f7dd99a61_766)
                    value_769 = value_768
                value_770 = _Cell(value_769)
                _stmt_stack[-1].append(value_770)
                value_771 = _Cell("finalize")
                _stmt_stack[-1].append(value_771)
                value_772 = _Cell(True)
                _stmt_stack[-1].append(value_772)
                value_773 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_757, value_759, value_770, value_771, value_772)
                _stmt_stack[-1].append(value_773)
                raise _Return(value_773)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_774 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_774)
                raise _Return(value_774)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5f6c6c25a8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5f6c6c25a8(state, local_t2p_l529_e1ecbfe862_0, local_t2p_l530_ba9203539e_1, local_t2p_l531_fc838e851f_2, local_t2p_l532_691e756ac2_3, local_t2p_l533_ecda6dd5e5_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5f6c6c25a8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f6c6c25a8, unit_c5fed1039dd5, unit_f0724bffc3ee
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f6c6c25a8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_a as unit_f0724bffc3ee
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f6c6c25a8 = True
    with state._heap.frame(state, (local_t2p_l529_e1ecbfe862_0, local_t2p_l530_ba9203539e_1, local_t2p_l531_fc838e851f_2, local_t2p_l532_691e756ac2_3, local_t2p_l533_ecda6dd5e5_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l529_e1ecbfe862_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l533_ecda6dd5e5_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l530_ba9203539e_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l531_fc838e851f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l533_ecda6dd5e5_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l533_ecda6dd5e5_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_f0724bffc3ee.fn____npm_cache_packages_e149b34141797f1bdf_308d9c1f04(state, value_7, value_9, value_11, value_13, value_18, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0cc9410024 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0cc9410024(state, local_t2p_l548_ea772ff224_0, local_t2p_l549_ee579b0f4e_1, local_t2p_l550_f2642d36b1_2, local_t2p_l551_4aa9d21e64_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0cc9410024"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0cc9410024, unit_c1e6fe15c088, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0cc9410024:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_1 as unit_c1e6fe15c088
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0cc9410024 = True
    with state._heap.frame(state, (local_t2p_l548_ea772ff224_0, local_t2p_l549_ee579b0f4e_1, local_t2p_l550_f2642d36b1_2, local_t2p_l551_4aa9d21e64_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l551_4aa9d21e64_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l548_ea772ff224_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l549_ee579b0f4e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l551_4aa9d21e64_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l551_4aa9d21e64_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_c87835c50d(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6019ee9b01 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6019ee9b01(state, local_t2p_l578_3cf192e1e4_0, local_t2p_l579_5663c96628_1, local_t2p_l580_2e3b90f1e5_2, local_t2p_l581_a21ccbd132_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6019ee9b01"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6019ee9b01, unit_c5fed1039dd5, unit_f26a1ec7ea14
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6019ee9b01:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_4 as unit_f26a1ec7ea14
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6019ee9b01 = True
    with state._heap.frame(state, (local_t2p_l578_3cf192e1e4_0, local_t2p_l579_5663c96628_1, local_t2p_l580_2e3b90f1e5_2, local_t2p_l581_a21ccbd132_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l581_a21ccbd132_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l578_3cf192e1e4_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l579_5663c96628_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l581_a21ccbd132_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l581_a21ccbd132_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f26a1ec7ea14.fn____npm_cache_packages_e149b34141797f1bdf_87cd4c1d68(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b03a87871d = False
def fn____npm_cache_packages_e149b34141797f1bdf_b03a87871d(state, local_t2p_l1014_c613cca9a6_0, local_t2p_l1015_0e45ce844a_1, local_t2p_l1016_c31e294762_2, local_t2p_l1017_9476119c8e_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b03a87871d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b03a87871d, unit_c5fed1039dd5, unit_f0724bffc3ee
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b03a87871d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_a as unit_f0724bffc3ee
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b03a87871d = True
    with state._heap.frame(state, (local_t2p_l1014_c613cca9a6_0, local_t2p_l1015_0e45ce844a_1, local_t2p_l1016_c31e294762_2, local_t2p_l1017_9476119c8e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1017_9476119c8e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1014_c613cca9a6_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1015_0e45ce844a_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1017_9476119c8e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_f0724bffc3ee.fn____npm_cache_packages_e149b34141797f1bdf_1762ab33c3(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7b714a849d = False
def fn____npm_cache_packages_e149b34141797f1bdf_7b714a849d(state, local_t2p_l1022_a0269abee9_0, local_t2p_l1023_c295018892_1, local_t2p_l1024_b77f686448_2, local_t2p_l1025_d9659c70bd_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7b714a849d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b714a849d, unit_78b5434cbb1f, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b714a849d:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_7 as unit_78b5434cbb1f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b714a849d = True
    with state._heap.frame(state, (local_t2p_l1022_a0269abee9_0, local_t2p_l1023_c295018892_1, local_t2p_l1024_b77f686448_2, local_t2p_l1025_d9659c70bd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1025_d9659c70bd_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1022_a0269abee9_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1023_c295018892_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1025_d9659c70bd_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_2baf3ec1f5(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d976ea06e2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d976ea06e2(state, local_t2p_l1030_27ce635381_0, local_t2p_l1031_6529ea265b_1, local_t2p_l1032_ef2c76b35d_2, local_t2p_l1033_2226c52d3e_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d976ea06e2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d976ea06e2, unit_4e5bc0a3c5c9, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d976ea06e2:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_2 as unit_4e5bc0a3c5c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d976ea06e2 = True
    with state._heap.frame(state, (local_t2p_l1030_27ce635381_0, local_t2p_l1031_6529ea265b_1, local_t2p_l1032_ef2c76b35d_2, local_t2p_l1033_2226c52d3e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1033_2226c52d3e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1030_27ce635381_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1031_6529ea265b_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1033_2226c52d3e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_4e5bc0a3c5c9.fn____npm_cache_packages_e149b34141797f1bdf_cda7358dc2(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_44e39b24fe = False
def fn____npm_cache_packages_e149b34141797f1bdf_44e39b24fe(state, local_t2p_l1123_ac5b5e871f_0, local_t2p_l1124_23445257a5_1, local_t2p_l1125_d5b13939e9_2, local_t2p_l1126_0bb08889cf_3, local_t2p_l1127_4f25995696_4, local_t2p_l1128_a1f5f07b7e_5, local_t2p_l1129_24b8944fa4_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_44e39b24fe"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_44e39b24fe, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_44e39b24fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_44e39b24fe = True
    with state._heap.frame(state, (local_t2p_l1123_ac5b5e871f_0, local_t2p_l1124_23445257a5_1, local_t2p_l1125_d5b13939e9_2, local_t2p_l1126_0bb08889cf_3, local_t2p_l1127_4f25995696_4, local_t2p_l1128_a1f5f07b7e_5, local_t2p_l1129_24b8944fa4_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("_json")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1130_1245eab668_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1130_1245eab668_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("pattern")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1131_ecf8788dfa_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1131_ecf8788dfa_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1130_1245eab668_10
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1128_a1f5f07b7e_5.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l1131_ecf8788dfa_14
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l1126_0bb08889cf_3.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("_zod")
                _stmt_stack[-1].append(value_25)
                value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("pattern")
                _stmt_stack[-1].append(value_28)
                value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l1131_ecf8788dfa_14
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_35)
                value_37 = not (value_36)
                value_38 = value_37
                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_40)
                if value_41:
                    _stmt_stack.append([])
                    try:
                        value_42 = _Cell("Error")
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(True)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = "Pattern not found in template literal"
                                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                                value_48 = _Cell(value_47)
                                value_49 = _Vector([value_48], 1)
                                local_t2p_l1132_4570ac54ee_49 = _roots.bind(_Cell(value_49))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_51 = _roots.keep(local_t2p_l1132_4570ac54ee_49)
                            value_52 = value_51
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_45, value_53)
                        _stmt_stack[-1].append(value_54)
                        raise _Thrown("_exception_e18b50ad06c684", value_54, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l1130_1245eab668_10
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56)
                        _stmt_stack[-1].append(value_57)
                        local_t2p_l1133_0ef4a9882e_57 = value_57
                        _roots.scopes[-1].append(local_t2p_l1133_0ef4a9882e_57)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_59 = "type"
                        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
                        local_t2p_l1134_0760a10d62_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l1134_0760a10d62_60)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_62 = "string"
                            value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
                            local_t2p_l1135_2adecf0759_63 = value_63
                            _roots.scopes[-1].append(local_t2p_l1135_2adecf0759_63)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_65 = local_t2p_l1133_0ef4a9882e_57
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = local_t2p_l1134_0760a10d62_60
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = local_t2p_l1135_2adecf0759_63
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell(True)
                            _stmt_stack[-1].append(value_71)
                            value_72 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_66, value_68, value_70, value_71)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_73 = local_t2p_l1135_2adecf0759_63
                        value_74 = value_73
                    value_75 = _roots.keep(value_74)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_76 = local_t2p_l1130_1245eab668_10
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77)
                        _stmt_stack[-1].append(value_78)
                        local_t2p_l1136_47c7ec5d96_78 = value_78
                        _roots.scopes[-1].append(local_t2p_l1136_47c7ec5d96_78)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_80 = "pattern"
                        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
                        local_t2p_l1137_12b0df9f81_81 = value_81
                        _roots.scopes[-1].append(local_t2p_l1137_12b0df9f81_81)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_83 = local_t2p_l1131_ecf8788dfa_14
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = _Cell("source")
                            _stmt_stack[-1].append(value_87)
                            value_88 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_86, value_87)
                            _stmt_stack[-1].append(value_88)
                            local_t2p_l1138_803c20f5a9_88 = value_88
                            _roots.scopes[-1].append(local_t2p_l1138_803c20f5a9_88)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_90 = local_t2p_l1136_47c7ec5d96_78
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = local_t2p_l1137_12b0df9f81_81
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = local_t2p_l1138_803c20f5a9_88
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell(True)
                            _stmt_stack[-1].append(value_96)
                            value_97 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_91, value_93, value_95, value_96)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_98 = local_t2p_l1138_803c20f5a9_88
                        value_99 = value_98
                    value_100 = _roots.keep(value_99)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_101)
                raise _Return(value_101)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6175bae26b = False
def fn____npm_cache_packages_e149b34141797f1bdf_6175bae26b(state, local_t2p_l1212_1a9f128058_0, local_t2p_l1213_2ffbcadcdd_1, local_t2p_l1214_d0c12f42cc_2, local_t2p_l1215_3a5ab4ce02_3, local_t2p_l1216_857f50a0c3_4, local_t2p_l1217_1b81d688bf_5, local_t2p_l1218_4fbac1cb27_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6175bae26b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6175bae26b, unit_1cd8e40752bf, unit_232313f05355, unit_5f1acd6a945c, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6175bae26b:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6175bae26b = True
    with state._heap.frame(state, (local_t2p_l1212_1a9f128058_0, local_t2p_l1213_2ffbcadcdd_1, local_t2p_l1214_d0c12f42cc_2, local_t2p_l1215_3a5ab4ce02_3, local_t2p_l1216_857f50a0c3_4, local_t2p_l1217_1b81d688bf_5, local_t2p_l1218_4fbac1cb27_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_9, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    try:
                        value_16 = local_t2p_l1215_3a5ab4ce02_3.get()
                        value_17 = _Cell(value_16)
                        value_18 = local_t2p_l1216_857f50a0c3_4.get()
                        value_19 = _Cell(value_18)
                        value_20 = local_t2p_l1217_1b81d688bf_5.get()
                        value_21 = _Cell(value_20)
                        value_22 = local_t2p_l1218_4fbac1cb27_6.get()
                        value_23 = _Cell(value_22)
                        value_24 = "Custom types cannot be represented in JSON Schema"
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                        value_26 = _Cell(value_25)
                        value_27 = _Vector([value_17, value_19, value_21, value_23, value_26], 5)
                        local_t2p_l1219_c8cb06d6da_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l1219_c8cb06d6da_27)
                    value_30 = value_29
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_13, value_15, value_31, value_32, value_33)
                _stmt_stack[-1].append(value_34)
            except (_Return, _Thrown) as _stmt_error:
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
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_35)
                return value_35
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1b9329c7ea = False
def fn____npm_cache_packages_e149b34141797f1bdf_1b9329c7ea(state, local_t2p_l1232_a20fc405fc_0, local_t2p_l1233_02930c609c_1, local_t2p_l1234_31d2410eb2_2, local_t2p_l1235_32a929953e_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1b9329c7ea"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b9329c7ea, unit_c25c392dde60, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b9329c7ea:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_c as unit_c25c392dde60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b9329c7ea = True
    with state._heap.frame(state, (local_t2p_l1232_a20fc405fc_0, local_t2p_l1233_02930c609c_1, local_t2p_l1234_31d2410eb2_2, local_t2p_l1235_32a929953e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1235_32a929953e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1232_a20fc405fc_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1233_02930c609c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1235_32a929953e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1235_32a929953e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1235_32a929953e_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1235_32a929953e_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_6594143d72(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_894475196e = False
def fn____npm_cache_packages_e149b34141797f1bdf_894475196e(state, local_t2p_l1462_2b7c72c32e_0, local_t2p_l1463_1d138152f1_1, local_t2p_l1464_3128207296_2, local_t2p_l1465_f4a0fcda21_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_894475196e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_894475196e, unit_8372636341b8, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_894475196e:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_5 as unit_8372636341b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_894475196e = True
    with state._heap.frame(state, (local_t2p_l1462_2b7c72c32e_0, local_t2p_l1463_1d138152f1_1, local_t2p_l1464_3128207296_2, local_t2p_l1465_f4a0fcda21_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1465_f4a0fcda21_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1462_2b7c72c32e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1463_1d138152f1_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1465_f4a0fcda21_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1465_f4a0fcda21_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1465_f4a0fcda21_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1465_f4a0fcda21_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_f59f896b8a(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_036c87cf70 = False
def fn____npm_cache_packages_e149b34141797f1bdf_036c87cf70(state, local_t2p_l1638_d4f7f28a68_0, local_t2p_l1639_87f990c5d2_1, local_t2p_l1640_8725a5edfe_2, local_t2p_l1641_809b853bb8_3, local_t2p_l1642_fac0e2f49c_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_036c87cf70"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_036c87cf70, unit_c1e6fe15c088
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_036c87cf70:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_1 as unit_c1e6fe15c088
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_036c87cf70 = True
    with state._heap.frame(state, (local_t2p_l1638_d4f7f28a68_0, local_t2p_l1639_87f990c5d2_1, local_t2p_l1640_8725a5edfe_2, local_t2p_l1641_809b853bb8_3, local_t2p_l1642_fac0e2f49c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1638_d4f7f28a68_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1642_fac0e2f49c_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1639_87f990c5d2_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1640_8725a5edfe_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_8f13822ece(state, value_7, value_9, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e7b04da9eb = False
def fn____npm_cache_packages_e149b34141797f1bdf_e7b04da9eb(state, local_t2p_l1733_9f592727ef_0, local_t2p_l1734_7752b93034_1, local_t2p_l1735_548abfbf50_2, local_t2p_l1736_d5257b47c1_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e7b04da9eb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7b04da9eb, unit_717b5e283005, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7b04da9eb:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_9 as unit_717b5e283005
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7b04da9eb = True
    with state._heap.frame(state, (local_t2p_l1733_9f592727ef_0, local_t2p_l1734_7752b93034_1, local_t2p_l1735_548abfbf50_2, local_t2p_l1736_d5257b47c1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1736_d5257b47c1_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1733_9f592727ef_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1734_7752b93034_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1736_d5257b47c1_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1736_d5257b47c1_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1736_d5257b47c1_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1736_d5257b47c1_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_094010beaf(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e04a5cff67 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e04a5cff67(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e04a5cff67"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e04a5cff67, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e04a5cff67:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e04a5cff67 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_3e09fa595f.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_34eba6d1b8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_34eba6d1b8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_34eba6d1b8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_34eba6d1b8, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_34eba6d1b8:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_34eba6d1b8 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c796aec999.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_66a63f9b24 = False
def fn____npm_cache_packages_e149b34141797f1bdf_66a63f9b24(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_66a63f9b24"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_66a63f9b24, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_66a63f9b24:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_66a63f9b24 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("minContributor")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e1852ed7b3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e1852ed7b3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e1852ed7b3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e1852ed7b3, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e1852ed7b3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e1852ed7b3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("stringProcessor")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4370ab81b2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4370ab81b2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4370ab81b2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4370ab81b2, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4370ab81b2:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4370ab81b2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("numberProcessor")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_94840dd256 = False
def fn____npm_cache_packages_e149b34141797f1bdf_94840dd256(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_94840dd256"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_94840dd256, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_94840dd256:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_94840dd256 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("templateLiteralProcessor")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_baff276028 = False
def fn____npm_cache_packages_e149b34141797f1bdf_baff276028(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_baff276028"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_baff276028, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_baff276028:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_baff276028 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("prefaultProcessor")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6fabe2c2a1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6fabe2c2a1(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6fabe2c2a1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6fabe2c2a1, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6fabe2c2a1:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6fabe2c2a1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("catchProcessor")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f319efe72c = False
def fn____npm_cache_packages_e149b34141797f1bdf_f319efe72c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f319efe72c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f319efe72c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f319efe72c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f319efe72c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("optionalProcessor")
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
