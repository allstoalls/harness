# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_68426825a9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_68426825a9(state, local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_2, local_t2p_l30_f4b3324412_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_68426825a9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_68426825a9, unit_0fd696333616, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_9418e6777684, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_68426825a9:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_c as unit_9418e6777684
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_68426825a9 = True
    with state._heap.frame(state, (local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_2, local_t2p_l30_f4b3324412_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("opts")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l31_c45a39a612_7 = value_7
                _roots.scopes[-1].append(local_t2p_l31_c45a39a612_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = _Cell("qualified")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l32_adacdc6612_11 = value_11
                _roots.scopes[-1].append(local_t2p_l32_adacdc6612_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("timeRegex")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l33_2273933e52_15 = value_15
                _roots.scopes[-1].append(local_t2p_l33_2273933e52_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l31_c45a39a612_7
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    try:
                        value_19 = "Z"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                        value_21 = _Cell(value_20)
                        value_22 = _Vector([value_21], 1)
                        local_t2p_l34_ff37ecc8ca_22 = _roots.bind(_Cell(value_22))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = _roots.keep(local_t2p_l34_ff37ecc8ca_22)
                    value_25 = value_24
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l30_f4b3324412_3.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("offset")
                _stmt_stack[-1].append(value_32)
                value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_34)
                if value_35:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_36 = local_t2p_l31_c45a39a612_7
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37)
                                _stmt_stack[-1].append(value_38)
                                local_t2p_l35_b2aa569bbd_38 = value_38
                                _roots.scopes[-1].append(local_t2p_l35_b2aa569bbd_38)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_40 = local_t2p_l35_b2aa569bbd_38
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = "push"
                                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_41, value_44)
                                _stmt_stack[-1].append(value_45)
                                local_t2p_l36_817f2a98e4_45 = value_45
                                _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_45)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_47 = local_t2p_l35_b2aa569bbd_38
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = local_t2p_l36_817f2a98e4_45
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_48, value_50)
                                _stmt_stack[-1].append(value_51)
                                local_t2p_l37_91a9f6584d_51 = value_51
                                _roots.scopes[-1].append(local_t2p_l37_91a9f6584d_51)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_53 = local_t2p_l37_91a9f6584d_51
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = local_t2p_l35_b2aa569bbd_38
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = local_t2p_l36_817f2a98e4_45
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            with _roots.heap.scope_context:
                                try:
                                    value_59 = "([+-](?:[01]\\d|2[0-3]):[0-5]\\d)"
                                    value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
                                    value_61 = _Cell(value_60)
                                    value_62 = _Vector([value_61], 1)
                                    local_t2p_l38_1ba6fabe56_62 = _roots.bind(_Cell(value_62))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_64 = _roots.keep(local_t2p_l38_1ba6fabe56_62)
                                value_65 = value_64
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_54, value_56, value_58, value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = value_67
                    except (_Return, _Thrown) as _stmt_error:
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
                value_69 = local_t2p_l32_adacdc6612_11
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = ""
                value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:8201")
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell("timeSource")
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(1.0)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell("function timeSource(args) {\n    const hhmm = `(?:[01]\\\\d|2[0-3]):[0-5]\\\\d`;\n    const regex = typeof args.precision === \"number\"\n        ? args.precision === -1\n            ? `${hhmm}`\n            : args.precision === 0\n                ? `${hhmm}:[0-5]\\\\d`\n                : `${hhmm}:[0-5]\\\\d\\\\.\\\\d{${args.precision}}`\n        : args.seconds\n            ? `${hhmm}:[0-5]\\\\d(?:\\\\.\\\\d+)?`\n            : `${hhmm}(?::[0-5]\\\\d(?:\\\\.\\\\d+)?)?`;\n    return regex;\n}")
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(True)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(True)
                _stmt_stack[-1].append(value_79)
                def value_80():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_1b8ce3e1e1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_80()
                    return _Function(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_1b8ce3e1e1, invoke, clone, state._function_code(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_1b8ce3e1e1), (state, ))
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
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_87 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_87)
                                local_t2p_l39_f5e4bdac94_87 = value_87
                                _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_87)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_89 = local_t2p_l39_f5e4bdac94_87
                                value_90 = _Cell(value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = _Cell("precision")
                                _stmt_stack[-1].append(value_91)
                                value_92 = local_t2p_l30_f4b3324412_3.get()
                                _stmt_stack[-1].append(value_92)
                                value_93 = _Cell(value_92)
                                _stmt_stack[-1].append(value_93)
                                value_94 = _Cell("precision")
                                _stmt_stack[-1].append(value_94)
                                value_95 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_93, value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = _Cell(value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_90, value_91, value_96)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_98 = local_t2p_l39_f5e4bdac94_87
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = _Cell("seconds")
                                _stmt_stack[-1].append(value_100)
                                value_101 = True
                                value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_101,))
                                _stmt_stack[-1].append(value_102)
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_99, value_100, value_103)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_105 = local_t2p_l39_f5e4bdac94_87
                            value_106 = value_105
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = _roots.keep(_Vector([value_107], 1))
                        local_t2p_l40_8779ef86a9_108 = _roots.bind(_Cell(value_108))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_110 = _roots.keep(local_t2p_l40_8779ef86a9_108)
                    value_111 = value_110
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell("timeSource")
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(True)
                _stmt_stack[-1].append(value_114)
                value_115 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_84, value_86, value_112, value_113, value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_73, value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = "(?:"
                value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_121,))
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_124 = local_t2p_l31_c45a39a612_7
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_125)
                        _stmt_stack[-1].append(value_126)
                        local_t2p_l41_2e65edf862_126 = value_126
                        _roots.scopes[-1].append(local_t2p_l41_2e65edf862_126)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_128 = local_t2p_l41_2e65edf862_126
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = "join"
                        value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_130,))
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_129, value_132)
                        _stmt_stack[-1].append(value_133)
                        local_t2p_l42_cf6373f4d7_133 = value_133
                        _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_133)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_135 = local_t2p_l41_2e65edf862_126
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = local_t2p_l42_cf6373f4d7_133
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_136, value_138)
                        _stmt_stack[-1].append(value_139)
                        local_t2p_l43_afdf41e8b9_139 = value_139
                        _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_139)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_141 = local_t2p_l43_afdf41e8b9_139
                    value_142 = _Cell(value_141)
                    _stmt_stack[-1].append(value_142)
                    value_143 = local_t2p_l41_2e65edf862_126
                    value_144 = _Cell(value_143)
                    _stmt_stack[-1].append(value_144)
                    value_145 = local_t2p_l42_cf6373f4d7_133
                    value_146 = _Cell(value_145)
                    _stmt_stack[-1].append(value_146)
                    with _roots.heap.scope_context:
                        try:
                            value_147 = "|"
                            value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_147,))
                            value_149 = _Cell(value_148)
                            value_150 = _Vector([value_149], 1)
                            local_t2p_l44_98e87f3811_150 = _roots.bind(_Cell(value_150))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_152 = _roots.keep(local_t2p_l44_98e87f3811_150)
                        value_153 = value_152
                    value_154 = _Cell(value_153)
                    _stmt_stack[-1].append(value_154)
                    value_155 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_142, value_144, value_146, value_154)
                    _stmt_stack[-1].append(value_155)
                    value_156 = value_155
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = ")"
                value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_160,))
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_159, value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_123, value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_120, value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_70, value_168)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_170 = local_t2p_l33_2273933e52_15
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = local_t2p_l30_f4b3324412_3.get()
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell("local")
                _stmt_stack[-1].append(value_174)
                value_175 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_173, value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_176)
                if value_177:
                    value_179 = ""
                    value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_179,))
                    _stmt_stack[-1].append(value_180)
                    value_181 = _Cell(value_180)
                    _stmt_stack[-1].append(value_181)
                    value_182 = local_t2p_l32_adacdc6612_11
                    value_183 = _Cell(value_182)
                    _stmt_stack[-1].append(value_183)
                    value_184 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_183)
                    _stmt_stack[-1].append(value_184)
                    value_185 = _Cell(value_184)
                    _stmt_stack[-1].append(value_185)
                    value_186 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_185)
                    _stmt_stack[-1].append(value_186)
                    value_187 = _Cell(value_186)
                    _stmt_stack[-1].append(value_187)
                    value_188 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_181, value_187)
                    _stmt_stack[-1].append(value_188)
                    value_189 = _Cell(value_188)
                    _stmt_stack[-1].append(value_189)
                    value_190 = "|"
                    value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_190,))
                    _stmt_stack[-1].append(value_191)
                    value_192 = _Cell(value_191)
                    _stmt_stack[-1].append(value_192)
                    value_193 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:8201")
                    _stmt_stack[-1].append(value_193)
                    value_194 = _Cell("timeSource")
                    _stmt_stack[-1].append(value_194)
                    value_195 = _Cell(1.0)
                    _stmt_stack[-1].append(value_195)
                    value_196 = _Cell("function timeSource(args) {\n    const hhmm = `(?:[01]\\\\d|2[0-3]):[0-5]\\\\d`;\n    const regex = typeof args.precision === \"number\"\n        ? args.precision === -1\n            ? `${hhmm}`\n            : args.precision === 0\n                ? `${hhmm}:[0-5]\\\\d`\n                : `${hhmm}:[0-5]\\\\d\\\\.\\\\d{${args.precision}}`\n        : args.seconds\n            ? `${hhmm}:[0-5]\\\\d(?:\\\\.\\\\d+)?`\n            : `${hhmm}(?::[0-5]\\\\d(?:\\\\.\\\\d+)?)?`;\n    return regex;\n}")
                    _stmt_stack[-1].append(value_196)
                    value_197 = _Cell(True)
                    _stmt_stack[-1].append(value_197)
                    value_198 = _Cell(True)
                    _stmt_stack[-1].append(value_198)
                    def value_199():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_1b8ce3e1e1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_199()
                        return _Function(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_1b8ce3e1e1, invoke, clone, state._function_code(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_1b8ce3e1e1), (state, ))
                    value_200 = _roots.keep(value_199())
                    value_201 = _Cell(value_200)
                    _stmt_stack[-1].append(value_201)
                    value_202 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_193, value_194, value_195, value_196, value_197, value_198, value_201)
                    _stmt_stack[-1].append(value_202)
                    value_203 = _Cell(value_202)
                    _stmt_stack[-1].append(value_203)
                    value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_204)
                    value_205 = _Cell(value_204)
                    _stmt_stack[-1].append(value_205)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_206 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_206)
                                    local_t2p_l45_43479e4ff3_206 = value_206
                                    _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_206)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_208 = local_t2p_l45_43479e4ff3_206
                                    value_209 = _Cell(value_208)
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = _Cell("precision")
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = local_t2p_l30_f4b3324412_3.get()
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = _Cell(value_211)
                                    _stmt_stack[-1].append(value_212)
                                    value_213 = _Cell("precision")
                                    _stmt_stack[-1].append(value_213)
                                    value_214 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_212, value_213)
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = _Cell(value_214)
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_209, value_210, value_215)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_217 = local_t2p_l45_43479e4ff3_206
                                value_218 = value_217
                            value_219 = _Cell(value_218)
                            _stmt_stack[-1].append(value_219)
                            value_220 = _roots.keep(_Vector([value_219], 1))
                            local_t2p_l46_1d7e83e9bb_220 = _roots.bind(_Cell(value_220))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_222 = _roots.keep(local_t2p_l46_1d7e83e9bb_220)
                        value_223 = value_222
                    value_224 = _Cell(value_223)
                    _stmt_stack[-1].append(value_224)
                    value_225 = _Cell("timeSource")
                    _stmt_stack[-1].append(value_225)
                    value_226 = _Cell(True)
                    _stmt_stack[-1].append(value_226)
                    value_227 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_203, value_205, value_224, value_225, value_226)
                    _stmt_stack[-1].append(value_227)
                    value_228 = _Cell(value_227)
                    _stmt_stack[-1].append(value_228)
                    value_229 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_228)
                    _stmt_stack[-1].append(value_229)
                    value_230 = _Cell(value_229)
                    _stmt_stack[-1].append(value_230)
                    value_231 = ""
                    value_232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_231,))
                    _stmt_stack[-1].append(value_232)
                    value_233 = _Cell(value_232)
                    _stmt_stack[-1].append(value_233)
                    value_234 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_230, value_233)
                    _stmt_stack[-1].append(value_234)
                    value_235 = _Cell(value_234)
                    _stmt_stack[-1].append(value_235)
                    value_236 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_192, value_235)
                    _stmt_stack[-1].append(value_236)
                    value_237 = _Cell(value_236)
                    _stmt_stack[-1].append(value_237)
                    value_238 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_189, value_237)
                    _stmt_stack[-1].append(value_238)
                    value_178 = value_238
                else:
                    value_239 = local_t2p_l32_adacdc6612_11
                    value_240 = _Cell(value_239)
                    _stmt_stack[-1].append(value_240)
                    value_241 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_240)
                    _stmt_stack[-1].append(value_241)
                    value_178 = value_241
                value_242 = _Cell(value_178)
                _stmt_stack[-1].append(value_242)
                value_243 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_171, value_242)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_244 = _Cell("RegExp")
                _stmt_stack[-1].append(value_244)
                value_245 = _Cell(True)
                _stmt_stack[-1].append(value_245)
                value_246 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_244, value_245)
                _stmt_stack[-1].append(value_246)
                value_247 = _Cell(value_246)
                _stmt_stack[-1].append(value_247)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_248 = "^"
                        value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_248,))
                        _stmt_stack[-1].append(value_249)
                        value_250 = _Cell(value_249)
                        _stmt_stack[-1].append(value_250)
                        value_251 = state.global____npm_cache_packages_e149b34141797f1bdf_24160ac99d.get()
                        _stmt_stack[-1].append(value_251)
                        value_252 = _Cell(value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = _Cell("dateSource")
                        _stmt_stack[-1].append(value_253)
                        value_254 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_252, value_253)
                        _stmt_stack[-1].append(value_254)
                        value_255 = _Cell(value_254)
                        _stmt_stack[-1].append(value_255)
                        value_256 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_255)
                        _stmt_stack[-1].append(value_256)
                        value_257 = _Cell(value_256)
                        _stmt_stack[-1].append(value_257)
                        value_258 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_250, value_257)
                        _stmt_stack[-1].append(value_258)
                        value_259 = _Cell(value_258)
                        _stmt_stack[-1].append(value_259)
                        value_260 = "T(?:"
                        value_261 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_260,))
                        _stmt_stack[-1].append(value_261)
                        value_262 = _Cell(value_261)
                        _stmt_stack[-1].append(value_262)
                        value_263 = local_t2p_l33_2273933e52_15
                        value_264 = _Cell(value_263)
                        _stmt_stack[-1].append(value_264)
                        value_265 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_264)
                        _stmt_stack[-1].append(value_265)
                        value_266 = _Cell(value_265)
                        _stmt_stack[-1].append(value_266)
                        value_267 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_266)
                        _stmt_stack[-1].append(value_267)
                        value_268 = _Cell(value_267)
                        _stmt_stack[-1].append(value_268)
                        value_269 = ")$"
                        value_270 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_269,))
                        _stmt_stack[-1].append(value_270)
                        value_271 = _Cell(value_270)
                        _stmt_stack[-1].append(value_271)
                        value_272 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_268, value_271)
                        _stmt_stack[-1].append(value_272)
                        value_273 = _Cell(value_272)
                        _stmt_stack[-1].append(value_273)
                        value_274 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_262, value_273)
                        _stmt_stack[-1].append(value_274)
                        value_275 = _Cell(value_274)
                        _stmt_stack[-1].append(value_275)
                        value_276 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_259, value_275)
                        _stmt_stack[-1].append(value_276)
                        value_277 = _Cell(value_276)
                        _stmt_stack[-1].append(value_277)
                        value_278 = _roots.keep(_Vector([value_277], 1))
                        local_t2p_l47_e24738c294_278 = _roots.bind(_Cell(value_278))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_280 = _roots.keep(local_t2p_l47_e24738c294_278)
                    value_281 = value_280
                value_282 = _Cell(value_281)
                _stmt_stack[-1].append(value_282)
                value_283 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_247, value_282)
                _stmt_stack[-1].append(value_283)
                _roots.operands[0].append(value_283)
                return value_283
            except (_Return, _Thrown) as _stmt_error:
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
                value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_284)
                return value_284
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_81c40b281b = False
def fn____npm_cache_packages_e149b34141797f1bdf_81c40b281b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_81c40b281b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_81c40b281b, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_81c40b281b:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_81c40b281b = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_7403b64ebb.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_24d9e0c386 = False
def fn____npm_cache_packages_e149b34141797f1bdf_24d9e0c386(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_24d9e0c386"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_24d9e0c386, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_24d9e0c386:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_24d9e0c386 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e75c696ace.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_75dfdb07f1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_75dfdb07f1(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_75dfdb07f1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_75dfdb07f1, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_75dfdb07f1:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_75dfdb07f1 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_6899f0039f.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e32162666c = False
def fn____npm_cache_packages_e149b34141797f1bdf_e32162666c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e32162666c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e32162666c, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e32162666c:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e32162666c = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c5ffcd2bcb.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_83f4288c95 = False
def fn____npm_cache_packages_e149b34141797f1bdf_83f4288c95(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_83f4288c95"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_83f4288c95, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_83f4288c95:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_83f4288c95 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_57029946c7.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_907a9b33fe = False
def fn____npm_cache_packages_e149b34141797f1bdf_907a9b33fe(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_907a9b33fe"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_907a9b33fe, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_907a9b33fe:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_907a9b33fe = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("duration")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_403777b00e = False
def fn____npm_cache_packages_e149b34141797f1bdf_403777b00e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_403777b00e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_403777b00e, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_403777b00e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_403777b00e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("html5Email")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d5846c7f18 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d5846c7f18(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d5846c7f18"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d5846c7f18, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d5846c7f18:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d5846c7f18 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("integer")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_04618250b6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_04618250b6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_04618250b6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_04618250b6, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_04618250b6:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_04618250b6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("sha256_base64")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_99954179ae = False
def fn____npm_cache_packages_e149b34141797f1bdf_99954179ae(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_99954179ae"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_99954179ae, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_99954179ae:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_99954179ae = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("sha512_base64url")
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
