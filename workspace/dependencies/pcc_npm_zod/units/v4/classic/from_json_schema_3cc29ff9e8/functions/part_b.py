# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_c81abe22b8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c81abe22b8(state, local_t2p_l148_6d4368a803_0, local_t2p_l149_a3697c3e83_1, local_t2p_l150_e87f8ce08f_2, local_t2p_l151_9fc4f6207a_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c81abe22b8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c81abe22b8, unit_232313f05355, unit_4d89f1d7a209, unit_84a57eab5fce, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c81abe22b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_d as unit_84a57eab5fce
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c81abe22b8 = True
    with state._heap.frame(state, (local_t2p_l148_6d4368a803_0, local_t2p_l149_a3697c3e83_1, local_t2p_l150_e87f8ce08f_2, local_t2p_l151_9fc4f6207a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l151_9fc4f6207a_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_6)
                        value_8 = value_7
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "object"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_10, value_13)
                        value_15 = not (value_14)
                        value_16 = value_15
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l152_3241db987f_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l152_3241db987f_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = local_t2p_l152_3241db987f_17
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_20)
                    if value_21:
                        value_23 = local_t2p_l152_3241db987f_17
                        value_22 = value_23
                    else:
                        value_24 = local_t2p_l151_9fc4f6207a_3.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_25, value_27)
                        value_29 = value_28
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
                        _stmt_stack[-1].append(value_30)
                        value_22 = value_30
                    value_31 = _roots.keep(value_22)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_32)
                if value_33:
                    try:
                        value_34 = False
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_34,))
                        _roots.operands[0].append(value_35)
                        return value_35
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_36 = _Cell("Array")
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(True)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_36, value_37)
                        _stmt_stack[-1].append(value_38)
                        local_t2p_l153_32630c5be0_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l153_32630c5be0_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l153_32630c5be0_38
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = "isArray"
                        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_41, value_44)
                        _stmt_stack[-1].append(value_45)
                        local_t2p_l154_d6377fcd0c_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l154_d6377fcd0c_45)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l153_32630c5be0_38
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l154_d6377fcd0c_45
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_48, value_50)
                        _stmt_stack[-1].append(value_51)
                        local_t2p_l155_a896252f35_51 = value_51
                        _roots.scopes[-1].append(local_t2p_l155_a896252f35_51)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_53 = local_t2p_l155_a896252f35_51
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = local_t2p_l153_32630c5be0_38
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = local_t2p_l154_d6377fcd0c_45
                    value_58 = _Cell(value_57)
                    _stmt_stack[-1].append(value_58)
                    with _roots.heap.scope_context:
                        try:
                            value_59 = local_t2p_l151_9fc4f6207a_3.get()
                            value_60 = _Cell(value_59)
                            value_61 = _Vector([value_60], 1)
                            local_t2p_l156_cfe87aebb9_61 = _roots.bind(_Cell(value_61))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_63 = _roots.keep(local_t2p_l156_cfe87aebb9_61)
                        value_64 = value_63
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_54, value_56, value_58, value_65)
                    _stmt_stack[-1].append(value_66)
                    value_67 = value_66
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_68)
                if value_69:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_70 = local_t2p_l151_9fc4f6207a_3.get()
                                local_t2p_l157_50fb04dc1b_70 = value_70
                                _roots.scopes[-1].append(local_t2p_l157_50fb04dc1b_70)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_72 = local_t2p_l157_50fb04dc1b_70
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = "some"
                                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_73, value_76)
                                _stmt_stack[-1].append(value_77)
                                local_t2p_l158_d72a5b5a82_77 = value_77
                                _roots.scopes[-1].append(local_t2p_l158_d72a5b5a82_77)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_79 = local_t2p_l157_50fb04dc1b_70
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = local_t2p_l158_d72a5b5a82_77
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_80, value_82)
                                _stmt_stack[-1].append(value_83)
                                local_t2p_l159_6525af1b89_83 = value_83
                                _roots.scopes[-1].append(local_t2p_l159_6525af1b89_83)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_85 = local_t2p_l159_6525af1b89_83
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = local_t2p_l157_50fb04dc1b_70
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = local_t2p_l158_d72a5b5a82_77
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_91 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:8247")
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell("containsRef")
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell("function containsRef(value) {\n    if (typeof value !== \"object\" || value === null)\n        return false;\n    if (Array.isArray(value))\n        return value.some(containsRef);\n    if (typeof value.$ref === \"string\")\n        return true;\n    return Object.entries(value).some(([key, sub]) => {\n        if (SCHEMA_KEYWORDS.has(key))\n            return containsRef(sub);\n        if (!SCHEMA_MAP_KEYWORDS.has(key) || typeof sub !== \"object\" || sub === null)\n            return false;\n        return Object.values(sub).some(containsRef);\n    });\n}")
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = _Cell(True)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell(True)
                                    _stmt_stack[-1].append(value_96)
                                    def value_97():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_97()
                                        return _Function(unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4, invoke, clone, state._function_code(unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4), (state, ))
                                    value_98 = _roots.keep(value_97())
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_91, value_92, value_93, value_94, value_95, value_96, value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _roots.keep(_Vector([value_101], 1))
                                    local_t2p_l160_dba3228c45_102 = _roots.bind(_Cell(value_102))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_104 = _roots.keep(local_t2p_l160_dba3228c45_102)
                                value_105 = value_104
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_86, value_88, value_90, value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = value_107
                        _roots.operands[0].append(value_108)
                        return value_108
                    except (_Return, _Thrown) as _stmt_error:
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
                value_109 = local_t2p_l151_9fc4f6207a_3.get()
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell("$ref")
                _stmt_stack[-1].append(value_111)
                value_112 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_110, value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_113)
                value_115 = value_114
                value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = "string"
                value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_117, value_120)
                value_122 = value_121
                value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_122,))
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_124)
                if value_125:
                    try:
                        value_126 = True
                        value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_126,))
                        _roots.operands[0].append(value_127)
                        return value_127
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_128 = _Cell("Object")
                                _stmt_stack[-1].append(value_128)
                                value_129 = _Cell(True)
                                _stmt_stack[-1].append(value_129)
                                value_130 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_128, value_129)
                                _stmt_stack[-1].append(value_130)
                                local_t2p_l161_56399994a4_130 = value_130
                                _roots.scopes[-1].append(local_t2p_l161_56399994a4_130)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_132 = local_t2p_l161_56399994a4_130
                                value_133 = _Cell(value_132)
                                _stmt_stack[-1].append(value_133)
                                value_134 = "entries"
                                value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_134,))
                                _stmt_stack[-1].append(value_135)
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_133, value_136)
                                _stmt_stack[-1].append(value_137)
                                local_t2p_l162_8080691cd2_137 = value_137
                                _roots.scopes[-1].append(local_t2p_l162_8080691cd2_137)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_139 = local_t2p_l161_56399994a4_130
                                value_140 = _Cell(value_139)
                                _stmt_stack[-1].append(value_140)
                                value_141 = local_t2p_l162_8080691cd2_137
                                value_142 = _Cell(value_141)
                                _stmt_stack[-1].append(value_142)
                                value_143 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_140, value_142)
                                _stmt_stack[-1].append(value_143)
                                local_t2p_l163_2b47db7f96_143 = value_143
                                _roots.scopes[-1].append(local_t2p_l163_2b47db7f96_143)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_145 = local_t2p_l163_2b47db7f96_143
                            value_146 = _Cell(value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = local_t2p_l161_56399994a4_130
                            value_148 = _Cell(value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = local_t2p_l162_8080691cd2_137
                            value_150 = _Cell(value_149)
                            _stmt_stack[-1].append(value_150)
                            with _roots.heap.scope_context:
                                try:
                                    value_151 = local_t2p_l151_9fc4f6207a_3.get()
                                    value_152 = _Cell(value_151)
                                    value_153 = _Vector([value_152], 1)
                                    local_t2p_l164_eedf7b2887_153 = _roots.bind(_Cell(value_153))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_155 = _roots.keep(local_t2p_l164_eedf7b2887_153)
                                value_156 = value_155
                            value_157 = _Cell(value_156)
                            _stmt_stack[-1].append(value_157)
                            value_158 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_146, value_148, value_150, value_157)
                            _stmt_stack[-1].append(value_158)
                            value_159 = value_158
                        local_t2p_l165_e9f40e69ab_159 = value_159
                        _roots.scopes[-1].append(local_t2p_l165_e9f40e69ab_159)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_161 = local_t2p_l165_e9f40e69ab_159
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = "some"
                        value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_163,))
                        _stmt_stack[-1].append(value_164)
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        value_166 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_162, value_165)
                        _stmt_stack[-1].append(value_166)
                        local_t2p_l166_17780fbaaa_166 = value_166
                        _roots.scopes[-1].append(local_t2p_l166_17780fbaaa_166)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_168 = local_t2p_l165_e9f40e69ab_159
                        value_169 = _Cell(value_168)
                        _stmt_stack[-1].append(value_169)
                        value_170 = local_t2p_l166_17780fbaaa_166
                        value_171 = _Cell(value_170)
                        _stmt_stack[-1].append(value_171)
                        value_172 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_169, value_171)
                        _stmt_stack[-1].append(value_172)
                        local_t2p_l167_539316a31d_172 = value_172
                        _roots.scopes[-1].append(local_t2p_l167_539316a31d_172)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_174 = local_t2p_l167_539316a31d_172
                    value_175 = _Cell(value_174)
                    _stmt_stack[-1].append(value_175)
                    value_176 = local_t2p_l165_e9f40e69ab_159
                    value_177 = _Cell(value_176)
                    _stmt_stack[-1].append(value_177)
                    value_178 = local_t2p_l166_17780fbaaa_166
                    value_179 = _Cell(value_178)
                    _stmt_stack[-1].append(value_179)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_180 = _Cell("")
                            _stmt_stack[-1].append(value_180)
                            value_181 = _Cell(1.0)
                            _stmt_stack[-1].append(value_181)
                            value_182 = _Cell("([key, sub]) => {\n        if (SCHEMA_KEYWORDS.has(key))\n            return containsRef(sub);\n        if (!SCHEMA_MAP_KEYWORDS.has(key) || typeof sub !== \"object\" || sub === null)\n            return false;\n        return Object.values(sub).some(containsRef);\n    }")
                            _stmt_stack[-1].append(value_182)
                            value_183 = _Cell(False)
                            _stmt_stack[-1].append(value_183)
                            value_184 = _Cell(True)
                            _stmt_stack[-1].append(value_184)
                            def value_185():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return fn____npm_cache_packages_e149b34141797f1bdf_f44f86b2af(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_185()
                                return _Function(fn____npm_cache_packages_e149b34141797f1bdf_f44f86b2af, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_f44f86b2af), (state, ))
                            value_186 = _roots.keep(value_185())
                            value_187 = _Cell(value_186)
                            _stmt_stack[-1].append(value_187)
                            value_188 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_180, value_181, value_182, value_183, value_184, value_187)
                            _stmt_stack[-1].append(value_188)
                            value_189 = _Cell(value_188)
                            _stmt_stack[-1].append(value_189)
                            value_190 = _roots.keep(_Vector([value_189], 1))
                            local_t2p_l168_b0cb593167_190 = _roots.bind(_Cell(value_190))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_192 = _roots.keep(local_t2p_l168_b0cb593167_190)
                        value_193 = value_192
                    value_194 = _Cell(value_193)
                    _stmt_stack[-1].append(value_194)
                    value_195 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_175, value_177, value_179, value_194)
                    _stmt_stack[-1].append(value_195)
                    value_196 = value_195
                _roots.operands[0].append(value_196)
                return value_196
            except (_Return, _Thrown) as _stmt_error:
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
                value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_197)
                return value_197
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_44b9bc012e = False
def fn____npm_cache_packages_e149b34141797f1bdf_44b9bc012e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_44b9bc012e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_44b9bc012e, unit_c6a971e3d376
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_44b9bc012e:
        from pcc_npm_zod.units.v4.core import registries_6ce8e88ea1 as unit_c6a971e3d376
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_44b9bc012e = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_43669fa668.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f44f86b2af = False
def fn____npm_cache_packages_e149b34141797f1bdf_f44f86b2af(state, local_t2p_l1284_8eb395771a_0, local_t2p_l1285_349f76df3f_1, local_t2p_l1286_6858a65314_2, local_t2p_l1287_6c91ae2312_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f44f86b2af"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f44f86b2af, unit_4dccb6f79061, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f44f86b2af:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_8 as unit_4dccb6f79061
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f44f86b2af = True
    with state._heap.frame(state, (local_t2p_l1284_8eb395771a_0, local_t2p_l1285_349f76df3f_1, local_t2p_l1286_6858a65314_2, local_t2p_l1287_6c91ae2312_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1287_6c91ae2312_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1284_8eb395771a_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1285_349f76df3f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1287_6c91ae2312_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_4dccb6f79061.fn____npm_cache_packages_e149b34141797f1bdf_9724905595(state, value_6, value_8, value_10, value_15)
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

def fn____npm_cache_packages_e149b34141797f1bdf_3b0707b89e(state, local_t2p_l1288_bb17b16ab2_0, local_t2p_l1289_4acf7b4858_1, local_t2p_l1290_1f4f246d68_2, local_t2p_l1291_6c83bfb5c3_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3b0707b89e"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = local_t2p_l1291_6c83bfb5c3_3.get()
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l1288_bb17b16ab2_0, local_t2p_l1289_4acf7b4858_1, local_t2p_l1290_1f4f246d68_2, local_t2p_l1291_6c83bfb5c3_3, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_198d139fa5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_198d139fa5(state, local_t2p_l1527_b5c3df7bb0_0, local_t2p_l1528_573427bb05_1, local_t2p_l1529_2cdfe32e2a_2, local_t2p_l1530_bff00b1b89_3, local_t2p_l1531_b5bcb4915c_4, local_t2p_l1532_3de3f6f628_5, local_t2p_l1533_4e7cc570f9_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_198d139fa5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_198d139fa5, unit_c5fed1039dd5, unit_e59b7b5ab8ee
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_198d139fa5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_7 as unit_e59b7b5ab8ee
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_198d139fa5 = True
    with state._heap.frame(state, (local_t2p_l1527_b5c3df7bb0_0, local_t2p_l1528_573427bb05_1, local_t2p_l1529_2cdfe32e2a_2, local_t2p_l1530_bff00b1b89_3, local_t2p_l1531_b5bcb4915c_4, local_t2p_l1532_3de3f6f628_5, local_t2p_l1533_4e7cc570f9_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1527_b5c3df7bb0_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1528_573427bb05_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1529_2cdfe32e2a_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1533_4e7cc570f9_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1530_bff00b1b89_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1531_b5bcb4915c_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1533_4e7cc570f9_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_e59b7b5ab8ee.fn____npm_cache_packages_e149b34141797f1bdf_90cdadaa15(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            except (_Return, _Thrown) as _stmt_error:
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
