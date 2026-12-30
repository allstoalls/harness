# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_immer._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_immer import _values as _storage
_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7ccb05c991 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_7ccb05c991(state, local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1, local_t2p_l34_ff37ecc8ca_2, local_t2p_l35_b2aa569bbd_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_7ccb05c991"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7ccb05c991, unit_014911dcc996, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7ccb05c991:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7ccb05c991 = True
    with state._heap.frame(state, (local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1, local_t2p_l34_ff37ecc8ca_2, local_t2p_l35_b2aa569bbd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("proto")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l36_817f2a98e4_7 = value_7
                _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = _Cell("Ctor")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l37_91a9f6584d_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("ctorString")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l38_1ba6fabe56_15 = value_15
                _roots.scopes[-1].append(local_t2p_l38_1ba6fabe56_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_17 = local_t2p_l35_b2aa569bbd_3.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_18)
                        value_20 = not (value_19)
                        value_21 = value_20
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_21,))
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l39_f5e4bdac94_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l39_f5e4bdac94_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_25)
                    if value_26:
                        value_28 = local_t2p_l39_f5e4bdac94_22
                        value_27 = value_28
                    else:
                        value_29 = local_t2p_l35_b2aa569bbd_3.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_30)
                        value_32 = value_31
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = "object"
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_34, value_37)
                        value_39 = not (value_38)
                        value_40 = value_39
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_40,))
                        _stmt_stack[-1].append(value_41)
                        value_27 = value_41
                    value_42 = _roots.keep(value_27)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_43)
                if value_44:
                    try:
                        value_45 = False
                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
                        _roots.operands[0].append(value_46)
                        return value_46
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
                value_47 = local_t2p_l36_817f2a98e4_7
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_49 = _Cell("Object")
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(True)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_49, value_50)
                        _stmt_stack[-1].append(value_51)
                        local_t2p_l40_8779ef86a9_51 = value_51
                        _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_51)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_53 = local_t2p_l40_8779ef86a9_51
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = "getPrototypeOf"
                        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_54, value_57)
                        _stmt_stack[-1].append(value_58)
                        local_t2p_l41_2e65edf862_58 = value_58
                        _roots.scopes[-1].append(local_t2p_l41_2e65edf862_58)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_60 = local_t2p_l40_8779ef86a9_51
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l41_2e65edf862_58
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_61, value_63)
                        _stmt_stack[-1].append(value_64)
                        local_t2p_l42_cf6373f4d7_64 = value_64
                        _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_64)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_66 = local_t2p_l42_cf6373f4d7_64
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = local_t2p_l40_8779ef86a9_51
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = local_t2p_l41_2e65edf862_58
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    with _roots.heap.scope_context:
                        try:
                            value_72 = local_t2p_l35_b2aa569bbd_3.get()
                            value_73 = _Cell(value_72)
                            value_74 = _Vector([value_73], 1)
                            local_t2p_l43_afdf41e8b9_74 = _roots.bind(_Cell(value_74))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_76 = _roots.keep(local_t2p_l43_afdf41e8b9_74)
                        value_77 = value_76
                    value_78 = _Cell(value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_67, value_69, value_71, value_78)
                    _stmt_stack[-1].append(value_79)
                    value_80 = value_79
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_48, value_81)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_83 = local_t2p_l36_817f2a98e4_7
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_86, value_88)
                        value_90 = value_89
                        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_90,))
                        _stmt_stack[-1].append(value_91)
                        local_t2p_l44_98e87f3811_91 = value_91
                        _roots.scopes[-1].append(local_t2p_l44_98e87f3811_91)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_93 = local_t2p_l44_98e87f3811_91
                    value_94 = _Cell(value_93)
                    _stmt_stack[-1].append(value_94)
                    value_95 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_94)
                    if value_95:
                        value_97 = local_t2p_l44_98e87f3811_91
                        value_96 = value_97
                    else:
                        value_98 = local_t2p_l36_817f2a98e4_7
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell("Object")
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(True)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_102, value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell("prototype")
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_105, value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_101, value_108)
                        value_110 = value_109
                        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_110,))
                        _stmt_stack[-1].append(value_111)
                        value_96 = value_111
                    value_112 = _roots.keep(value_96)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_113)
                if value_114:
                    try:
                        value_115 = True
                        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_115,))
                        _roots.operands[0].append(value_116)
                        return value_116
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
                value_117 = local_t2p_l37_91a9f6584d_11.get()
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_119 = _Cell("Object")
                                _stmt_stack[-1].append(value_119)
                                value_120 = _Cell(True)
                                _stmt_stack[-1].append(value_120)
                                value_121 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_119, value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = _Cell("hasOwnProperty")
                                _stmt_stack[-1].append(value_123)
                                value_124 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_122, value_123)
                                _stmt_stack[-1].append(value_124)
                                local_t2p_l45_43479e4ff3_124 = value_124
                                _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_124)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_126 = local_t2p_l45_43479e4ff3_124
                                value_127 = _Cell(value_126)
                                _stmt_stack[-1].append(value_127)
                                value_128 = "call"
                                value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_128,))
                                _stmt_stack[-1].append(value_129)
                                value_130 = _Cell(value_129)
                                _stmt_stack[-1].append(value_130)
                                value_131 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_127, value_130)
                                _stmt_stack[-1].append(value_131)
                                local_t2p_l46_1d7e83e9bb_131 = value_131
                                _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_131)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_133 = local_t2p_l45_43479e4ff3_124
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = local_t2p_l46_1d7e83e9bb_131
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_134, value_136)
                                _stmt_stack[-1].append(value_137)
                                local_t2p_l47_e24738c294_137 = value_137
                                _roots.scopes[-1].append(local_t2p_l47_e24738c294_137)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_139 = local_t2p_l47_e24738c294_137
                            value_140 = _Cell(value_139)
                            _stmt_stack[-1].append(value_140)
                            value_141 = local_t2p_l45_43479e4ff3_124
                            value_142 = _Cell(value_141)
                            _stmt_stack[-1].append(value_142)
                            value_143 = local_t2p_l46_1d7e83e9bb_131
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_145 = local_t2p_l36_817f2a98e4_7
                                    value_146 = _Cell(value_145)
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_146)
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = _Cell(value_147)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = "constructor"
                                    value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_149,))
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = _Cell(value_150)
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = _roots.keep(_Vector([value_148, value_151], 2))
                                    local_t2p_l48_6e13c3f6c3_152 = _roots.bind(_Cell(value_152))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_154 = _roots.keep(local_t2p_l48_6e13c3f6c3_152)
                                value_155 = value_154
                            value_156 = _Cell(value_155)
                            _stmt_stack[-1].append(value_156)
                            value_157 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_140, value_142, value_144, value_156)
                            _stmt_stack[-1].append(value_157)
                            value_158 = value_157
                        local_t2p_l49_dfa465f779_158 = value_158
                        _roots.scopes[-1].append(local_t2p_l49_dfa465f779_158)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_160 = local_t2p_l49_dfa465f779_158
                    value_161 = _Cell(value_160)
                    _stmt_stack[-1].append(value_161)
                    value_162 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_161)
                    if value_162:
                        value_164 = local_t2p_l36_817f2a98e4_7
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        value_166 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = _Cell("constructor")
                        _stmt_stack[-1].append(value_168)
                        value_169 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_167, value_168)
                        _stmt_stack[-1].append(value_169)
                        value_163 = value_169
                    else:
                        value_170 = local_t2p_l49_dfa465f779_158
                        value_163 = value_170
                    value_171 = _roots.keep(value_163)
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_118, value_172)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_174 = local_t2p_l37_91a9f6584d_11.get()
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell(value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell("Object")
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell(True)
                _stmt_stack[-1].append(value_179)
                value_180 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_178, value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_177, value_181)
                value_183 = value_182
                value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_183,))
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_185)
                if value_186:
                    try:
                        value_187 = True
                        value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_187,))
                        _roots.operands[0].append(value_188)
                        return value_188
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
                value_189 = local_t2p_l37_91a9f6584d_11.get()
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell(value_189)
                _stmt_stack[-1].append(value_190)
                value_191 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_192)
                value_194 = value_193
                value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_194,))
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell(value_195)
                _stmt_stack[-1].append(value_196)
                value_197 = "function"
                value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_197,))
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell(value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_196, value_199)
                value_201 = not (value_200)
                value_202 = value_201
                value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_202,))
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_204)
                if value_205:
                    try:
                        value_206 = False
                        value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_206,))
                        _roots.operands[0].append(value_207)
                        return value_207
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
                value_208 = local_t2p_l38_1ba6fabe56_15
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_210 = state.global____npm_cache_packages_77ff974cddf37ce0f2_baa2ea0370.get()
                        _stmt_stack[-1].append(value_210)
                        value_211 = _Cell(value_210)
                        _stmt_stack[-1].append(value_211)
                        value_212 = _Cell("cachedCtorStrings")
                        _stmt_stack[-1].append(value_212)
                        value_213 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_211, value_212)
                        _stmt_stack[-1].append(value_213)
                        local_t2p_l50_a93244f920_213 = value_213
                        _roots.scopes[-1].append(local_t2p_l50_a93244f920_213)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_215 = local_t2p_l50_a93244f920_213
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = "get"
                        value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_217,))
                        _stmt_stack[-1].append(value_218)
                        value_219 = _Cell(value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_216, value_219)
                        _stmt_stack[-1].append(value_220)
                        local_t2p_l51_495981ac44_220 = value_220
                        _roots.scopes[-1].append(local_t2p_l51_495981ac44_220)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_222 = local_t2p_l50_a93244f920_213
                        value_223 = _Cell(value_222)
                        _stmt_stack[-1].append(value_223)
                        value_224 = local_t2p_l51_495981ac44_220
                        value_225 = _Cell(value_224)
                        _stmt_stack[-1].append(value_225)
                        value_226 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_223, value_225)
                        _stmt_stack[-1].append(value_226)
                        local_t2p_l52_4223434bf1_226 = value_226
                        _roots.scopes[-1].append(local_t2p_l52_4223434bf1_226)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_228 = local_t2p_l52_4223434bf1_226
                    value_229 = _Cell(value_228)
                    _stmt_stack[-1].append(value_229)
                    value_230 = local_t2p_l50_a93244f920_213
                    value_231 = _Cell(value_230)
                    _stmt_stack[-1].append(value_231)
                    value_232 = local_t2p_l51_495981ac44_220
                    value_233 = _Cell(value_232)
                    _stmt_stack[-1].append(value_233)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_234 = local_t2p_l37_91a9f6584d_11.get()
                            _stmt_stack[-1].append(value_234)
                            value_235 = _Cell(value_234)
                            _stmt_stack[-1].append(value_235)
                            value_236 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_235)
                            _stmt_stack[-1].append(value_236)
                            value_237 = _Cell(value_236)
                            _stmt_stack[-1].append(value_237)
                            value_238 = _roots.keep(_Vector([value_237], 1))
                            local_t2p_l53_5fc9cb59f5_238 = _roots.bind(_Cell(value_238))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_240 = _roots.keep(local_t2p_l53_5fc9cb59f5_238)
                        value_241 = value_240
                    value_242 = _Cell(value_241)
                    _stmt_stack[-1].append(value_242)
                    value_243 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_229, value_231, value_233, value_242)
                    _stmt_stack[-1].append(value_243)
                    value_244 = value_243
                value_245 = _Cell(value_244)
                _stmt_stack[-1].append(value_245)
                value_246 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_209, value_245)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_247 = local_t2p_l38_1ba6fabe56_15
                value_248 = _Cell(value_247)
                _stmt_stack[-1].append(value_248)
                value_249 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_248)
                _stmt_stack[-1].append(value_249)
                value_250 = _Cell(value_249)
                _stmt_stack[-1].append(value_250)
                with _roots.heap.scope_context:
                    try:
                        value_251 = 0.0
                        value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_251,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_253)
                    value_254 = value_253
                value_255 = _Cell(value_254)
                _stmt_stack[-1].append(value_255)
                value_256 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_250, value_255)
                value_257 = value_256
                value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_257,))
                _stmt_stack[-1].append(value_258)
                value_259 = _Cell(value_258)
                _stmt_stack[-1].append(value_259)
                value_260 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_259)
                if value_260:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_261 = _Cell("Function")
                                            _stmt_stack[-1].append(value_261)
                                            value_262 = _Cell(True)
                                            _stmt_stack[-1].append(value_262)
                                            value_263 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_261, value_262)
                                            _stmt_stack[-1].append(value_263)
                                            value_264 = _Cell(value_263)
                                            _stmt_stack[-1].append(value_264)
                                            value_265 = _Cell("toString")
                                            _stmt_stack[-1].append(value_265)
                                            value_266 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_264, value_265)
                                            _stmt_stack[-1].append(value_266)
                                            local_t2p_l54_0591951947_266 = value_266
                                            _roots.scopes[-1].append(local_t2p_l54_0591951947_266)
                                        with _roots.heap.statement_context:
                                            value_268 = local_t2p_l54_0591951947_266
                                            value_269 = _Cell(value_268)
                                            _stmt_stack[-1].append(value_269)
                                            value_270 = "call"
                                            value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_270,))
                                            _stmt_stack[-1].append(value_271)
                                            value_272 = _Cell(value_271)
                                            _stmt_stack[-1].append(value_272)
                                            value_273 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_269, value_272)
                                            _stmt_stack[-1].append(value_273)
                                            local_t2p_l55_88de113ff7_273 = value_273
                                            _roots.scopes[-1].append(local_t2p_l55_88de113ff7_273)
                                        with _roots.heap.statement_context:
                                            value_275 = local_t2p_l54_0591951947_266
                                            value_276 = _Cell(value_275)
                                            _stmt_stack[-1].append(value_276)
                                            value_277 = local_t2p_l55_88de113ff7_273
                                            value_278 = _Cell(value_277)
                                            _stmt_stack[-1].append(value_278)
                                            value_279 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_276, value_278)
                                            _stmt_stack[-1].append(value_279)
                                            local_t2p_l56_3eec12e389_279 = value_279
                                            _roots.scopes[-1].append(local_t2p_l56_3eec12e389_279)
                                        value_281 = local_t2p_l56_3eec12e389_279
                                        value_282 = _Cell(value_281)
                                        _stmt_stack[-1].append(value_282)
                                        value_283 = local_t2p_l54_0591951947_266
                                        value_284 = _Cell(value_283)
                                        _stmt_stack[-1].append(value_284)
                                        value_285 = local_t2p_l55_88de113ff7_273
                                        value_286 = _Cell(value_285)
                                        _stmt_stack[-1].append(value_286)
                                        def value_287():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_288 = local_t2p_l37_91a9f6584d_11.get()
                                                    _stmt_stack[-1].append(value_288)
                                                    value_289 = _Cell(value_288)
                                                    _stmt_stack[-1].append(value_289)
                                                    value_290 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_289)
                                                    _stmt_stack[-1].append(value_290)
                                                    value_291 = _Cell(value_290)
                                                    _stmt_stack[-1].append(value_291)
                                                    value_292 = _roots.keep(_Vector([value_291], 1))
                                                    local_t2p_l57_b6d032597d_292 = _roots.bind(_Cell(value_292))
                                                value_294 = _roots.keep(local_t2p_l57_b6d032597d_292)
                                                value_295 = value_294
                                            return value_295
                                        value_296 = _roots.keep(value_287())
                                        value_297 = _Cell(value_296)
                                        _stmt_stack[-1].append(value_297)
                                        value_298 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_282, value_284, value_286, value_297)
                                        _stmt_stack[-1].append(value_298)
                                        value_299 = value_298
                                    local_t2p_l58_6c79e4146d_299 = value_299
                                    _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_299)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_301 = local_t2p_l38_1ba6fabe56_15
                                    value_302 = _Cell(value_301)
                                    _stmt_stack[-1].append(value_302)
                                    value_303 = local_t2p_l58_6c79e4146d_299
                                    value_304 = _Cell(value_303)
                                    _stmt_stack[-1].append(value_304)
                                    value_305 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_302, value_304)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_306 = local_t2p_l58_6c79e4146d_299
                                value_307 = value_306
                            value_308 = _roots.keep(value_307)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_309 = state.global____npm_cache_packages_77ff974cddf37ce0f2_baa2ea0370.get()
                                _stmt_stack[-1].append(value_309)
                                value_310 = _Cell(value_309)
                                _stmt_stack[-1].append(value_310)
                                value_311 = _Cell("cachedCtorStrings")
                                _stmt_stack[-1].append(value_311)
                                value_312 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_310, value_311)
                                _stmt_stack[-1].append(value_312)
                                local_t2p_l59_1390630493_312 = value_312
                                _roots.scopes[-1].append(local_t2p_l59_1390630493_312)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_314 = local_t2p_l59_1390630493_312
                                value_315 = _Cell(value_314)
                                _stmt_stack[-1].append(value_315)
                                value_316 = "set"
                                value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_316,))
                                _stmt_stack[-1].append(value_317)
                                value_318 = _Cell(value_317)
                                _stmt_stack[-1].append(value_318)
                                value_319 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_315, value_318)
                                _stmt_stack[-1].append(value_319)
                                local_t2p_l60_9f8a8b22eb_319 = value_319
                                _roots.scopes[-1].append(local_t2p_l60_9f8a8b22eb_319)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_321 = local_t2p_l59_1390630493_312
                                value_322 = _Cell(value_321)
                                _stmt_stack[-1].append(value_322)
                                value_323 = local_t2p_l60_9f8a8b22eb_319
                                value_324 = _Cell(value_323)
                                _stmt_stack[-1].append(value_324)
                                value_325 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_322, value_324)
                                _stmt_stack[-1].append(value_325)
                                local_t2p_l61_2f58a2b6a6_325 = value_325
                                _roots.scopes[-1].append(local_t2p_l61_2f58a2b6a6_325)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_327 = local_t2p_l61_2f58a2b6a6_325
                            value_328 = _Cell(value_327)
                            _stmt_stack[-1].append(value_328)
                            value_329 = local_t2p_l59_1390630493_312
                            value_330 = _Cell(value_329)
                            _stmt_stack[-1].append(value_330)
                            value_331 = local_t2p_l60_9f8a8b22eb_319
                            value_332 = _Cell(value_331)
                            _stmt_stack[-1].append(value_332)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_333 = local_t2p_l37_91a9f6584d_11.get()
                                    _stmt_stack[-1].append(value_333)
                                    value_334 = _Cell(value_333)
                                    _stmt_stack[-1].append(value_334)
                                    value_335 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_334)
                                    _stmt_stack[-1].append(value_335)
                                    value_336 = _Cell(value_335)
                                    _stmt_stack[-1].append(value_336)
                                    value_337 = local_t2p_l38_1ba6fabe56_15
                                    value_338 = _Cell(value_337)
                                    _stmt_stack[-1].append(value_338)
                                    value_339 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_338)
                                    _stmt_stack[-1].append(value_339)
                                    value_340 = _Cell(value_339)
                                    _stmt_stack[-1].append(value_340)
                                    value_341 = _roots.keep(_Vector([value_336, value_340], 2))
                                    local_t2p_l62_b3013a9588_341 = _roots.bind(_Cell(value_341))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_343 = _roots.keep(local_t2p_l62_b3013a9588_341)
                                value_344 = value_343
                            value_345 = _Cell(value_344)
                            _stmt_stack[-1].append(value_345)
                            value_346 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_328, value_330, value_332, value_345)
                            _stmt_stack[-1].append(value_346)
                            value_347 = value_346
                    except (_Return, _Thrown) as _stmt_error:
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
                value_348 = local_t2p_l38_1ba6fabe56_15
                value_349 = _Cell(value_348)
                _stmt_stack[-1].append(value_349)
                value_350 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_349)
                _stmt_stack[-1].append(value_350)
                value_351 = _Cell(value_350)
                _stmt_stack[-1].append(value_351)
                value_352 = state.global____npm_cache_packages_77ff974cddf37ce0f2_dad38cebab.get()
                _stmt_stack[-1].append(value_352)
                value_353 = _Cell(value_352)
                _stmt_stack[-1].append(value_353)
                value_354 = _Cell("objectCtorString")
                _stmt_stack[-1].append(value_354)
                value_355 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_353, value_354)
                _stmt_stack[-1].append(value_355)
                value_356 = _Cell(value_355)
                _stmt_stack[-1].append(value_356)
                value_357 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_351, value_356)
                value_358 = value_357
                value_359 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_358,))
                _stmt_stack[-1].append(value_359)
                _roots.operands[0].append(value_359)
                return value_359
            except (_Return, _Thrown) as _stmt_error:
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
                value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_360)
                return value_360
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ed3b03d424 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_ed3b03d424(state, local_t2p_l69_b7c6e616fa_0, local_t2p_l70_df915044d4_1, local_t2p_l71_410ee583b3_2, local_t2p_l72_8a8b358134_3, local_t2p_l73_0c46b7f83c_4, local_t2p_l74_dfd2936577_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_ed3b03d424"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ed3b03d424, unit_232313f05355, unit_2bc0b27e3f94, unit_4d89f1d7a209, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_9efdf695ef3d, unit_a28d0c353178, unit_a3f5c78ce292, unit_d3902b21be09, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ed3b03d424:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ed3b03d424 = True
    with state._heap.frame(state, (local_t2p_l69_b7c6e616fa_0, local_t2p_l70_df915044d4_1, local_t2p_l71_410ee583b3_2, local_t2p_l72_8a8b358134_3, local_t2p_l73_0c46b7f83c_4, local_t2p_l74_dfd2936577_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l74_dfd2936577_5.get()
                        local_t2p_l75_8904cfc5f1_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = local_t2p_l75_8904cfc5f1_7
                    value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_10)
                    value_11 = _storage._equal_e18b50ad06c684(value_9, value_10)
                    if value_11:
                        value_13 = True
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_12 = value_14
                    else:
                        value_15 = local_t2p_l75_8904cfc5f1_7
                        value_12 = value_15
                    value_16 = _roots.keep(value_12)
                local_t2p_l76_7abea40ec6_16 = value_16
                _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3701")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("getArchtype")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(True)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(True)
                _stmt_stack[-1].append(value_23)
                def value_24():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_24()
                    return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_18, value_19, value_20, value_21, value_22, value_23, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                with _roots.heap.scope_context:
                    try:
                        value_31 = local_t2p_l72_8a8b358134_3.get()
                        value_32 = _Cell(value_31)
                        value_33 = _Vector([value_32], 1)
                        local_t2p_l77_93acd82ba8_33 = _roots.bind(_Cell(value_33))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = _roots.keep(local_t2p_l77_93acd82ba8_33)
                    value_36 = value_35
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("getArchtype")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(True)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_28, value_30, value_37, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = 0.0
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_42,))
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_41, value_44)
                value_46 = value_45
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_46,))
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_48)
                if value_49:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_50 = _Cell("keys")
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(False)
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_50, value_51)
                            _stmt_stack[-1].append(value_52)
                            local_t2p_l78_74f2c69a00_52 = value_52
                            _roots.scopes[-1].append(local_t2p_l78_74f2c69a00_52)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_54 = local_t2p_l78_74f2c69a00_52
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = local_t2p_l76_7abea40ec6_16
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_57)
                            if value_58:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_60 = _Cell("Reflect")
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = _Cell(True)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_60, value_61)
                                        _stmt_stack[-1].append(value_62)
                                        local_t2p_l79_e582939d8a_62 = value_62
                                        _roots.scopes[-1].append(local_t2p_l79_e582939d8a_62)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_64 = local_t2p_l79_e582939d8a_62
                                        value_65 = _Cell(value_64)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = "ownKeys"
                                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = _Cell(value_67)
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_65, value_68)
                                        _stmt_stack[-1].append(value_69)
                                        local_t2p_l80_57d75c6e32_69 = value_69
                                        _roots.scopes[-1].append(local_t2p_l80_57d75c6e32_69)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_71 = local_t2p_l79_e582939d8a_62
                                        value_72 = _Cell(value_71)
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = local_t2p_l80_57d75c6e32_69
                                        value_74 = _Cell(value_73)
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_72, value_74)
                                        _stmt_stack[-1].append(value_75)
                                        local_t2p_l81_ac80d6242e_75 = value_75
                                        _roots.scopes[-1].append(local_t2p_l81_ac80d6242e_75)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_77 = local_t2p_l81_ac80d6242e_75
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = local_t2p_l79_e582939d8a_62
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = local_t2p_l80_57d75c6e32_69
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_83 = local_t2p_l72_8a8b358134_3.get()
                                            value_84 = _Cell(value_83)
                                            value_85 = _Vector([value_84], 1)
                                            local_t2p_l82_620cd159b2_85 = _roots.bind(_Cell(value_85))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_87 = _roots.keep(local_t2p_l82_620cd159b2_85)
                                        value_88 = value_87
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_78, value_80, value_82, value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = value_90
                                value_59 = value_91
                            else:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_92 = _Cell("Object")
                                        _stmt_stack[-1].append(value_92)
                                        value_93 = _Cell(True)
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_92, value_93)
                                        _stmt_stack[-1].append(value_94)
                                        local_t2p_l83_8862fa430a_94 = value_94
                                        _roots.scopes[-1].append(local_t2p_l83_8862fa430a_94)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_96 = local_t2p_l83_8862fa430a_94
                                        value_97 = _Cell(value_96)
                                        _stmt_stack[-1].append(value_97)
                                        value_98 = "keys"
                                        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_98,))
                                        _stmt_stack[-1].append(value_99)
                                        value_100 = _Cell(value_99)
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_97, value_100)
                                        _stmt_stack[-1].append(value_101)
                                        local_t2p_l84_b80febd6a6_101 = value_101
                                        _roots.scopes[-1].append(local_t2p_l84_b80febd6a6_101)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_103 = local_t2p_l83_8862fa430a_94
                                        value_104 = _Cell(value_103)
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = local_t2p_l84_b80febd6a6_101
                                        value_106 = _Cell(value_105)
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_104, value_106)
                                        _stmt_stack[-1].append(value_107)
                                        local_t2p_l85_d19e62c43f_107 = value_107
                                        _roots.scopes[-1].append(local_t2p_l85_d19e62c43f_107)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_109 = local_t2p_l85_d19e62c43f_107
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = local_t2p_l83_8862fa430a_94
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = local_t2p_l84_b80febd6a6_101
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_115 = local_t2p_l72_8a8b358134_3.get()
                                            value_116 = _Cell(value_115)
                                            value_117 = _Vector([value_116], 1)
                                            local_t2p_l86_e42fdd540d_117 = _roots.bind(_Cell(value_117))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_119 = _roots.keep(local_t2p_l86_e42fdd540d_117)
                                        value_120 = value_119
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_110, value_112, value_114, value_121)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = value_122
                                value_59 = value_123
                            value_124 = _Cell(value_59)
                            _stmt_stack[-1].append(value_124)
                            value_125 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_55, value_124)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_126 = local_t2p_l78_74f2c69a00_52
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_127)
                                    _stmt_stack[-1].append(value_128)
                                    local_t2p_l87_b8501ed3b0_128 = value_128
                                    _roots.scopes[-1].append(local_t2p_l87_b8501ed3b0_128)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_130 = local_t2p_l87_b8501ed3b0_128
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = "forEach"
                                    value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = _Cell(value_133)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_131, value_134)
                                    _stmt_stack[-1].append(value_135)
                                    local_t2p_l88_53a4f681e3_135 = value_135
                                    _roots.scopes[-1].append(local_t2p_l88_53a4f681e3_135)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_137 = local_t2p_l87_b8501ed3b0_128
                                    value_138 = _Cell(value_137)
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = local_t2p_l88_53a4f681e3_135
                                    value_140 = _Cell(value_139)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_138, value_140)
                                    _stmt_stack[-1].append(value_141)
                                    local_t2p_l89_8ab40717a2_141 = value_141
                                    _roots.scopes[-1].append(local_t2p_l89_8ab40717a2_141)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_143 = local_t2p_l89_8ab40717a2_141
                                value_144 = _Cell(value_143)
                                _stmt_stack[-1].append(value_144)
                                value_145 = local_t2p_l87_b8501ed3b0_128
                                value_146 = _Cell(value_145)
                                _stmt_stack[-1].append(value_146)
                                value_147 = local_t2p_l88_53a4f681e3_135
                                value_148 = _Cell(value_147)
                                _stmt_stack[-1].append(value_148)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_149 = _Cell("")
                                        _stmt_stack[-1].append(value_149)
                                        value_150 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_150)
                                        value_151 = _Cell("")
                                        _stmt_stack[-1].append(value_151)
                                        value_152 = _Cell(False)
                                        _stmt_stack[-1].append(value_152)
                                        value_153 = _Cell(True)
                                        _stmt_stack[-1].append(value_153)
                                        value_154 = local_t2p_l72_8a8b358134_3.get()
                                        _stmt_stack[-1].append(value_154)
                                        value_155 = _Cell(value_154)
                                        _stmt_stack[-1].append(value_155)
                                        value_156 = local_t2p_l73_0c46b7f83c_4.get()
                                        _stmt_stack[-1].append(value_156)
                                        value_157 = _Cell(value_156)
                                        _stmt_stack[-1].append(value_157)
                                        def value_158(capture0, capture1):
                                            def invoke(argument2, argument3, argument4, argument5):
                                                return unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_f1ac4cd0b4(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                            def clone():
                                                value_159 = capture0.get()
                                                value_160 = _storage._copy_e18b50ad06c684(value_159, True)
                                                value_161 = _Cell(value_160)
                                                value_162 = capture1.get()
                                                value_163 = _storage._copy_e18b50ad06c684(value_162, True)
                                                value_164 = _Cell(value_163)
                                                return value_158(value_161, value_164)
                                            return _Function(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_f1ac4cd0b4, invoke, clone, state._function_code(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_f1ac4cd0b4), (state, capture0, capture1,))
                                        value_165 = _roots.keep(value_158(value_155, value_157))
                                        value_166 = _Cell(value_165)
                                        _stmt_stack[-1].append(value_166)
                                        value_167 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_149, value_150, value_151, value_152, value_153, value_166)
                                        _stmt_stack[-1].append(value_167)
                                        value_168 = _Cell(value_167)
                                        _stmt_stack[-1].append(value_168)
                                        value_169 = _roots.keep(_Vector([value_168], 1))
                                        local_t2p_l90_7eadb0def4_169 = _roots.bind(_Cell(value_169))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_171 = _roots.keep(local_t2p_l90_7eadb0def4_169)
                                    value_172 = value_171
                                value_173 = _Cell(value_172)
                                _stmt_stack[-1].append(value_173)
                                value_174 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_144, value_146, value_148, value_173)
                                _stmt_stack[-1].append(value_174)
                                value_175 = value_174
                        except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_176 = local_t2p_l72_8a8b358134_3.get()
                                local_t2p_l91_73f9084c56_176 = value_176
                                _roots.scopes[-1].append(local_t2p_l91_73f9084c56_176)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_178 = local_t2p_l91_73f9084c56_176
                                value_179 = _Cell(value_178)
                                _stmt_stack[-1].append(value_179)
                                value_180 = "forEach"
                                value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_180,))
                                _stmt_stack[-1].append(value_181)
                                value_182 = _Cell(value_181)
                                _stmt_stack[-1].append(value_182)
                                value_183 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_179, value_182)
                                _stmt_stack[-1].append(value_183)
                                local_t2p_l92_887e886a3b_183 = value_183
                                _roots.scopes[-1].append(local_t2p_l92_887e886a3b_183)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_185 = local_t2p_l91_73f9084c56_176
                                value_186 = _Cell(value_185)
                                _stmt_stack[-1].append(value_186)
                                value_187 = local_t2p_l92_887e886a3b_183
                                value_188 = _Cell(value_187)
                                _stmt_stack[-1].append(value_188)
                                value_189 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_186, value_188)
                                _stmt_stack[-1].append(value_189)
                                local_t2p_l93_bae8f70828_189 = value_189
                                _roots.scopes[-1].append(local_t2p_l93_bae8f70828_189)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_191 = local_t2p_l93_bae8f70828_189
                            value_192 = _Cell(value_191)
                            _stmt_stack[-1].append(value_192)
                            value_193 = local_t2p_l91_73f9084c56_176
                            value_194 = _Cell(value_193)
                            _stmt_stack[-1].append(value_194)
                            value_195 = local_t2p_l92_887e886a3b_183
                            value_196 = _Cell(value_195)
                            _stmt_stack[-1].append(value_196)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_197 = _Cell("")
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = _Cell("")
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = _Cell(False)
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = _Cell(True)
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = local_t2p_l72_8a8b358134_3.get()
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = _Cell(value_202)
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = local_t2p_l73_0c46b7f83c_4.get()
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = _Cell(value_204)
                                    _stmt_stack[-1].append(value_205)
                                    def value_206(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_8e006a90de(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_207 = capture0.get()
                                            value_208 = _storage._copy_e18b50ad06c684(value_207, True)
                                            value_209 = _Cell(value_208)
                                            value_210 = capture1.get()
                                            value_211 = _storage._copy_e18b50ad06c684(value_210, True)
                                            value_212 = _Cell(value_211)
                                            return value_206(value_209, value_212)
                                        return _Function(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_8e006a90de, invoke, clone, state._function_code(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_8e006a90de), (state, capture0, capture1,))
                                    value_213 = _roots.keep(value_206(value_203, value_205))
                                    value_214 = _Cell(value_213)
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_197, value_198, value_199, value_200, value_201, value_214)
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = _Cell(value_215)
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = _roots.keep(_Vector([value_216], 1))
                                    local_t2p_l94_457d2acd90_217 = _roots.bind(_Cell(value_217))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_219 = _roots.keep(local_t2p_l94_457d2acd90_217)
                                value_220 = value_219
                            value_221 = _Cell(value_220)
                            _stmt_stack[-1].append(value_221)
                            value_222 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_192, value_194, value_196, value_221)
                            _stmt_stack[-1].append(value_222)
                            value_223 = value_222
                    except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_224)
                return value_224
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d1e96b29dc = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_d1e96b29dc(state, local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1, local_t2p_l108_d9cd7b3475_2, local_t2p_l109_9cb708f1bd_3, local_t2p_l110_ea352cdc7a_4):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_d1e96b29dc"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d1e96b29dc, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_9efdf695ef3d, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d1e96b29dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d1e96b29dc = True
    with state._heap.frame(state, (local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1, local_t2p_l108_d9cd7b3475_2, local_t2p_l109_9cb708f1bd_3, local_t2p_l110_ea352cdc7a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3701")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("getArchtype")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(1.0)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_12()
                    return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_6, value_7, value_8, value_9, value_10, value_11, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    try:
                        value_19 = local_t2p_l109_9cb708f1bd_3.get()
                        value_20 = _Cell(value_19)
                        value_21 = _Vector([value_20], 1)
                        local_t2p_l111_90fcc95819_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l111_90fcc95819_21)
                    value_24 = value_23
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("getArchtype")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(True)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_16, value_18, value_25, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = 2.0
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_30,))
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_29, value_32)
                value_34 = value_33
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_34,))
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_36)
                if value_37:
                    with _roots.heap.scope_context:
                        try:
                            value_39 = local_t2p_l109_9cb708f1bd_3.get()
                            local_t2p_l112_d2555c70f0_39 = value_39
                            _roots.scopes[-1].append(local_t2p_l112_d2555c70f0_39)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_41 = local_t2p_l112_d2555c70f0_39
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = "has"
                            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_42, value_45)
                            _stmt_stack[-1].append(value_46)
                            local_t2p_l113_2af19f2002_46 = value_46
                            _roots.scopes[-1].append(local_t2p_l113_2af19f2002_46)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_48 = local_t2p_l112_d2555c70f0_39
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = local_t2p_l113_2af19f2002_46
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_49, value_51)
                            _stmt_stack[-1].append(value_52)
                            local_t2p_l114_c1b047f1d0_52 = value_52
                            _roots.scopes[-1].append(local_t2p_l114_c1b047f1d0_52)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_54 = local_t2p_l114_c1b047f1d0_52
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l112_d2555c70f0_39
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l113_2af19f2002_46
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        with _roots.heap.scope_context:
                            try:
                                value_60 = local_t2p_l110_ea352cdc7a_4.get()
                                value_61 = _Cell(value_60)
                                value_62 = _Vector([value_61], 1)
                                local_t2p_l115_7d3eede67d_62 = _roots.bind(_Cell(value_62))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_64 = _roots.keep(local_t2p_l115_7d3eede67d_62)
                            value_65 = value_64
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_55, value_57, value_59, value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = value_67
                    value_38 = value_68
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_69 = _Cell("Object")
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(True)
                            _stmt_stack[-1].append(value_70)
                            value_71 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_69, value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell("prototype")
                            _stmt_stack[-1].append(value_73)
                            value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_72, value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell("hasOwnProperty")
                            _stmt_stack[-1].append(value_76)
                            value_77 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_75, value_76)
                            _stmt_stack[-1].append(value_77)
                            local_t2p_l116_1b5eaeac14_77 = value_77
                            _roots.scopes[-1].append(local_t2p_l116_1b5eaeac14_77)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_79 = local_t2p_l116_1b5eaeac14_77
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = "call"
                            value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
                            _stmt_stack[-1].append(value_82)
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_80, value_83)
                            _stmt_stack[-1].append(value_84)
                            local_t2p_l117_eddef7ff3e_84 = value_84
                            _roots.scopes[-1].append(local_t2p_l117_eddef7ff3e_84)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_86 = local_t2p_l116_1b5eaeac14_77
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = local_t2p_l117_eddef7ff3e_84
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_87, value_89)
                            _stmt_stack[-1].append(value_90)
                            local_t2p_l118_0f6ac37989_90 = value_90
                            _roots.scopes[-1].append(local_t2p_l118_0f6ac37989_90)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_92 = local_t2p_l118_0f6ac37989_90
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = local_t2p_l116_1b5eaeac14_77
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = local_t2p_l117_eddef7ff3e_84
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        with _roots.heap.scope_context:
                            try:
                                value_98 = local_t2p_l109_9cb708f1bd_3.get()
                                value_99 = _Cell(value_98)
                                value_100 = local_t2p_l110_ea352cdc7a_4.get()
                                value_101 = _Cell(value_100)
                                value_102 = _Vector([value_99, value_101], 2)
                                local_t2p_l119_ee62bc8e3f_102 = _roots.bind(_Cell(value_102))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_104 = _roots.keep(local_t2p_l119_ee62bc8e3f_102)
                            value_105 = value_104
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_93, value_95, value_97, value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = value_107
                    value_38 = value_108
                _roots.operands[0].append(value_38)
                return value_38
            except (_Return, _Thrown) as _stmt_error:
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
                value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_109)
                return value_109
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6866aae31f = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_6866aae31f(state, local_t2p_l545_923cc8f8e1_0, local_t2p_l546_a6850d7b55_1, local_t2p_l547_9596fa1b52_2, local_t2p_l548_ea772ff224_3, local_t2p_l549_ee579b0f4e_4):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_6866aae31f"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6866aae31f, unit_014911dcc996, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6866aae31f:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6866aae31f = True
    with state._heap.frame(state, (local_t2p_l545_923cc8f8e1_0, local_t2p_l546_a6850d7b55_1, local_t2p_l547_9596fa1b52_2, local_t2p_l548_ea772ff224_3, local_t2p_l549_ee579b0f4e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("proto")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l550_f2642d36b1_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l548_ea772ff224_3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l549_ee579b0f4e_4.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_11, value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_17)
                value_19 = not (value_18)
                value_20 = value_19
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_24 = 0.0
                                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_24,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_26)
                            value_27 = value_26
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
                value_28 = local_t2p_l550_f2642d36b1_8.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = state.global____npm_cache_packages_77ff974cddf37ce0f2_08252c2175.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("getPrototypeOf")
                _stmt_stack[-1].append(value_32)
                value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                with _roots.heap.scope_context:
                    try:
                        value_37 = local_t2p_l548_ea772ff224_3.get()
                        value_38 = _Cell(value_37)
                        value_39 = _Vector([value_38], 1)
                        local_t2p_l551_4aa9d21e64_39 = _roots.bind(_Cell(value_39))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = _roots.keep(local_t2p_l551_4aa9d21e64_39)
                    value_42 = value_41
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("getPrototypeOf")
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(True)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_34, value_36, value_43, value_44, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_47)
            except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l550_f2642d36b1_8.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_52)
                        value_54 = value_53
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_54:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_55 = _Cell("desc")
                                _stmt_stack[-1].append(value_55)
                                value_56 = _Cell(False)
                                _stmt_stack[-1].append(value_56)
                                value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_55, value_56)
                                _stmt_stack[-1].append(value_57)
                                local_t2p_l552_26016538c9_57 = value_57
                                _roots.scopes[-1].append(local_t2p_l552_26016538c9_57)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_59 = local_t2p_l552_26016538c9_57
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_61 = _Cell("Object")
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = _Cell(True)
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_61, value_62)
                                        _stmt_stack[-1].append(value_63)
                                        local_t2p_l553_2a47907632_63 = value_63
                                        _roots.scopes[-1].append(local_t2p_l553_2a47907632_63)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_65 = local_t2p_l553_2a47907632_63
                                        value_66 = _Cell(value_65)
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = "getOwnPropertyDescriptor"
                                        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = _Cell(value_68)
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_66, value_69)
                                        _stmt_stack[-1].append(value_70)
                                        local_t2p_l554_0f472eb6b2_70 = value_70
                                        _roots.scopes[-1].append(local_t2p_l554_0f472eb6b2_70)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_72 = local_t2p_l553_2a47907632_63
                                        value_73 = _Cell(value_72)
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = local_t2p_l554_0f472eb6b2_70
                                        value_75 = _Cell(value_74)
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_73, value_75)
                                        _stmt_stack[-1].append(value_76)
                                        local_t2p_l555_dfdcbc3755_76 = value_76
                                        _roots.scopes[-1].append(local_t2p_l555_dfdcbc3755_76)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_78 = local_t2p_l555_dfdcbc3755_76
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = local_t2p_l553_2a47907632_63
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = local_t2p_l554_0f472eb6b2_70
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_84 = local_t2p_l550_f2642d36b1_8.get()
                                            _stmt_stack[-1].append(value_84)
                                            value_85 = _Cell(value_84)
                                            _stmt_stack[-1].append(value_85)
                                            value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85)
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = _Cell(value_86)
                                            _stmt_stack[-1].append(value_87)
                                            value_88 = local_t2p_l549_ee579b0f4e_4.get()
                                            _stmt_stack[-1].append(value_88)
                                            value_89 = _Cell(value_88)
                                            _stmt_stack[-1].append(value_89)
                                            value_90 = _roots.keep(_Vector([value_87, value_89], 2))
                                            local_t2p_l556_15b400df29_90 = _roots.bind(_Cell(value_90))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_92 = _roots.keep(local_t2p_l556_15b400df29_90)
                                        value_93 = value_92
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_79, value_81, value_83, value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = value_95
                                value_97 = _Cell(value_96)
                                _stmt_stack[-1].append(value_97)
                                value_98 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_60, value_97)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_99 = local_t2p_l552_26016538c9_57
                                value_100 = _Cell(value_99)
                                _stmt_stack[-1].append(value_100)
                                value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_100)
                                _stmt_stack[-1].append(value_101)
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_102)
                                if value_103:
                                    _stmt_stack.append([])
                                    try:
                                        value_104 = local_t2p_l552_26016538c9_57
                                        value_105 = _Cell(value_104)
                                        _stmt_stack[-1].append(value_105)
                                        value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_105)
                                        _stmt_stack[-1].append(value_106)
                                        _roots.operands[0].append(value_106)
                                        return value_106
                                    except (_Return, _Thrown) as _stmt_error:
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
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_107 = state.global____npm_cache_packages_77ff974cddf37ce0f2_08252c2175.get()
                                            _stmt_stack[-1].append(value_107)
                                            value_108 = _Cell(value_107)
                                            _stmt_stack[-1].append(value_108)
                                            value_109 = _Cell("getPrototypeOf")
                                            _stmt_stack[-1].append(value_109)
                                            value_110 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_108, value_109)
                                            _stmt_stack[-1].append(value_110)
                                            value_111 = _Cell(value_110)
                                            _stmt_stack[-1].append(value_111)
                                            value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_112)
                                            value_113 = _Cell(value_112)
                                            _stmt_stack[-1].append(value_113)
                                            def value_114():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_115 = local_t2p_l550_f2642d36b1_8.get()
                                                        _stmt_stack[-1].append(value_115)
                                                        value_116 = _Cell(value_115)
                                                        _stmt_stack[-1].append(value_116)
                                                        value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_116)
                                                        _stmt_stack[-1].append(value_117)
                                                        value_118 = _Cell(value_117)
                                                        _stmt_stack[-1].append(value_118)
                                                        value_119 = _roots.keep(_Vector([value_118], 1))
                                                        local_t2p_l557_e2803761bd_119 = _roots.bind(_Cell(value_119))
                                                    value_121 = _roots.keep(local_t2p_l557_e2803761bd_119)
                                                    value_122 = value_121
                                                return value_122
                                            value_123 = _roots.keep(value_114())
                                            value_124 = _Cell(value_123)
                                            _stmt_stack[-1].append(value_124)
                                            value_125 = _Cell("getPrototypeOf")
                                            _stmt_stack[-1].append(value_125)
                                            value_126 = _Cell(True)
                                            _stmt_stack[-1].append(value_126)
                                            value_127 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_111, value_113, value_124, value_125, value_126)
                                            _stmt_stack[-1].append(value_127)
                                            local_t2p_l558_a50ee4c0e6_127 = value_127
                                            _roots.scopes[-1].append(local_t2p_l558_a50ee4c0e6_127)
                                        _stmt_stack.append([])
                                        try:
                                            value_129 = local_t2p_l550_f2642d36b1_8.get()
                                            _stmt_stack[-1].append(value_129)
                                            value_130 = _Cell(value_129)
                                            _stmt_stack[-1].append(value_130)
                                            value_131 = local_t2p_l558_a50ee4c0e6_127
                                            value_132 = _Cell(value_131)
                                            _stmt_stack[-1].append(value_132)
                                            value_133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_130, value_132)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_134 = local_t2p_l558_a50ee4c0e6_127
                                        value_135 = value_134
                                    value_136 = _roots.keep(value_135)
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_137 = 0.0
                        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_137,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_139)
                    value_140 = value_139
                _roots.operands[0].append(value_140)
                return value_140
            except (_Return, _Thrown) as _stmt_error:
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
                value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_141)
                return value_141
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_77ff974cddf37ce0f2_dc94c1df23(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_dc94c1df23"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l729_b24802e782_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l729_b24802e782_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_77ff974cddf37ce0f2_ff27e9b1a6(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_ff27e9b1a6"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l731_e461b371ea_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l731_e461b371ea_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, local_t2p_l793_344a959441_0, local_t2p_l794_27b0d47a26_1, local_t2p_l795_04ea3e215e_2, local_t2p_l796_5bc983b448_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, unit_c5fed1039dd5, unit_d3902b21be09, unit_de618a50001c
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365 = True
    with state._heap.frame(state, (local_t2p_l793_344a959441_0, local_t2p_l794_27b0d47a26_1, local_t2p_l795_04ea3e215e_2, local_t2p_l796_5bc983b448_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l794_27b0d47a26_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l796_5bc983b448_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l793_344a959441_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l796_5bc983b448_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l796_5bc983b448_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArgsFrom_102063____f77b86cb42(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_c07ddd0e55(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8(state, local_t2p_l853_a16b08583d_0, local_t2p_l854_15d1a88b43_1, local_t2p_l855_9448e4b991_2, local_t2p_l856_5b0935ece8_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8, unit_76991e6ba1af, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8 = True
    with state._heap.frame(state, (local_t2p_l853_a16b08583d_0, local_t2p_l854_15d1a88b43_1, local_t2p_l855_9448e4b991_2, local_t2p_l856_5b0935ece8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l854_15d1a88b43_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l856_5b0935ece8_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l853_a16b08583d_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l856_5b0935ece8_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_a66038e3b4(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f7f8252e42 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_f7f8252e42(state, local_t2p_l869_068c6b426f_0, local_t2p_l870_1c97df3b8c_1, local_t2p_l871_93477ab4a2_2, local_t2p_l872_b37558516d_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_f7f8252e42"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f7f8252e42, unit_c5fed1039dd5, unit_e12c1b0cf352
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f7f8252e42:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_a as unit_e12c1b0cf352
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f7f8252e42 = True
    with state._heap.frame(state, (local_t2p_l869_068c6b426f_0, local_t2p_l870_1c97df3b8c_1, local_t2p_l871_93477ab4a2_2, local_t2p_l872_b37558516d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l870_1c97df3b8c_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l872_b37558516d_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l869_068c6b426f_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l872_b37558516d_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_a4d87e9e5f(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94(state, local_t2p_l881_b4a7eb71be_0, local_t2p_l882_9d551eadc5_1, local_t2p_l883_04753322ef_2, local_t2p_l884_c044311f5f_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94 = True
    with state._heap.frame(state, (local_t2p_l881_b4a7eb71be_0, local_t2p_l882_9d551eadc5_1, local_t2p_l883_04753322ef_2, local_t2p_l884_c044311f5f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l882_9d551eadc5_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l884_c044311f5f_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l881_b4a7eb71be_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l884_c044311f5f_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l884_c044311f5f_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l884_c044311f5f_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = fn____npm_cache_packages_77ff974cddf37ce0f2_ed3b03d424(state, value_6, value_8, value_10, value_15, value_20, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_dcc1b79d9f = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_dcc1b79d9f(state, local_t2p_l959_2bb5b029e5_0, local_t2p_l960_822107ecc4_1, local_t2p_l961_2d46d8b4ae_2, local_t2p_l962_0bd80b9ec5_3, local_t2p_l963_56f6105e34_4, local_t2p_l964_7a71a6f838_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_dcc1b79d9f"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_dcc1b79d9f, unit_014911dcc996, unit_232313f05355, unit_29c5323b51b8, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_96befe66df6e, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de913ad79b15, unit_e2be5241c219, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_dcc1b79d9f:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_dcc1b79d9f = True
    with state._heap.frame(state, (local_t2p_l959_2bb5b029e5_0, local_t2p_l960_822107ecc4_1, local_t2p_l961_2d46d8b4ae_2, local_t2p_l962_0bd80b9ec5_3, local_t2p_l963_56f6105e34_4, local_t2p_l964_7a71a6f838_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("source")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l965_1be1a4cd78_9 = value_9
                _roots.scopes[-1].append(local_t2p_l965_1be1a4cd78_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("value")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l966_8e3c83d514_13 = value_13
                _roots.scopes[-1].append(local_t2p_l966_8e3c83d514_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l964_7a71a6f838_5.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("DRAFT_STATE")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_16, value_21)
                value_23 = value_22
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_25)
                if value_26:
                    try:
                        value_27 = local_t2p_l963_56f6105e34_4.get()
                        _roots.operands[0].append(value_27)
                        return value_27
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
                value_28 = local_t2p_l965_1be1a4cd78_9
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4647")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("latest")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(1.0)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(True)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(True)
                _stmt_stack[-1].append(value_35)
                def value_36():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_36()
                    return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231), (state, ))
                value_37 = _roots.keep(value_36())
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_30, value_31, value_32, value_33, value_34, value_35, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                with _roots.heap.scope_context:
                    try:
                        value_43 = local_t2p_l963_56f6105e34_4.get()
                        value_44 = _Cell(value_43)
                        value_45 = _Vector([value_44], 1)
                        local_t2p_l967_d5ebaad8cd_45 = _roots.bind(_Cell(value_45))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = _roots.keep(local_t2p_l967_d5ebaad8cd_45)
                    value_48 = value_47
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("latest")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(True)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_40, value_42, value_49, value_50, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_53)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3913")
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell("has")
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(2.0)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("")
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(True)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(True)
                _stmt_stack[-1].append(value_60)
                def value_61():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_61()
                    return _Function(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7, invoke, clone, state._function_code(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7), (state, ))
                value_62 = _roots.keep(value_61())
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_55, value_56, value_57, value_58, value_59, value_60, value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_68 = local_t2p_l965_1be1a4cd78_9
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = local_t2p_l964_7a71a6f838_5.get()
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _roots.keep(_Vector([value_71, value_73], 2))
                        local_t2p_l968_65a52202e9_74 = _roots.bind(_Cell(value_74))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_76 = _roots.keep(local_t2p_l968_65a52202e9_74)
                    value_77 = value_76
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell("has")
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(True)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_65, value_67, value_78, value_79, value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_82)
                value_84 = not (value_83)
                value_85 = value_84
                value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_85,))
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_87)
                if value_88:
                    _stmt_stack.append([])
                    try:
                        value_89 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:16124")
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell("readPropFromProto")
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(3.0)
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell("")
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(True)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(True)
                        _stmt_stack[-1].append(value_94)
                        def value_95():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_32d93cf971(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_95()
                            return _Function(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_32d93cf971, invoke, clone, state._function_code(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_32d93cf971), (state, ))
                        value_96 = _roots.keep(value_95())
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_89, value_90, value_91, value_92, value_93, value_94, value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_102 = local_t2p_l963_56f6105e34_4.get()
                                _stmt_stack[-1].append(value_102)
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = local_t2p_l965_1be1a4cd78_9
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_105)
                                _stmt_stack[-1].append(value_106)
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = local_t2p_l964_7a71a6f838_5.get()
                                _stmt_stack[-1].append(value_108)
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                value_110 = _roots.keep(_Vector([value_103, value_107, value_109], 3))
                                local_t2p_l969_1e297a988f_110 = _roots.bind(_Cell(value_110))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_112 = _roots.keep(local_t2p_l969_1e297a988f_110)
                            value_113 = value_112
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell("readPropFromProto")
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell(True)
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_99, value_101, value_114, value_115, value_116)
                        _stmt_stack[-1].append(value_117)
                        _roots.operands[0].append(value_117)
                        return value_117
                    except (_Return, _Thrown) as _stmt_error:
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
                value_118 = local_t2p_l966_8e3c83d514_13
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = local_t2p_l965_1be1a4cd78_9
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = local_t2p_l964_7a71a6f838_5.get()
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_123, value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_119, value_127)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_129 = local_t2p_l963_56f6105e34_4.get()
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell("finalized_")
                        _stmt_stack[-1].append(value_131)
                        value_132 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_130, value_131)
                        _stmt_stack[-1].append(value_132)
                        local_t2p_l970_28eefd140d_132 = value_132
                        _roots.scopes[-1].append(local_t2p_l970_28eefd140d_132)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_134 = local_t2p_l970_28eefd140d_132
                    value_135 = _Cell(value_134)
                    _stmt_stack[-1].append(value_135)
                    value_136 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_135)
                    if value_136:
                        value_138 = local_t2p_l970_28eefd140d_132
                        value_137 = value_138
                    else:
                        value_139 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2362")
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell("isDraftable")
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(1.0)
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell("")
                        _stmt_stack[-1].append(value_142)
                        value_143 = _Cell(True)
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell(True)
                        _stmt_stack[-1].append(value_144)
                        def value_145():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_145()
                            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd), (state, ))
                        value_146 = _roots.keep(value_145())
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_139, value_140, value_141, value_142, value_143, value_144, value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_152 = local_t2p_l966_8e3c83d514_13
                                value_153 = _Cell(value_152)
                                _stmt_stack[-1].append(value_153)
                                value_154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_153)
                                _stmt_stack[-1].append(value_154)
                                value_155 = _Cell(value_154)
                                _stmt_stack[-1].append(value_155)
                                value_156 = _roots.keep(_Vector([value_155], 1))
                                local_t2p_l971_7d5ffef7e2_156 = _roots.bind(_Cell(value_156))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_158 = _roots.keep(local_t2p_l971_7d5ffef7e2_156)
                            value_159 = value_158
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = _Cell("isDraftable")
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell(True)
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_149, value_151, value_160, value_161, value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_164)
                        value_166 = not (value_165)
                        value_167 = value_166
                        value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_167,))
                        _stmt_stack[-1].append(value_168)
                        value_137 = value_168
                    value_169 = _roots.keep(value_137)
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_170)
                if value_171:
                    _stmt_stack.append([])
                    try:
                        value_172 = local_t2p_l966_8e3c83d514_13
                        value_173 = _Cell(value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_173)
                        _stmt_stack[-1].append(value_174)
                        _roots.operands[0].append(value_174)
                        return value_174
                    except (_Return, _Thrown) as _stmt_error:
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
                value_175 = local_t2p_l966_8e3c83d514_13
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:15986")
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell("peek")
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell(2.0)
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell("")
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(True)
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell(True)
                _stmt_stack[-1].append(value_184)
                def value_185():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_ab64b8d565(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_185()
                    return _Function(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_ab64b8d565, invoke, clone, state._function_code(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_ab64b8d565), (state, ))
                value_186 = _roots.keep(value_185())
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_179, value_180, value_181, value_182, value_183, value_184, value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_192 = local_t2p_l963_56f6105e34_4.get()
                        _stmt_stack[-1].append(value_192)
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = _Cell("base_")
                        _stmt_stack[-1].append(value_194)
                        value_195 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_193, value_194)
                        _stmt_stack[-1].append(value_195)
                        value_196 = _Cell(value_195)
                        _stmt_stack[-1].append(value_196)
                        value_197 = local_t2p_l964_7a71a6f838_5.get()
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell(value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = _roots.keep(_Vector([value_196, value_198], 2))
                        local_t2p_l972_aad8dd7193_199 = _roots.bind(_Cell(value_199))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_201 = _roots.keep(local_t2p_l972_aad8dd7193_199)
                    value_202 = value_201
                value_203 = _Cell(value_202)
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell("peek")
                _stmt_stack[-1].append(value_204)
                value_205 = _Cell(True)
                _stmt_stack[-1].append(value_205)
                value_206 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_189, value_191, value_203, value_204, value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_178, value_207)
                value_209 = value_208
                value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_209,))
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_211)
                if value_212:
                    _stmt_stack.append([])
                    try:
                        value_213 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:16922")
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell("prepareCopy")
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell(1.0)
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell("")
                        _stmt_stack[-1].append(value_216)
                        value_217 = _Cell(True)
                        _stmt_stack[-1].append(value_217)
                        value_218 = _Cell(True)
                        _stmt_stack[-1].append(value_218)
                        def value_219():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_0a287e4fd8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_219()
                            return _Function(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_0a287e4fd8, invoke, clone, state._function_code(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_0a287e4fd8), (state, ))
                        value_220 = _roots.keep(value_219())
                        value_221 = _Cell(value_220)
                        _stmt_stack[-1].append(value_221)
                        value_222 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_213, value_214, value_215, value_216, value_217, value_218, value_221)
                        _stmt_stack[-1].append(value_222)
                        value_223 = _Cell(value_222)
                        _stmt_stack[-1].append(value_223)
                        value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_224)
                        value_225 = _Cell(value_224)
                        _stmt_stack[-1].append(value_225)
                        with _roots.heap.scope_context:
                            try:
                                value_226 = local_t2p_l963_56f6105e34_4.get()
                                value_227 = _Cell(value_226)
                                value_228 = _Vector([value_227], 1)
                                local_t2p_l973_88efa1536a_228 = _roots.bind(_Cell(value_228))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_230 = _roots.keep(local_t2p_l973_88efa1536a_228)
                            value_231 = value_230
                        value_232 = _Cell(value_231)
                        _stmt_stack[-1].append(value_232)
                        value_233 = _Cell("prepareCopy")
                        _stmt_stack[-1].append(value_233)
                        value_234 = _Cell(True)
                        _stmt_stack[-1].append(value_234)
                        value_235 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_223, value_225, value_232, value_233, value_234)
                        _stmt_stack[-1].append(value_235)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_236 = local_t2p_l963_56f6105e34_4.get()
                                _stmt_stack[-1].append(value_236)
                                value_237 = _Cell(value_236)
                                _stmt_stack[-1].append(value_237)
                                value_238 = _Cell("copy_")
                                _stmt_stack[-1].append(value_238)
                                value_239 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_237, value_238)
                                _stmt_stack[-1].append(value_239)
                                local_t2p_l974_6c445a6902_239 = value_239
                                _roots.scopes[-1].append(local_t2p_l974_6c445a6902_239)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_241 = local_t2p_l964_7a71a6f838_5.get()
                                local_t2p_l975_343ca477a0_241 = value_241
                                _roots.scopes[-1].append(local_t2p_l975_343ca477a0_241)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_243 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:22449")
                                    _stmt_stack[-1].append(value_243)
                                    value_244 = _Cell("createProxy")
                                    _stmt_stack[-1].append(value_244)
                                    value_245 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_245)
                                    value_246 = _Cell("")
                                    _stmt_stack[-1].append(value_246)
                                    value_247 = _Cell(True)
                                    _stmt_stack[-1].append(value_247)
                                    value_248 = _Cell(True)
                                    _stmt_stack[-1].append(value_248)
                                    def value_249():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_249()
                                        return _Function(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57, invoke, clone, state._function_code(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57), (state, ))
                                    value_250 = _roots.keep(value_249())
                                    value_251 = _Cell(value_250)
                                    _stmt_stack[-1].append(value_251)
                                    value_252 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_243, value_244, value_245, value_246, value_247, value_248, value_251)
                                    _stmt_stack[-1].append(value_252)
                                    value_253 = _Cell(value_252)
                                    _stmt_stack[-1].append(value_253)
                                    value_254 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_254)
                                    value_255 = _Cell(value_254)
                                    _stmt_stack[-1].append(value_255)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_256 = local_t2p_l966_8e3c83d514_13
                                            value_257 = _Cell(value_256)
                                            _stmt_stack[-1].append(value_257)
                                            value_258 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_257)
                                            _stmt_stack[-1].append(value_258)
                                            value_259 = _Cell(value_258)
                                            _stmt_stack[-1].append(value_259)
                                            value_260 = local_t2p_l963_56f6105e34_4.get()
                                            _stmt_stack[-1].append(value_260)
                                            value_261 = _Cell(value_260)
                                            _stmt_stack[-1].append(value_261)
                                            value_262 = _roots.keep(_Vector([value_259, value_261], 2))
                                            local_t2p_l976_f1addb610b_262 = _roots.bind(_Cell(value_262))
                                        value_264 = _roots.keep(local_t2p_l976_f1addb610b_262)
                                        value_265 = value_264
                                    value_266 = _Cell(value_265)
                                    _stmt_stack[-1].append(value_266)
                                    value_267 = _Cell("createProxy")
                                    _stmt_stack[-1].append(value_267)
                                    value_268 = _Cell(True)
                                    _stmt_stack[-1].append(value_268)
                                    value_269 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_253, value_255, value_266, value_267, value_268)
                                    _stmt_stack[-1].append(value_269)
                                    local_t2p_l977_5ddcbbd744_269 = value_269
                                    _roots.scopes[-1].append(local_t2p_l977_5ddcbbd744_269)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_271 = local_t2p_l974_6c445a6902_239
                                    value_272 = _Cell(value_271)
                                    _stmt_stack[-1].append(value_272)
                                    value_273 = local_t2p_l975_343ca477a0_241
                                    value_274 = _Cell(value_273)
                                    _stmt_stack[-1].append(value_274)
                                    value_275 = local_t2p_l977_5ddcbbd744_269
                                    value_276 = _Cell(value_275)
                                    _stmt_stack[-1].append(value_276)
                                    value_277 = _Cell(True)
                                    _stmt_stack[-1].append(value_277)
                                    value_278 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_272, value_274, value_276, value_277)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_279 = local_t2p_l977_5ddcbbd744_269
                                value_280 = value_279
                            value_281 = _roots.keep(value_280)
                        _roots.operands[0].append(value_281)
                        return value_281
                    except (_Return, _Thrown) as _stmt_error:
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
                value_282 = local_t2p_l966_8e3c83d514_13
                value_283 = _Cell(value_282)
                _stmt_stack[-1].append(value_283)
                value_284 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_283)
                _stmt_stack[-1].append(value_284)
                _roots.operands[0].append(value_284)
                return value_284
            except (_Return, _Thrown) as _stmt_error:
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
                value_285 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_285)
                return value_285
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ea90c7d5a3 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_ea90c7d5a3(state, local_t2p_l989_7163d6439f_0, local_t2p_l990_71e5d6f3a1_1, local_t2p_l991_c63456b38a_2, local_t2p_l992_84ffb169fd_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_ea90c7d5a3"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ea90c7d5a3, unit_96befe66df6e, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ea90c7d5a3:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ea90c7d5a3 = True
    with state._heap.frame(state, (local_t2p_l989_7163d6439f_0, local_t2p_l990_71e5d6f3a1_1, local_t2p_l991_c63456b38a_2, local_t2p_l992_84ffb169fd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l992_84ffb169fd_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l989_7163d6439f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l990_71e5d6f3a1_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l991_c63456b38a_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l992_84ffb169fd_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l992_84ffb169fd_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_4acca3f6f1(state, value_6, value_8, value_10, value_12, value_17, value_22)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1a4ecd1424 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_1a4ecd1424(state, local_t2p_l993_41c02d6681_0, local_t2p_l994_e408dcbc06_1, local_t2p_l995_e0740b51c7_2, local_t2p_l996_fe74c5e2ac_3, local_t2p_l997_2b492acdb8_4):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_1a4ecd1424"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1a4ecd1424, unit_232313f05355, unit_76991e6ba1af, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1a4ecd1424:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1a4ecd1424 = True
    with state._heap.frame(state, (local_t2p_l993_41c02d6681_0, local_t2p_l994_e408dcbc06_1, local_t2p_l995_e0740b51c7_2, local_t2p_l996_fe74c5e2ac_3, local_t2p_l997_2b492acdb8_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("Reflect")
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(True)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l998_cf72a4614e_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l998_cf72a4614e_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l998_cf72a4614e_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "ownKeys"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l999_3cd42adecc_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l999_3cd42adecc_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l998_cf72a4614e_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l999_3cd42adecc_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l1000_690feb8b54_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l1000_690feb8b54_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l1000_690feb8b54_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l998_cf72a4614e_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l999_3cd42adecc_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_29 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4647")
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("latest")
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(1.0)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell("")
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(True)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(True)
                            _stmt_stack[-1].append(value_34)
                            def value_35():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_35()
                                return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231), (state, ))
                            value_36 = _roots.keep(value_35())
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_29, value_30, value_31, value_32, value_33, value_34, value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            with _roots.heap.scope_context:
                                try:
                                    value_42 = local_t2p_l997_2b492acdb8_4.get()
                                    value_43 = _Cell(value_42)
                                    value_44 = _Vector([value_43], 1)
                                    local_t2p_l1001_6a48753693_44 = _roots.bind(_Cell(value_44))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_46 = _roots.keep(local_t2p_l1001_6a48753693_44)
                                value_47 = value_46
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell("latest")
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(True)
                            _stmt_stack[-1].append(value_50)
                            value_51 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_39, value_41, value_48, value_49, value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _roots.keep(_Vector([value_52], 1))
                            local_t2p_l1002_a29de88e82_53 = _roots.bind(_Cell(value_53))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_55 = _roots.keep(local_t2p_l1002_a29de88e82_53)
                        value_56 = value_55
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = value_58
                _roots.operands[0].append(value_59)
                return value_59
            except (_Return, _Thrown) as _stmt_error:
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
                value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_60)
                return value_60
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c3068ade52 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_c3068ade52(state, local_t2p_l1019_ac9ed1027f_0, local_t2p_l1020_1030a3f7bd_1, local_t2p_l1021_4bcb4f8976_2, local_t2p_l1022_a0269abee9_3, local_t2p_l1023_c295018892_4, local_t2p_l1024_b77f686448_5, local_t2p_l1025_d9659c70bd_6):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_c3068ade52"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c3068ade52, unit_014911dcc996, unit_232313f05355, unit_29c5323b51b8, unit_51fda80c043a, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de913ad79b15, unit_e2be5241c219, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c3068ade52:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c3068ade52 = True
    with state._heap.frame(state, (local_t2p_l1019_ac9ed1027f_0, local_t2p_l1020_1030a3f7bd_1, local_t2p_l1021_4bcb4f8976_2, local_t2p_l1022_a0269abee9_3, local_t2p_l1023_c295018892_4, local_t2p_l1024_b77f686448_5, local_t2p_l1025_d9659c70bd_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("desc")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1026_e9986fd524_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1026_e9986fd524_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1026_e9986fd524_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:16465")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("getDescriptorFromProto")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(2.0)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                def value_20():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_87a240c8e6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_20()
                    return _Function(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_87a240c8e6, invoke, clone, state._function_code(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_87a240c8e6), (state, ))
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
                        value_27 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4647")
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell("latest")
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(1.0)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("")
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(True)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(True)
                        _stmt_stack[-1].append(value_32)
                        def value_33():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_33()
                            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231), (state, ))
                        value_34 = _roots.keep(value_33())
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_27, value_28, value_29, value_30, value_31, value_32, value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        with _roots.heap.scope_context:
                            try:
                                value_40 = local_t2p_l1023_c295018892_4.get()
                                value_41 = _Cell(value_40)
                                value_42 = _Vector([value_41], 1)
                                local_t2p_l1027_13f322c0dc_42 = _roots.bind(_Cell(value_42))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_44 = _roots.keep(local_t2p_l1027_13f322c0dc_42)
                            value_45 = value_44
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell("latest")
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(True)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_37, value_39, value_46, value_47, value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l1024_b77f686448_5.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _roots.keep(_Vector([value_50, value_52], 2))
                        local_t2p_l1028_479a90378c_53 = _roots.bind(_Cell(value_53))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_55 = _roots.keep(local_t2p_l1028_479a90378c_53)
                    value_56 = value_55
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("getDescriptorFromProto")
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(True)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_24, value_26, value_57, value_58, value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_61)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_63 = local_t2p_l1026_e9986fd524_10
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64)
                        _stmt_stack[-1].append(value_65)
                        local_t2p_l1029_2426763fb3_65 = value_65
                        _roots.scopes[-1].append(local_t2p_l1029_2426763fb3_65)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_67 = local_t2p_l1029_2426763fb3_65
                    value_68 = value_67.tag
                    value_69 = value_68 == 0
                    value_70 = value_69
                    if not value_69:
                        value_71 = local_t2p_l1029_2426763fb3_65
                        value_72 = value_71.tag
                        value_73 = value_72 == 1
                        value_70 = value_73
                    if value_70:
                        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_75)
                        value_74 = value_75
                    else:
                        value_76 = local_t2p_l1029_2426763fb3_65
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell("set")
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_77, value_78)
                        _stmt_stack[-1].append(value_79)
                        value_74 = value_79
                    value_80 = _roots.keep(value_74)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_81)
                if value_82:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_83 = local_t2p_l1026_e9986fd524_10
                                value_84 = _Cell(value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_84)
                                _stmt_stack[-1].append(value_85)
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = _Cell("set")
                                _stmt_stack[-1].append(value_87)
                                value_88 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_86, value_87)
                                _stmt_stack[-1].append(value_88)
                                local_t2p_l1030_27ce635381_88 = value_88
                                _roots.scopes[-1].append(local_t2p_l1030_27ce635381_88)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_90 = local_t2p_l1030_27ce635381_88
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = "call"
                                value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
                                _stmt_stack[-1].append(value_93)
                                value_94 = _Cell(value_93)
                                _stmt_stack[-1].append(value_94)
                                value_95 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_91, value_94)
                                _stmt_stack[-1].append(value_95)
                                local_t2p_l1031_6529ea265b_95 = value_95
                                _roots.scopes[-1].append(local_t2p_l1031_6529ea265b_95)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_97 = local_t2p_l1030_27ce635381_88
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = local_t2p_l1031_6529ea265b_95
                                value_100 = _Cell(value_99)
                                _stmt_stack[-1].append(value_100)
                                value_101 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_98, value_100)
                                _stmt_stack[-1].append(value_101)
                                local_t2p_l1032_ef2c76b35d_101 = value_101
                                _roots.scopes[-1].append(local_t2p_l1032_ef2c76b35d_101)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_103 = local_t2p_l1032_ef2c76b35d_101
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = local_t2p_l1030_27ce635381_88
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = local_t2p_l1031_6529ea265b_95
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_109 = local_t2p_l1023_c295018892_4.get()
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = _Cell("draft_")
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_110, value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _Cell(value_112)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = local_t2p_l1025_d9659c70bd_6.get()
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell(value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _roots.keep(_Vector([value_113, value_115], 2))
                                    local_t2p_l1033_2226c52d3e_116 = _roots.bind(_Cell(value_116))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_118 = _roots.keep(local_t2p_l1033_2226c52d3e_116)
                                value_119 = value_118
                            value_120 = _Cell(value_119)
                            _stmt_stack[-1].append(value_120)
                            value_121 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_104, value_106, value_108, value_120)
                            _stmt_stack[-1].append(value_121)
                            value_122 = value_121
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_123 = True
                        value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_123,))
                        _roots.operands[0].append(value_124)
                        return value_124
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
            with _roots.heap.statement_context:
                value_125 = local_t2p_l1023_c295018892_4.get()
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell("modified_")
                _stmt_stack[-1].append(value_127)
                value_128 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_126, value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_129)
                value_131 = not (value_130)
                value_132 = value_131
                value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_132,))
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_134)
                if value_135:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_136 = _Cell("current2")
                            _stmt_stack[-1].append(value_136)
                            value_137 = _Cell(False)
                            _stmt_stack[-1].append(value_137)
                            value_138 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_136, value_137)
                            _stmt_stack[-1].append(value_138)
                            local_t2p_l1034_89709077ed_138 = value_138
                            _roots.scopes[-1].append(local_t2p_l1034_89709077ed_138)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_140 = _Cell("currentState")
                            _stmt_stack[-1].append(value_140)
                            value_141 = _Cell(False)
                            _stmt_stack[-1].append(value_141)
                            value_142 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_140, value_141)
                            _stmt_stack[-1].append(value_142)
                            local_t2p_l1035_96afe2a29e_142 = value_142
                            _roots.scopes[-1].append(local_t2p_l1035_96afe2a29e_142)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_144 = local_t2p_l1034_89709077ed_138
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:15986")
                            _stmt_stack[-1].append(value_146)
                            value_147 = _Cell("peek")
                            _stmt_stack[-1].append(value_147)
                            value_148 = _Cell(2.0)
                            _stmt_stack[-1].append(value_148)
                            value_149 = _Cell("")
                            _stmt_stack[-1].append(value_149)
                            value_150 = _Cell(True)
                            _stmt_stack[-1].append(value_150)
                            value_151 = _Cell(True)
                            _stmt_stack[-1].append(value_151)
                            def value_152():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_ab64b8d565(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_152()
                                return _Function(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_ab64b8d565, invoke, clone, state._function_code(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_ab64b8d565), (state, ))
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
                                _stmt_stack.append([])
                                try:
                                    value_159 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4647")
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = _Cell("latest")
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = _Cell("")
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = _Cell(True)
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = _Cell(True)
                                    _stmt_stack[-1].append(value_164)
                                    def value_165():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_165()
                                        return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231), (state, ))
                                    value_166 = _roots.keep(value_165())
                                    value_167 = _Cell(value_166)
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_159, value_160, value_161, value_162, value_163, value_164, value_167)
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = _Cell(value_168)
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = _Cell(value_170)
                                    _stmt_stack[-1].append(value_171)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_172 = local_t2p_l1023_c295018892_4.get()
                                            value_173 = _Cell(value_172)
                                            value_174 = _Vector([value_173], 1)
                                            local_t2p_l1036_fc230e2556_174 = _roots.bind(_Cell(value_174))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_176 = _roots.keep(local_t2p_l1036_fc230e2556_174)
                                        value_177 = value_176
                                    value_178 = _Cell(value_177)
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = _Cell("latest")
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = _Cell(True)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_169, value_171, value_178, value_179, value_180)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = _Cell(value_181)
                                    _stmt_stack[-1].append(value_182)
                                    value_183 = local_t2p_l1024_b77f686448_5.get()
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = _Cell(value_183)
                                    _stmt_stack[-1].append(value_184)
                                    value_185 = _roots.keep(_Vector([value_182, value_184], 2))
                                    local_t2p_l1037_810c09e7d3_185 = _roots.bind(_Cell(value_185))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_187 = _roots.keep(local_t2p_l1037_810c09e7d3_185)
                                value_188 = value_187
                            value_189 = _Cell(value_188)
                            _stmt_stack[-1].append(value_189)
                            value_190 = _Cell("peek")
                            _stmt_stack[-1].append(value_190)
                            value_191 = _Cell(True)
                            _stmt_stack[-1].append(value_191)
                            value_192 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_156, value_158, value_189, value_190, value_191)
                            _stmt_stack[-1].append(value_192)
                            value_193 = _Cell(value_192)
                            _stmt_stack[-1].append(value_193)
                            value_194 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_145, value_193)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_195 = local_t2p_l1035_96afe2a29e_142
                            value_196 = _Cell(value_195)
                            _stmt_stack[-1].append(value_196)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_197 = local_t2p_l1034_89709077ed_138
                                    value_198 = _Cell(value_197)
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_198)
                                    _stmt_stack[-1].append(value_199)
                                    local_t2p_l1038_e517f62b16_199 = value_199
                                    _roots.scopes[-1].append(local_t2p_l1038_e517f62b16_199)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_201 = local_t2p_l1038_e517f62b16_199
                                value_202 = value_201.tag
                                value_203 = value_202 == 0
                                value_204 = value_203
                                if not value_203:
                                    value_205 = local_t2p_l1038_e517f62b16_199
                                    value_206 = value_205.tag
                                    value_207 = value_206 == 1
                                    value_204 = value_207
                                if value_204:
                                    value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_209)
                                    value_208 = value_209
                                else:
                                    value_210 = local_t2p_l1038_e517f62b16_199
                                    value_211 = _Cell(value_210)
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868.get()
                                    _stmt_stack[-1].append(value_212)
                                    value_213 = _Cell(value_212)
                                    _stmt_stack[-1].append(value_213)
                                    value_214 = _Cell("DRAFT_STATE")
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_213, value_214)
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = _Cell(value_215)
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_211, value_216)
                                    _stmt_stack[-1].append(value_217)
                                    value_208 = value_217
                                value_218 = _roots.keep(value_208)
                            value_219 = _Cell(value_218)
                            _stmt_stack[-1].append(value_219)
                            value_220 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_196, value_219)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_221 = local_t2p_l1035_96afe2a29e_142
                                    value_222 = _Cell(value_221)
                                    _stmt_stack[-1].append(value_222)
                                    value_223 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_222)
                                    _stmt_stack[-1].append(value_223)
                                    local_t2p_l1039_1785849b0e_223 = value_223
                                    _roots.scopes[-1].append(local_t2p_l1039_1785849b0e_223)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_225 = local_t2p_l1039_1785849b0e_223
                                value_226 = _Cell(value_225)
                                _stmt_stack[-1].append(value_226)
                                value_227 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_226)
                                if value_227:
                                    value_229 = local_t2p_l1035_96afe2a29e_142
                                    value_230 = _Cell(value_229)
                                    _stmt_stack[-1].append(value_230)
                                    value_231 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_230)
                                    _stmt_stack[-1].append(value_231)
                                    value_232 = _Cell(value_231)
                                    _stmt_stack[-1].append(value_232)
                                    value_233 = _Cell("base_")
                                    _stmt_stack[-1].append(value_233)
                                    value_234 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_232, value_233)
                                    _stmt_stack[-1].append(value_234)
                                    value_235 = _Cell(value_234)
                                    _stmt_stack[-1].append(value_235)
                                    value_236 = local_t2p_l1025_d9659c70bd_6.get()
                                    _stmt_stack[-1].append(value_236)
                                    value_237 = _Cell(value_236)
                                    _stmt_stack[-1].append(value_237)
                                    value_238 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_235, value_237)
                                    value_239 = value_238
                                    value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_239,))
                                    _stmt_stack[-1].append(value_240)
                                    value_228 = value_240
                                else:
                                    value_241 = local_t2p_l1039_1785849b0e_223
                                    value_228 = value_241
                                value_242 = _roots.keep(value_228)
                            value_243 = _Cell(value_242)
                            _stmt_stack[-1].append(value_243)
                            value_244 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_243)
                            if value_244:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_245 = local_t2p_l1023_c295018892_4.get()
                                            _stmt_stack[-1].append(value_245)
                                            value_246 = _Cell(value_245)
                                            _stmt_stack[-1].append(value_246)
                                            value_247 = _Cell("copy_")
                                            _stmt_stack[-1].append(value_247)
                                            value_248 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_246, value_247)
                                            _stmt_stack[-1].append(value_248)
                                            local_t2p_l1040_4a3a623d6b_248 = _roots.bind(_Cell(value_248))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_250 = local_t2p_l1024_b77f686448_5.get()
                                            local_t2p_l1041_ac7d1b4b58_250 = _roots.bind(_Cell(value_250))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_252():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_253 = local_t2p_l1025_d9659c70bd_6.get()
                                                    local_t2p_l1042_a61ab5391d_253 = value_253
                                                    _roots.scopes[-1].append(local_t2p_l1042_a61ab5391d_253)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_255 = local_t2p_l1040_4a3a623d6b_248.get()
                                                    _stmt_stack[-1].append(value_255)
                                                    value_256 = _Cell(value_255)
                                                    _stmt_stack[-1].append(value_256)
                                                    value_257 = local_t2p_l1041_ac7d1b4b58_250.get()
                                                    _stmt_stack[-1].append(value_257)
                                                    value_258 = _Cell(value_257)
                                                    _stmt_stack[-1].append(value_258)
                                                    value_259 = local_t2p_l1042_a61ab5391d_253
                                                    value_260 = _Cell(value_259)
                                                    _stmt_stack[-1].append(value_260)
                                                    value_261 = _Cell(True)
                                                    _stmt_stack[-1].append(value_261)
                                                    value_262 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_256, value_258, value_260, value_261)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_263 = local_t2p_l1042_a61ab5391d_253
                                                value_264 = value_263
                                            return value_264
                                        value_265 = _roots.keep(value_252())
                                        value_266 = value_265
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                            value_267 = local_t2p_l1023_c295018892_4.get()
                                            _stmt_stack[-1].append(value_267)
                                            value_268 = _Cell(value_267)
                                            _stmt_stack[-1].append(value_268)
                                            value_269 = _Cell("assigned_")
                                            _stmt_stack[-1].append(value_269)
                                            value_270 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_268, value_269)
                                            _stmt_stack[-1].append(value_270)
                                            local_t2p_l1043_5ebca06a31_270 = _roots.bind(_Cell(value_270))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_272 = local_t2p_l1024_b77f686448_5.get()
                                            local_t2p_l1044_8a09be45bd_272 = _roots.bind(_Cell(value_272))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_274():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_275 = False
                                                    value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_275,))
                                                    local_t2p_l1045_ab2d5a769b_276 = value_276
                                                    _roots.scopes[-1].append(local_t2p_l1045_ab2d5a769b_276)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_278 = local_t2p_l1043_5ebca06a31_270.get()
                                                    _stmt_stack[-1].append(value_278)
                                                    value_279 = _Cell(value_278)
                                                    _stmt_stack[-1].append(value_279)
                                                    value_280 = local_t2p_l1044_8a09be45bd_272.get()
                                                    _stmt_stack[-1].append(value_280)
                                                    value_281 = _Cell(value_280)
                                                    _stmt_stack[-1].append(value_281)
                                                    value_282 = local_t2p_l1045_ab2d5a769b_276
                                                    value_283 = _Cell(value_282)
                                                    _stmt_stack[-1].append(value_283)
                                                    value_284 = _Cell(True)
                                                    _stmt_stack[-1].append(value_284)
                                                    value_285 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_279, value_281, value_283, value_284)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_286 = local_t2p_l1045_ab2d5a769b_276
                                                value_287 = value_286
                                            return value_287
                                        value_288 = _roots.keep(value_274())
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
                                try:
                                    value_290 = True
                                    value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_290,))
                                    _roots.operands[0].append(value_291)
                                    return value_291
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
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_292 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4405")
                                    _stmt_stack[-1].append(value_292)
                                    value_293 = _Cell("is")
                                    _stmt_stack[-1].append(value_293)
                                    value_294 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_294)
                                    value_295 = _Cell("")
                                    _stmt_stack[-1].append(value_295)
                                    value_296 = _Cell(True)
                                    _stmt_stack[-1].append(value_296)
                                    value_297 = _Cell(True)
                                    _stmt_stack[-1].append(value_297)
                                    def value_298():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_6cf112d395(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_298()
                                        return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_6cf112d395, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_6cf112d395), (state, ))
                                    value_299 = _roots.keep(value_298())
                                    value_300 = _Cell(value_299)
                                    _stmt_stack[-1].append(value_300)
                                    value_301 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_292, value_293, value_294, value_295, value_296, value_297, value_300)
                                    _stmt_stack[-1].append(value_301)
                                    value_302 = _Cell(value_301)
                                    _stmt_stack[-1].append(value_302)
                                    value_303 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_303)
                                    value_304 = _Cell(value_303)
                                    _stmt_stack[-1].append(value_304)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_305 = local_t2p_l1025_d9659c70bd_6.get()
                                            _stmt_stack[-1].append(value_305)
                                            value_306 = _Cell(value_305)
                                            _stmt_stack[-1].append(value_306)
                                            value_307 = local_t2p_l1034_89709077ed_138
                                            value_308 = _Cell(value_307)
                                            _stmt_stack[-1].append(value_308)
                                            value_309 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_308)
                                            _stmt_stack[-1].append(value_309)
                                            value_310 = _Cell(value_309)
                                            _stmt_stack[-1].append(value_310)
                                            value_311 = _roots.keep(_Vector([value_306, value_310], 2))
                                            local_t2p_l1046_8a5979f102_311 = _roots.bind(_Cell(value_311))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_313 = _roots.keep(local_t2p_l1046_8a5979f102_311)
                                        value_314 = value_313
                                    value_315 = _Cell(value_314)
                                    _stmt_stack[-1].append(value_315)
                                    value_316 = _Cell("is")
                                    _stmt_stack[-1].append(value_316)
                                    value_317 = _Cell(True)
                                    _stmt_stack[-1].append(value_317)
                                    value_318 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_302, value_304, value_315, value_316, value_317)
                                    _stmt_stack[-1].append(value_318)
                                    local_t2p_l1047_ebda1aa032_318 = value_318
                                    _roots.scopes[-1].append(local_t2p_l1047_ebda1aa032_318)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_320 = local_t2p_l1047_ebda1aa032_318
                                value_321 = _Cell(value_320)
                                _stmt_stack[-1].append(value_321)
                                value_322 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_321)
                                if value_322:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_324 = local_t2p_l1025_d9659c70bd_6.get()
                                            _stmt_stack[-1].append(value_324)
                                            value_325 = _Cell(value_324)
                                            _stmt_stack[-1].append(value_325)
                                            def value_326():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_327 = 0.0
                                                        value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_327,))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_329 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_329)
                                                    value_330 = value_329
                                                return value_330
                                            value_331 = _roots.keep(value_326())
                                            value_332 = _Cell(value_331)
                                            _stmt_stack[-1].append(value_332)
                                            value_333 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_325, value_332)
                                            value_334 = not (value_333)
                                            value_335 = value_334
                                            value_336 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_335,))
                                            _stmt_stack[-1].append(value_336)
                                            local_t2p_l1048_766e164b27_336 = value_336
                                            _roots.scopes[-1].append(local_t2p_l1048_766e164b27_336)
                                        value_338 = local_t2p_l1048_766e164b27_336
                                        value_339 = _Cell(value_338)
                                        _stmt_stack[-1].append(value_339)
                                        value_340 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_339)
                                        if value_340:
                                            value_342 = local_t2p_l1048_766e164b27_336
                                            value_341 = value_342
                                        else:
                                            value_343 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3913")
                                            _stmt_stack[-1].append(value_343)
                                            value_344 = _Cell("has")
                                            _stmt_stack[-1].append(value_344)
                                            value_345 = _Cell(2.0)
                                            _stmt_stack[-1].append(value_345)
                                            value_346 = _Cell("")
                                            _stmt_stack[-1].append(value_346)
                                            value_347 = _Cell(True)
                                            _stmt_stack[-1].append(value_347)
                                            value_348 = _Cell(True)
                                            _stmt_stack[-1].append(value_348)
                                            def value_349():
                                                def invoke(argument0, argument1, argument2, argument3):
                                                    return unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                def clone():
                                                    return value_349()
                                                return _Function(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7, invoke, clone, state._function_code(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7), (state, ))
                                            value_350 = _roots.keep(value_349())
                                            value_351 = _Cell(value_350)
                                            _stmt_stack[-1].append(value_351)
                                            value_352 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_343, value_344, value_345, value_346, value_347, value_348, value_351)
                                            _stmt_stack[-1].append(value_352)
                                            value_353 = _Cell(value_352)
                                            _stmt_stack[-1].append(value_353)
                                            value_354 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_354)
                                            value_355 = _Cell(value_354)
                                            _stmt_stack[-1].append(value_355)
                                            def value_356():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_357 = local_t2p_l1023_c295018892_4.get()
                                                        _stmt_stack[-1].append(value_357)
                                                        value_358 = _Cell(value_357)
                                                        _stmt_stack[-1].append(value_358)
                                                        value_359 = _Cell("base_")
                                                        _stmt_stack[-1].append(value_359)
                                                        value_360 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_358, value_359)
                                                        _stmt_stack[-1].append(value_360)
                                                        value_361 = _Cell(value_360)
                                                        _stmt_stack[-1].append(value_361)
                                                        value_362 = local_t2p_l1024_b77f686448_5.get()
                                                        _stmt_stack[-1].append(value_362)
                                                        value_363 = _Cell(value_362)
                                                        _stmt_stack[-1].append(value_363)
                                                        value_364 = _roots.keep(_Vector([value_361, value_363], 2))
                                                        local_t2p_l1049_1a0bc7ea77_364 = _roots.bind(_Cell(value_364))
                                                    value_366 = _roots.keep(local_t2p_l1049_1a0bc7ea77_364)
                                                    value_367 = value_366
                                                return value_367
                                            value_368 = _roots.keep(value_356())
                                            value_369 = _Cell(value_368)
                                            _stmt_stack[-1].append(value_369)
                                            value_370 = _Cell("has")
                                            _stmt_stack[-1].append(value_370)
                                            value_371 = _Cell(True)
                                            _stmt_stack[-1].append(value_371)
                                            value_372 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_353, value_355, value_369, value_370, value_371)
                                            _stmt_stack[-1].append(value_372)
                                            value_341 = value_372
                                        value_373 = _roots.keep(value_341)
                                    value_323 = value_373
                                else:
                                    value_374 = local_t2p_l1047_ebda1aa032_318
                                    value_323 = value_374
                                value_375 = _roots.keep(value_323)
                            value_376 = _Cell(value_375)
                            _stmt_stack[-1].append(value_376)
                            value_377 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_376)
                            if value_377:
                                try:
                                    value_378 = True
                                    value_379 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_378,))
                                    _roots.operands[0].append(value_379)
                                    return value_379
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        _stmt_stack.append([])
                        try:
                            value_380 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:16922")
                            _stmt_stack[-1].append(value_380)
                            value_381 = _Cell("prepareCopy")
                            _stmt_stack[-1].append(value_381)
                            value_382 = _Cell(1.0)
                            _stmt_stack[-1].append(value_382)
                            value_383 = _Cell("")
                            _stmt_stack[-1].append(value_383)
                            value_384 = _Cell(True)
                            _stmt_stack[-1].append(value_384)
                            value_385 = _Cell(True)
                            _stmt_stack[-1].append(value_385)
                            def value_386():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_0a287e4fd8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_386()
                                return _Function(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_0a287e4fd8, invoke, clone, state._function_code(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_0a287e4fd8), (state, ))
                            value_387 = _roots.keep(value_386())
                            value_388 = _Cell(value_387)
                            _stmt_stack[-1].append(value_388)
                            value_389 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_380, value_381, value_382, value_383, value_384, value_385, value_388)
                            _stmt_stack[-1].append(value_389)
                            value_390 = _Cell(value_389)
                            _stmt_stack[-1].append(value_390)
                            value_391 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_391)
                            value_392 = _Cell(value_391)
                            _stmt_stack[-1].append(value_392)
                            with _roots.heap.scope_context:
                                try:
                                    value_393 = local_t2p_l1023_c295018892_4.get()
                                    value_394 = _Cell(value_393)
                                    value_395 = _Vector([value_394], 1)
                                    local_t2p_l1050_c6e972a369_395 = _roots.bind(_Cell(value_395))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_397 = _roots.keep(local_t2p_l1050_c6e972a369_395)
                                value_398 = value_397
                            value_399 = _Cell(value_398)
                            _stmt_stack[-1].append(value_399)
                            value_400 = _Cell("prepareCopy")
                            _stmt_stack[-1].append(value_400)
                            value_401 = _Cell(True)
                            _stmt_stack[-1].append(value_401)
                            value_402 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_390, value_392, value_399, value_400, value_401)
                            _stmt_stack[-1].append(value_402)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_403 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:16767")
                            _stmt_stack[-1].append(value_403)
                            value_404 = _Cell("markChanged")
                            _stmt_stack[-1].append(value_404)
                            value_405 = _Cell(1.0)
                            _stmt_stack[-1].append(value_405)
                            value_406 = _Cell("")
                            _stmt_stack[-1].append(value_406)
                            value_407 = _Cell(True)
                            _stmt_stack[-1].append(value_407)
                            value_408 = _Cell(True)
                            _stmt_stack[-1].append(value_408)
                            def value_409():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_409()
                                return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d), (state, ))
                            value_410 = _roots.keep(value_409())
                            value_411 = _Cell(value_410)
                            _stmt_stack[-1].append(value_411)
                            value_412 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_403, value_404, value_405, value_406, value_407, value_408, value_411)
                            _stmt_stack[-1].append(value_412)
                            value_413 = _Cell(value_412)
                            _stmt_stack[-1].append(value_413)
                            value_414 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_414)
                            value_415 = _Cell(value_414)
                            _stmt_stack[-1].append(value_415)
                            with _roots.heap.scope_context:
                                try:
                                    value_416 = local_t2p_l1023_c295018892_4.get()
                                    value_417 = _Cell(value_416)
                                    value_418 = _Vector([value_417], 1)
                                    local_t2p_l1051_c275c7fbfe_418 = _roots.bind(_Cell(value_418))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_420 = _roots.keep(local_t2p_l1051_c275c7fbfe_418)
                                value_421 = value_420
                            value_422 = _Cell(value_421)
                            _stmt_stack[-1].append(value_422)
                            value_423 = _Cell("markChanged")
                            _stmt_stack[-1].append(value_423)
                            value_424 = _Cell(True)
                            _stmt_stack[-1].append(value_424)
                            value_425 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_413, value_415, value_422, value_423, value_424)
                            _stmt_stack[-1].append(value_425)
                        except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_426 = local_t2p_l1023_c295018892_4.get()
                                _stmt_stack[-1].append(value_426)
                                value_427 = _Cell(value_426)
                                _stmt_stack[-1].append(value_427)
                                value_428 = _Cell("copy_")
                                _stmt_stack[-1].append(value_428)
                                value_429 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_427, value_428)
                                _stmt_stack[-1].append(value_429)
                                value_430 = _Cell(value_429)
                                _stmt_stack[-1].append(value_430)
                                value_431 = local_t2p_l1024_b77f686448_5.get()
                                _stmt_stack[-1].append(value_431)
                                value_432 = _Cell(value_431)
                                _stmt_stack[-1].append(value_432)
                                value_433 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_430, value_432)
                                _stmt_stack[-1].append(value_433)
                                value_434 = _Cell(value_433)
                                _stmt_stack[-1].append(value_434)
                                value_435 = local_t2p_l1025_d9659c70bd_6.get()
                                _stmt_stack[-1].append(value_435)
                                value_436 = _Cell(value_435)
                                _stmt_stack[-1].append(value_436)
                                value_437 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_434, value_436)
                                value_438 = value_437
                                value_439 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_438,))
                                _stmt_stack[-1].append(value_439)
                                local_t2p_l1052_78b45c0cec_439 = value_439
                                _roots.scopes[-1].append(local_t2p_l1052_78b45c0cec_439)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_441 = local_t2p_l1052_78b45c0cec_439
                            value_442 = _Cell(value_441)
                            _stmt_stack[-1].append(value_442)
                            value_443 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_442)
                            if value_443:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_445 = local_t2p_l1025_d9659c70bd_6.get()
                                        _stmt_stack[-1].append(value_445)
                                        value_446 = _Cell(value_445)
                                        _stmt_stack[-1].append(value_446)
                                        def value_447():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_448 = 0.0
                                                    value_449 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_448,))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_450 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_450)
                                                value_451 = value_450
                                            return value_451
                                        value_452 = _roots.keep(value_447())
                                        value_453 = _Cell(value_452)
                                        _stmt_stack[-1].append(value_453)
                                        value_454 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_446, value_453)
                                        value_455 = not (value_454)
                                        value_456 = value_455
                                        value_457 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_456,))
                                        _stmt_stack[-1].append(value_457)
                                        local_t2p_l1053_2918442e62_457 = value_457
                                        _roots.scopes[-1].append(local_t2p_l1053_2918442e62_457)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_459 = local_t2p_l1053_2918442e62_457
                                    value_460 = _Cell(value_459)
                                    _stmt_stack[-1].append(value_460)
                                    value_461 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_460)
                                    if value_461:
                                        value_463 = local_t2p_l1053_2918442e62_457
                                        value_462 = value_463
                                    else:
                                        value_464 = local_t2p_l1023_c295018892_4.get()
                                        _stmt_stack[-1].append(value_464)
                                        value_465 = _Cell(value_464)
                                        _stmt_stack[-1].append(value_465)
                                        value_466 = _Cell("copy_")
                                        _stmt_stack[-1].append(value_466)
                                        value_467 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_465, value_466)
                                        _stmt_stack[-1].append(value_467)
                                        value_468 = _Cell(value_467)
                                        _stmt_stack[-1].append(value_468)
                                        value_469 = local_t2p_l1024_b77f686448_5.get()
                                        _stmt_stack[-1].append(value_469)
                                        value_470 = _Cell(value_469)
                                        _stmt_stack[-1].append(value_470)
                                        value_471 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_468, value_470)
                                        value_472 = value_471
                                        value_473 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_472,))
                                        _stmt_stack[-1].append(value_473)
                                        value_462 = value_473
                                    value_474 = _roots.keep(value_462)
                                value_444 = value_474
                            else:
                                value_475 = local_t2p_l1052_78b45c0cec_439
                                value_444 = value_475
                            value_476 = _roots.keep(value_444)
                        local_t2p_l1054_6d22659b4b_476 = value_476
                        _roots.scopes[-1].append(local_t2p_l1054_6d22659b4b_476)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_478 = local_t2p_l1054_6d22659b4b_476
                    value_479 = _Cell(value_478)
                    _stmt_stack[-1].append(value_479)
                    value_480 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_479)
                    if value_480:
                        value_482 = local_t2p_l1054_6d22659b4b_476
                        value_481 = value_482
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_483 = _Cell("Number")
                                        _stmt_stack[-1].append(value_483)
                                        value_484 = _Cell(True)
                                        _stmt_stack[-1].append(value_484)
                                        value_485 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_483, value_484)
                                        _stmt_stack[-1].append(value_485)
                                        local_t2p_l1055_c754651b30_485 = value_485
                                        _roots.scopes[-1].append(local_t2p_l1055_c754651b30_485)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_487 = local_t2p_l1055_c754651b30_485
                                        value_488 = _Cell(value_487)
                                        _stmt_stack[-1].append(value_488)
                                        value_489 = "isNaN"
                                        value_490 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_489,))
                                        _stmt_stack[-1].append(value_490)
                                        value_491 = _Cell(value_490)
                                        _stmt_stack[-1].append(value_491)
                                        value_492 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_488, value_491)
                                        _stmt_stack[-1].append(value_492)
                                        local_t2p_l1056_07a6cac437_492 = value_492
                                        _roots.scopes[-1].append(local_t2p_l1056_07a6cac437_492)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_494 = local_t2p_l1055_c754651b30_485
                                        value_495 = _Cell(value_494)
                                        _stmt_stack[-1].append(value_495)
                                        value_496 = local_t2p_l1056_07a6cac437_492
                                        value_497 = _Cell(value_496)
                                        _stmt_stack[-1].append(value_497)
                                        value_498 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_495, value_497)
                                        _stmt_stack[-1].append(value_498)
                                        local_t2p_l1057_38a370793d_498 = value_498
                                        _roots.scopes[-1].append(local_t2p_l1057_38a370793d_498)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_500 = local_t2p_l1057_38a370793d_498
                                    value_501 = _Cell(value_500)
                                    _stmt_stack[-1].append(value_501)
                                    value_502 = local_t2p_l1055_c754651b30_485
                                    value_503 = _Cell(value_502)
                                    _stmt_stack[-1].append(value_503)
                                    value_504 = local_t2p_l1056_07a6cac437_492
                                    value_505 = _Cell(value_504)
                                    _stmt_stack[-1].append(value_505)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_506 = local_t2p_l1025_d9659c70bd_6.get()
                                            value_507 = _Cell(value_506)
                                            value_508 = _Vector([value_507], 1)
                                            local_t2p_l1058_45c2ad1b1e_508 = _roots.bind(_Cell(value_508))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_510 = _roots.keep(local_t2p_l1058_45c2ad1b1e_508)
                                        value_511 = value_510
                                    value_512 = _Cell(value_511)
                                    _stmt_stack[-1].append(value_512)
                                    value_513 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_501, value_503, value_505, value_512)
                                    _stmt_stack[-1].append(value_513)
                                    value_514 = value_513
                                local_t2p_l1059_28710943fe_514 = value_514
                                _roots.scopes[-1].append(local_t2p_l1059_28710943fe_514)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_516 = local_t2p_l1059_28710943fe_514
                            value_517 = _Cell(value_516)
                            _stmt_stack[-1].append(value_517)
                            value_518 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_517)
                            if value_518:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_520 = _Cell("Number")
                                        _stmt_stack[-1].append(value_520)
                                        value_521 = _Cell(True)
                                        _stmt_stack[-1].append(value_521)
                                        value_522 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_520, value_521)
                                        _stmt_stack[-1].append(value_522)
                                        local_t2p_l1060_b52a25be5c_522 = value_522
                                        _roots.scopes[-1].append(local_t2p_l1060_b52a25be5c_522)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_524 = local_t2p_l1060_b52a25be5c_522
                                        value_525 = _Cell(value_524)
                                        _stmt_stack[-1].append(value_525)
                                        value_526 = "isNaN"
                                        value_527 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_526,))
                                        _stmt_stack[-1].append(value_527)
                                        value_528 = _Cell(value_527)
                                        _stmt_stack[-1].append(value_528)
                                        value_529 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_525, value_528)
                                        _stmt_stack[-1].append(value_529)
                                        local_t2p_l1061_5e89641294_529 = value_529
                                        _roots.scopes[-1].append(local_t2p_l1061_5e89641294_529)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_531 = local_t2p_l1060_b52a25be5c_522
                                        value_532 = _Cell(value_531)
                                        _stmt_stack[-1].append(value_532)
                                        value_533 = local_t2p_l1061_5e89641294_529
                                        value_534 = _Cell(value_533)
                                        _stmt_stack[-1].append(value_534)
                                        value_535 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_532, value_534)
                                        _stmt_stack[-1].append(value_535)
                                        local_t2p_l1062_6b4fc901c6_535 = value_535
                                        _roots.scopes[-1].append(local_t2p_l1062_6b4fc901c6_535)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_537 = local_t2p_l1062_6b4fc901c6_535
                                    value_538 = _Cell(value_537)
                                    _stmt_stack[-1].append(value_538)
                                    value_539 = local_t2p_l1060_b52a25be5c_522
                                    value_540 = _Cell(value_539)
                                    _stmt_stack[-1].append(value_540)
                                    value_541 = local_t2p_l1061_5e89641294_529
                                    value_542 = _Cell(value_541)
                                    _stmt_stack[-1].append(value_542)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_543 = local_t2p_l1023_c295018892_4.get()
                                            _stmt_stack[-1].append(value_543)
                                            value_544 = _Cell(value_543)
                                            _stmt_stack[-1].append(value_544)
                                            value_545 = _Cell("copy_")
                                            _stmt_stack[-1].append(value_545)
                                            value_546 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_544, value_545)
                                            _stmt_stack[-1].append(value_546)
                                            value_547 = _Cell(value_546)
                                            _stmt_stack[-1].append(value_547)
                                            value_548 = local_t2p_l1024_b77f686448_5.get()
                                            _stmt_stack[-1].append(value_548)
                                            value_549 = _Cell(value_548)
                                            _stmt_stack[-1].append(value_549)
                                            value_550 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_547, value_549)
                                            _stmt_stack[-1].append(value_550)
                                            value_551 = _Cell(value_550)
                                            _stmt_stack[-1].append(value_551)
                                            value_552 = _roots.keep(_Vector([value_551], 1))
                                            local_t2p_l1063_0832bcb60b_552 = _roots.bind(_Cell(value_552))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_554 = _roots.keep(local_t2p_l1063_0832bcb60b_552)
                                        value_555 = value_554
                                    value_556 = _Cell(value_555)
                                    _stmt_stack[-1].append(value_556)
                                    value_557 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_538, value_540, value_542, value_556)
                                    _stmt_stack[-1].append(value_557)
                                    value_558 = value_557
                                value_519 = value_558
                            else:
                                value_559 = local_t2p_l1059_28710943fe_514
                                value_519 = value_559
                            value_560 = _roots.keep(value_519)
                        value_481 = value_560
                    value_561 = _roots.keep(value_481)
                value_562 = _Cell(value_561)
                _stmt_stack[-1].append(value_562)
                value_563 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_562)
                if value_563:
                    try:
                        value_564 = True
                        value_565 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_564,))
                        _roots.operands[0].append(value_565)
                        return value_565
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
                        value_566 = local_t2p_l1023_c295018892_4.get()
                        _stmt_stack[-1].append(value_566)
                        value_567 = _Cell(value_566)
                        _stmt_stack[-1].append(value_567)
                        value_568 = _Cell("copy_")
                        _stmt_stack[-1].append(value_568)
                        value_569 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_567, value_568)
                        _stmt_stack[-1].append(value_569)
                        local_t2p_l1064_86bb99a3f7_569 = value_569
                        _roots.scopes[-1].append(local_t2p_l1064_86bb99a3f7_569)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_571 = local_t2p_l1024_b77f686448_5.get()
                        local_t2p_l1065_b6437e2bdf_571 = value_571
                        _roots.scopes[-1].append(local_t2p_l1065_b6437e2bdf_571)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_573 = local_t2p_l1025_d9659c70bd_6.get()
                            local_t2p_l1066_a9cef2f0ee_573 = value_573
                            _roots.scopes[-1].append(local_t2p_l1066_a9cef2f0ee_573)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_575 = local_t2p_l1064_86bb99a3f7_569
                            value_576 = _Cell(value_575)
                            _stmt_stack[-1].append(value_576)
                            value_577 = local_t2p_l1065_b6437e2bdf_571
                            value_578 = _Cell(value_577)
                            _stmt_stack[-1].append(value_578)
                            value_579 = local_t2p_l1066_a9cef2f0ee_573
                            value_580 = _Cell(value_579)
                            _stmt_stack[-1].append(value_580)
                            value_581 = _Cell(True)
                            _stmt_stack[-1].append(value_581)
                            value_582 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_576, value_578, value_580, value_581)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_583 = local_t2p_l1066_a9cef2f0ee_573
                        value_584 = value_583
                    value_585 = _roots.keep(value_584)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_586 = local_t2p_l1023_c295018892_4.get()
                        _stmt_stack[-1].append(value_586)
                        value_587 = _Cell(value_586)
                        _stmt_stack[-1].append(value_587)
                        value_588 = _Cell("assigned_")
                        _stmt_stack[-1].append(value_588)
                        value_589 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_587, value_588)
                        _stmt_stack[-1].append(value_589)
                        local_t2p_l1067_c3e4b71e2a_589 = value_589
                        _roots.scopes[-1].append(local_t2p_l1067_c3e4b71e2a_589)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_591 = local_t2p_l1024_b77f686448_5.get()
                        local_t2p_l1068_9c6f4a6a20_591 = value_591
                        _roots.scopes[-1].append(local_t2p_l1068_9c6f4a6a20_591)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_593 = True
                            value_594 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_593,))
                            local_t2p_l1069_35e641afb9_594 = value_594
                            _roots.scopes[-1].append(local_t2p_l1069_35e641afb9_594)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_596 = local_t2p_l1067_c3e4b71e2a_589
                            value_597 = _Cell(value_596)
                            _stmt_stack[-1].append(value_597)
                            value_598 = local_t2p_l1068_9c6f4a6a20_591
                            value_599 = _Cell(value_598)
                            _stmt_stack[-1].append(value_599)
                            value_600 = local_t2p_l1069_35e641afb9_594
                            value_601 = _Cell(value_600)
                            _stmt_stack[-1].append(value_601)
                            value_602 = _Cell(True)
                            _stmt_stack[-1].append(value_602)
                            value_603 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_597, value_599, value_601, value_602)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_604 = local_t2p_l1069_35e641afb9_594
                        value_605 = value_604
                    value_606 = _roots.keep(value_605)
            except (_Return, _Thrown) as _stmt_error:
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
                value_607 = True
                value_608 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_607,))
                _roots.operands[0].append(value_608)
                return value_608
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_609 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_609)
                return value_609
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_724375be58 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_724375be58(state, local_t2p_l1138_803c20f5a9_0, local_t2p_l1139_adc0719576_1, local_t2p_l1140_d1dba124eb_2, local_t2p_l1141_7fa8b14fcb_3, local_t2p_l1142_1894439895_4):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_724375be58"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_724375be58, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_e6a74994bc62, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_724375be58:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import arguments_676cb3286c as unit_e6a74994bc62
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_724375be58 = True
    with state._heap.frame(state, (local_t2p_l1138_803c20f5a9_0, local_t2p_l1139_adc0719576_1, local_t2p_l1140_d1dba124eb_2, local_t2p_l1141_7fa8b14fcb_3, local_t2p_l1142_1894439895_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("arguments")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l1143_8eebfb4069_8 = value_8
                _roots.scopes[-1].append(local_t2p_l1143_8eebfb4069_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l1143_8eebfb4069_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1139_adc0719576_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    try:
                        value_14 = _Vector([], 0)
                        local_t2p_l1144_c87b11c899_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l1144_c87b11c899_14)
                    value_17 = value_16
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_e6a74994bc62.fn_t2p_rt_arguments_ts_jsArgumentsNew_423___80573e0885(state, value_13, value_18, value_19, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_25 = local_t2p_l1143_8eebfb4069_8
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("arguments")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_26, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l1145_410750a4d8_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l1145_410750a4d8_28)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_30 = 0.0
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_30,))
                        local_t2p_l1146_cfff42b6f7_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l1146_cfff42b6f7_31)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_33 = local_t2p_l1143_8eebfb4069_8
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell("arguments")
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_34, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = 0.0
                            value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_38,))
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_37, value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = 0.0
                            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_43,))
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_42, value_45)
                            _stmt_stack[-1].append(value_46)
                            local_t2p_l1147_0f0441cc3f_46 = value_46
                            _roots.scopes[-1].append(local_t2p_l1147_0f0441cc3f_46)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_48 = local_t2p_l1145_410750a4d8_28
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = local_t2p_l1146_cfff42b6f7_31
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = local_t2p_l1147_0f0441cc3f_46
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(True)
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_49, value_51, value_53, value_54)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_56 = local_t2p_l1147_0f0441cc3f_46
                        value_57 = value_56
                    value_58 = _roots.keep(value_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_59 = local_t2p_l1138_803c20f5a9_0.get()
                        local_t2p_l1148_47a2de92d5_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l1148_47a2de92d5_59)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l1148_47a2de92d5_59
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = "apply"
                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_62, value_65)
                        _stmt_stack[-1].append(value_66)
                        local_t2p_l1149_9821e3a5c3_66 = value_66
                        _roots.scopes[-1].append(local_t2p_l1149_9821e3a5c3_66)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_68 = local_t2p_l1148_47a2de92d5_59
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l1149_9821e3a5c3_66
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_69, value_71)
                        _stmt_stack[-1].append(value_72)
                        local_t2p_l1150_5c304d2740_72 = value_72
                        _roots.scopes[-1].append(local_t2p_l1150_5c304d2740_72)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_74 = local_t2p_l1150_5c304d2740_72
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = local_t2p_l1148_47a2de92d5_59
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = local_t2p_l1149_9821e3a5c3_66
                    value_79 = _Cell(value_78)
                    _stmt_stack[-1].append(value_79)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_80 = local_t2p_l1142_1894439895_4.get()
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = local_t2p_l1143_8eebfb4069_8
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = _Cell("arguments")
                            _stmt_stack[-1].append(value_84)
                            value_85 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_83, value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = _roots.keep(_Vector([value_81, value_86], 2))
                            local_t2p_l1151_df4acaaa09_87 = _roots.bind(_Cell(value_87))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_89 = _roots.keep(local_t2p_l1151_df4acaaa09_87)
                        value_90 = value_89
                    value_91 = _Cell(value_90)
                    _stmt_stack[-1].append(value_91)
                    value_92 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_75, value_77, value_79, value_91)
                    _stmt_stack[-1].append(value_92)
                    value_93 = value_92
                _roots.operands[0].append(value_93)
                return value_93
            except (_Return, _Thrown) as _stmt_error:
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
                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_94)
                return value_94
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_46de6878f8 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_46de6878f8(state, local_t2p_l1237_51684aa8a9_0, local_t2p_l1238_cfe46f1cdd_1, local_t2p_l1239_e2d518f83b_2, local_t2p_l1240_56958605a0_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_46de6878f8"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_46de6878f8, unit_2bc0b27e3f94, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_46de6878f8:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_46de6878f8 = True
    with state._heap.frame(state, (local_t2p_l1237_51684aa8a9_0, local_t2p_l1238_cfe46f1cdd_1, local_t2p_l1239_e2d518f83b_2, local_t2p_l1240_56958605a0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1238_cfe46f1cdd_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1240_56958605a0_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1237_51684aa8a9_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1240_56958605a0_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1240_56958605a0_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_3803c300d2(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a29d5636a9 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_a29d5636a9(state, local_t2p_l1475_3ec11760ae_0, local_t2p_l1476_18da7eec56_1, local_t2p_l1477_e6f7eae089_2, local_t2p_l1478_9de4f182bf_3, local_t2p_l1479_a540d97b25_4, local_t2p_l1480_981f205935_5, local_t2p_l1481_4fb054f1df_6):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_a29d5636a9"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a29d5636a9, unit_9efdf695ef3d, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a29d5636a9:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a29d5636a9 = True
    with state._heap.frame(state, (local_t2p_l1475_3ec11760ae_0, local_t2p_l1476_18da7eec56_1, local_t2p_l1477_e6f7eae089_2, local_t2p_l1478_9de4f182bf_3, local_t2p_l1479_a540d97b25_4, local_t2p_l1480_981f205935_5, local_t2p_l1481_4fb054f1df_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1475_3ec11760ae_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1476_18da7eec56_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1477_e6f7eae089_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1481_4fb054f1df_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1478_9de4f182bf_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1479_a540d97b25_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1481_4fb054f1df_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l1481_4fb054f1df_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(1.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_7870e785dc(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24, value_29)
                _stmt_stack[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e81381d14d = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_e81381d14d(state, local_t2p_l1671_6371ac42f6_0, local_t2p_l1672_81284dc594_1, local_t2p_l1673_422f307572_2, local_t2p_l1674_9f13339adc_3, local_t2p_l1675_fb8b5f4f14_4, local_t2p_l1676_cd24b91367_5, local_t2p_l1677_ab66f141b7_6, local_t2p_l1678_c6eacc41ab_7):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_e81381d14d"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e81381d14d, unit_76991e6ba1af, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e81381d14d:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e81381d14d = True
    with state._heap.frame(state, (local_t2p_l1671_6371ac42f6_0, local_t2p_l1672_81284dc594_1, local_t2p_l1673_422f307572_2, local_t2p_l1674_9f13339adc_3, local_t2p_l1675_fb8b5f4f14_4, local_t2p_l1676_cd24b91367_5, local_t2p_l1677_ab66f141b7_6, local_t2p_l1678_c6eacc41ab_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1671_6371ac42f6_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1672_81284dc594_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1673_422f307572_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1674_9f13339adc_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1678_c6eacc41ab_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1675_fb8b5f4f14_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1676_cd24b91367_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l1677_ab66f141b7_6.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l1678_c6eacc41ab_7.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(0.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l1678_c6eacc41ab_7.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(1.0)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l1678_c6eacc41ab_7.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(2.0)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l1678_c6eacc41ab_7.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(3.0)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_41, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_142eddfa2a(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_29, value_34, value_39, value_44)
                _stmt_stack[-1].append(value_45)
                _roots.operands[0].append(value_45)
                return value_45
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d238539b9f = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_d238539b9f(state, local_t2p_l1872_ea13bd2ce0_0, local_t2p_l1873_5d89422a0c_1, local_t2p_l1874_3c5f62cc84_2, local_t2p_l1875_b917b22da8_3, local_t2p_l1876_600a8ef9d1_4, local_t2p_l1877_7db9bedb31_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_d238539b9f"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d238539b9f, unit_c5fed1039dd5, unit_f240a93cc29d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d238539b9f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d238539b9f = True
    with state._heap.frame(state, (local_t2p_l1872_ea13bd2ce0_0, local_t2p_l1873_5d89422a0c_1, local_t2p_l1874_3c5f62cc84_2, local_t2p_l1875_b917b22da8_3, local_t2p_l1876_600a8ef9d1_4, local_t2p_l1877_7db9bedb31_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1872_ea13bd2ce0_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1873_5d89422a0c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1877_7db9bedb31_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1874_3c5f62cc84_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1875_b917b22da8_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1876_600a8ef9d1_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1877_7db9bedb31_5.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l1877_7db9bedb31_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(1.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l1877_7db9bedb31_5.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(2.0)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l1877_7db9bedb31_5.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(3.0)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_29f2049a12(state, value_8, value_10, value_12, value_14, value_16, value_18, value_23, value_28, value_33, value_38)
                _stmt_stack[-1].append(value_39)
                _roots.operands[0].append(value_39)
                return value_39
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_aa7320ab2d = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_aa7320ab2d(state, local_t2p_l2132_a3de062bdb_0, local_t2p_l2133_a1f614e70a_1, local_t2p_l2134_d72e05915b_2, local_t2p_l2135_a8c0a85d66_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_aa7320ab2d"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_aa7320ab2d, unit_c5fed1039dd5, unit_f240a93cc29d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_aa7320ab2d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_aa7320ab2d = True
    with state._heap.frame(state, (local_t2p_l2132_a3de062bdb_0, local_t2p_l2133_a1f614e70a_1, local_t2p_l2134_d72e05915b_2, local_t2p_l2135_a8c0a85d66_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2135_a8c0a85d66_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2132_a3de062bdb_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2133_a1f614e70a_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2134_d72e05915b_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2135_a8c0a85d66_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_7ce2d8b477(state, value_6, value_8, value_10, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f1d8794a0a = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_f1d8794a0a(state, local_t2p_l2278_1ac2de322d_0, local_t2p_l2279_cf686790b4_1, local_t2p_l2280_3e4f9a1b51_2, local_t2p_l2281_1e151c0f9a_3, local_t2p_l2282_669bd9c4bd_4, local_t2p_l2283_2dbf54724d_5, local_t2p_l2284_7efd6eda57_6):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_f1d8794a0a"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f1d8794a0a, unit_014911dcc996, unit_232313f05355, unit_76991e6ba1af, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f1d8794a0a:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f1d8794a0a = True
    with state._heap.frame(state, (local_t2p_l2278_1ac2de322d_0, local_t2p_l2279_cf686790b4_1, local_t2p_l2280_3e4f9a1b51_2, local_t2p_l2281_1e151c0f9a_3, local_t2p_l2282_669bd9c4bd_4, local_t2p_l2283_2dbf54724d_5, local_t2p_l2284_7efd6eda57_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("state")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l2285_cb2d10ff71_10 = value_10
                _roots.scopes[-1].append(local_t2p_l2285_cb2d10ff71_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l2285_cb2d10ff71_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2281_1e151c0f9a_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("DRAFT_STATE")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l2280_3e4f9a1b51_2.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l2285_cb2d10ff71_10
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _roots.keep(_Vector([value_33], 1))
                        local_t2p_l2286_8007a5bccd_34 = _roots.bind(_Cell(value_34))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = _roots.keep(local_t2p_l2286_8007a5bccd_34)
                    value_37 = value_36
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("assertUnrevoked")
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(True)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_27, value_29, value_38, value_39, value_40)
                _stmt_stack[-1].append(value_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                                value_42 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4647")
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell("latest")
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell(1.0)
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell("")
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell(True)
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(True)
                                _stmt_stack[-1].append(value_47)
                                def value_48():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_48()
                                    return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231), (state, ))
                                value_49 = _roots.keep(value_48())
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_42, value_43, value_44, value_45, value_46, value_47, value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_53)
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_55 = local_t2p_l2285_cb2d10ff71_10
                                        value_56 = _Cell(value_55)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = _Cell(value_57)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = _roots.keep(_Vector([value_58], 1))
                                        local_t2p_l2287_275f1999bb_59 = _roots.bind(_Cell(value_59))
                                    value_61 = _roots.keep(local_t2p_l2287_275f1999bb_59)
                                    value_62 = value_61
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = _Cell("latest")
                                _stmt_stack[-1].append(value_64)
                                value_65 = _Cell(True)
                                _stmt_stack[-1].append(value_65)
                                value_66 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_52, value_54, value_63, value_64, value_65)
                                _stmt_stack[-1].append(value_66)
                                local_t2p_l2288_a507475d5f_66 = value_66
                                _roots.scopes[-1].append(local_t2p_l2288_a507475d5f_66)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_68 = local_t2p_l2288_a507475d5f_66
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = "has"
                                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
                                _stmt_stack[-1].append(value_71)
                                value_72 = _Cell(value_71)
                                _stmt_stack[-1].append(value_72)
                                value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_69, value_72)
                                _stmt_stack[-1].append(value_73)
                                local_t2p_l2289_1cf227b0d9_73 = value_73
                                _roots.scopes[-1].append(local_t2p_l2289_1cf227b0d9_73)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_75 = local_t2p_l2288_a507475d5f_66
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = local_t2p_l2289_1cf227b0d9_73
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_76, value_78)
                                _stmt_stack[-1].append(value_79)
                                local_t2p_l2290_6d1b98ad54_79 = value_79
                                _roots.scopes[-1].append(local_t2p_l2290_6d1b98ad54_79)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_81 = local_t2p_l2290_6d1b98ad54_79
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = local_t2p_l2288_a507475d5f_66
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = local_t2p_l2289_1cf227b0d9_73
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            with _roots.heap.scope_context:
                                try:
                                    value_87 = local_t2p_l2283_2dbf54724d_5.get()
                                    value_88 = _Cell(value_87)
                                    value_89 = _Vector([value_88], 1)
                                    local_t2p_l2291_f043f8c07b_89 = _roots.bind(_Cell(value_89))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_91 = _roots.keep(local_t2p_l2291_f043f8c07b_89)
                                value_92 = value_91
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_82, value_84, value_86, value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = value_94
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_96)
                        value_98 = not (value_97)
                        value_99 = value_98
                        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_99,))
                        _stmt_stack[-1].append(value_100)
                        local_t2p_l2292_b2ab7afeb7_100 = value_100
                        _roots.scopes[-1].append(local_t2p_l2292_b2ab7afeb7_100)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_102 = local_t2p_l2292_b2ab7afeb7_100
                    value_103 = _Cell(value_102)
                    _stmt_stack[-1].append(value_103)
                    value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_103)
                    if value_104:
                        value_106 = local_t2p_l2292_b2ab7afeb7_100
                        value_105 = value_106
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_107 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4647")
                                _stmt_stack[-1].append(value_107)
                                value_108 = _Cell("latest")
                                _stmt_stack[-1].append(value_108)
                                value_109 = _Cell(1.0)
                                _stmt_stack[-1].append(value_109)
                                value_110 = _Cell("")
                                _stmt_stack[-1].append(value_110)
                                value_111 = _Cell(True)
                                _stmt_stack[-1].append(value_111)
                                value_112 = _Cell(True)
                                _stmt_stack[-1].append(value_112)
                                def value_113():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_113()
                                    return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231), (state, ))
                                value_114 = _roots.keep(value_113())
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_107, value_108, value_109, value_110, value_111, value_112, value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = _Cell(value_116)
                                _stmt_stack[-1].append(value_117)
                                value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_118)
                                value_119 = _Cell(value_118)
                                _stmt_stack[-1].append(value_119)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_120 = local_t2p_l2285_cb2d10ff71_10
                                        value_121 = _Cell(value_120)
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121)
                                        _stmt_stack[-1].append(value_122)
                                        value_123 = _Cell(value_122)
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = _roots.keep(_Vector([value_123], 1))
                                        local_t2p_l2293_7ff8aea2ec_124 = _roots.bind(_Cell(value_124))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_126 = _roots.keep(local_t2p_l2293_7ff8aea2ec_124)
                                    value_127 = value_126
                                value_128 = _Cell(value_127)
                                _stmt_stack[-1].append(value_128)
                                value_129 = _Cell("latest")
                                _stmt_stack[-1].append(value_129)
                                value_130 = _Cell(True)
                                _stmt_stack[-1].append(value_130)
                                value_131 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_117, value_119, value_128, value_129, value_130)
                                _stmt_stack[-1].append(value_131)
                                local_t2p_l2294_fa6268923a_131 = value_131
                                _roots.scopes[-1].append(local_t2p_l2294_fa6268923a_131)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_133 = local_t2p_l2294_fa6268923a_131
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = "get"
                                value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_135,))
                                _stmt_stack[-1].append(value_136)
                                value_137 = _Cell(value_136)
                                _stmt_stack[-1].append(value_137)
                                value_138 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_134, value_137)
                                _stmt_stack[-1].append(value_138)
                                local_t2p_l2295_2ec9f2604d_138 = value_138
                                _roots.scopes[-1].append(local_t2p_l2295_2ec9f2604d_138)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_140 = local_t2p_l2294_fa6268923a_131
                                value_141 = _Cell(value_140)
                                _stmt_stack[-1].append(value_141)
                                value_142 = local_t2p_l2295_2ec9f2604d_138
                                value_143 = _Cell(value_142)
                                _stmt_stack[-1].append(value_143)
                                value_144 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_141, value_143)
                                _stmt_stack[-1].append(value_144)
                                local_t2p_l2296_d3d0ec5a00_144 = value_144
                                _roots.scopes[-1].append(local_t2p_l2296_d3d0ec5a00_144)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_146 = local_t2p_l2296_d3d0ec5a00_144
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = local_t2p_l2294_fa6268923a_131
                            value_149 = _Cell(value_148)
                            _stmt_stack[-1].append(value_149)
                            value_150 = local_t2p_l2295_2ec9f2604d_138
                            value_151 = _Cell(value_150)
                            _stmt_stack[-1].append(value_151)
                            with _roots.heap.scope_context:
                                try:
                                    value_152 = local_t2p_l2283_2dbf54724d_5.get()
                                    value_153 = _Cell(value_152)
                                    value_154 = _Vector([value_153], 1)
                                    local_t2p_l2297_0ef6dc4434_154 = _roots.bind(_Cell(value_154))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_156 = _roots.keep(local_t2p_l2297_0ef6dc4434_154)
                                value_157 = value_156
                            value_158 = _Cell(value_157)
                            _stmt_stack[-1].append(value_158)
                            value_159 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_147, value_149, value_151, value_158)
                            _stmt_stack[-1].append(value_159)
                            value_160 = value_159
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = local_t2p_l2284_7efd6eda57_6.get()
                        _stmt_stack[-1].append(value_162)
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_161, value_163)
                        value_165 = not (value_164)
                        value_166 = value_165
                        value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_166,))
                        _stmt_stack[-1].append(value_167)
                        value_105 = value_167
                    value_168 = _roots.keep(value_105)
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_169)
                if value_170:
                    _stmt_stack.append([])
                    try:
                        value_171 = local_t2p_l2279_cf686790b4_1.get()
                        _stmt_stack[-1].append(value_171)
                        value_172 = _Cell(value_171)
                        _stmt_stack[-1].append(value_172)
                        value_173 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = _Cell(value_173)
                        _stmt_stack[-1].append(value_174)
                        value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell(value_175)
                        _stmt_stack[-1].append(value_176)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_177 = local_t2p_l2285_cb2d10ff71_10
                                value_178 = _Cell(value_177)
                                _stmt_stack[-1].append(value_178)
                                value_179 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_178)
                                _stmt_stack[-1].append(value_179)
                                value_180 = _Cell(value_179)
                                _stmt_stack[-1].append(value_180)
                                value_181 = _roots.keep(_Vector([value_180], 1))
                                local_t2p_l2298_63e6832a76_181 = _roots.bind(_Cell(value_181))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_183 = _roots.keep(local_t2p_l2298_63e6832a76_181)
                            value_184 = value_183
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        value_186 = _Cell("prepareMapCopy")
                        _stmt_stack[-1].append(value_186)
                        value_187 = _Cell(True)
                        _stmt_stack[-1].append(value_187)
                        value_188 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_174, value_176, value_185, value_186, value_187)
                        _stmt_stack[-1].append(value_188)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_189 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:16767")
                        _stmt_stack[-1].append(value_189)
                        value_190 = _Cell("markChanged")
                        _stmt_stack[-1].append(value_190)
                        value_191 = _Cell(1.0)
                        _stmt_stack[-1].append(value_191)
                        value_192 = _Cell("")
                        _stmt_stack[-1].append(value_192)
                        value_193 = _Cell(True)
                        _stmt_stack[-1].append(value_193)
                        value_194 = _Cell(True)
                        _stmt_stack[-1].append(value_194)
                        def value_195():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_195()
                            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d), (state, ))
                        value_196 = _roots.keep(value_195())
                        value_197 = _Cell(value_196)
                        _stmt_stack[-1].append(value_197)
                        value_198 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_189, value_190, value_191, value_192, value_193, value_194, value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell(value_198)
                        _stmt_stack[-1].append(value_199)
                        value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_200)
                        value_201 = _Cell(value_200)
                        _stmt_stack[-1].append(value_201)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_202 = local_t2p_l2285_cb2d10ff71_10
                                value_203 = _Cell(value_202)
                                _stmt_stack[-1].append(value_203)
                                value_204 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_203)
                                _stmt_stack[-1].append(value_204)
                                value_205 = _Cell(value_204)
                                _stmt_stack[-1].append(value_205)
                                value_206 = _roots.keep(_Vector([value_205], 1))
                                local_t2p_l2299_4284c996c6_206 = _roots.bind(_Cell(value_206))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_208 = _roots.keep(local_t2p_l2299_4284c996c6_206)
                            value_209 = value_208
                        value_210 = _Cell(value_209)
                        _stmt_stack[-1].append(value_210)
                        value_211 = _Cell("markChanged")
                        _stmt_stack[-1].append(value_211)
                        value_212 = _Cell(True)
                        _stmt_stack[-1].append(value_212)
                        value_213 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_199, value_201, value_210, value_211, value_212)
                        _stmt_stack[-1].append(value_213)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_214 = local_t2p_l2285_cb2d10ff71_10
                                value_215 = _Cell(value_214)
                                _stmt_stack[-1].append(value_215)
                                value_216 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_215)
                                _stmt_stack[-1].append(value_216)
                                value_217 = _Cell(value_216)
                                _stmt_stack[-1].append(value_217)
                                value_218 = _Cell("assigned_")
                                _stmt_stack[-1].append(value_218)
                                value_219 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_217, value_218)
                                _stmt_stack[-1].append(value_219)
                                local_t2p_l2300_4d77deacbf_219 = value_219
                                _roots.scopes[-1].append(local_t2p_l2300_4d77deacbf_219)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_221 = local_t2p_l2300_4d77deacbf_219
                                value_222 = _Cell(value_221)
                                _stmt_stack[-1].append(value_222)
                                value_223 = "set"
                                value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_223,))
                                _stmt_stack[-1].append(value_224)
                                value_225 = _Cell(value_224)
                                _stmt_stack[-1].append(value_225)
                                value_226 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_222, value_225)
                                _stmt_stack[-1].append(value_226)
                                local_t2p_l2301_c96c311476_226 = value_226
                                _roots.scopes[-1].append(local_t2p_l2301_c96c311476_226)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_228 = local_t2p_l2300_4d77deacbf_219
                                value_229 = _Cell(value_228)
                                _stmt_stack[-1].append(value_229)
                                value_230 = local_t2p_l2301_c96c311476_226
                                value_231 = _Cell(value_230)
                                _stmt_stack[-1].append(value_231)
                                value_232 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_229, value_231)
                                _stmt_stack[-1].append(value_232)
                                local_t2p_l2302_1c26a75962_232 = value_232
                                _roots.scopes[-1].append(local_t2p_l2302_1c26a75962_232)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_234 = local_t2p_l2302_1c26a75962_232
                            value_235 = _Cell(value_234)
                            _stmt_stack[-1].append(value_235)
                            value_236 = local_t2p_l2300_4d77deacbf_219
                            value_237 = _Cell(value_236)
                            _stmt_stack[-1].append(value_237)
                            value_238 = local_t2p_l2301_c96c311476_226
                            value_239 = _Cell(value_238)
                            _stmt_stack[-1].append(value_239)
                            with _roots.heap.scope_context:
                                try:
                                    value_240 = local_t2p_l2283_2dbf54724d_5.get()
                                    value_241 = _Cell(value_240)
                                    value_242 = True
                                    value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_242,))
                                    value_244 = _Cell(value_243)
                                    value_245 = _Vector([value_241, value_244], 2)
                                    local_t2p_l2303_3138060387_245 = _roots.bind(_Cell(value_245))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_247 = _roots.keep(local_t2p_l2303_3138060387_245)
                                value_248 = value_247
                            value_249 = _Cell(value_248)
                            _stmt_stack[-1].append(value_249)
                            value_250 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_235, value_237, value_239, value_249)
                            _stmt_stack[-1].append(value_250)
                            value_251 = value_250
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_252 = local_t2p_l2285_cb2d10ff71_10
                                value_253 = _Cell(value_252)
                                _stmt_stack[-1].append(value_253)
                                value_254 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_253)
                                _stmt_stack[-1].append(value_254)
                                value_255 = _Cell(value_254)
                                _stmt_stack[-1].append(value_255)
                                value_256 = _Cell("copy_")
                                _stmt_stack[-1].append(value_256)
                                value_257 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_255, value_256)
                                _stmt_stack[-1].append(value_257)
                                local_t2p_l2304_d2981250c3_257 = value_257
                                _roots.scopes[-1].append(local_t2p_l2304_d2981250c3_257)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_259 = local_t2p_l2304_d2981250c3_257
                                value_260 = _Cell(value_259)
                                _stmt_stack[-1].append(value_260)
                                value_261 = "set"
                                value_262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_261,))
                                _stmt_stack[-1].append(value_262)
                                value_263 = _Cell(value_262)
                                _stmt_stack[-1].append(value_263)
                                value_264 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_260, value_263)
                                _stmt_stack[-1].append(value_264)
                                local_t2p_l2305_2b7feb29ae_264 = value_264
                                _roots.scopes[-1].append(local_t2p_l2305_2b7feb29ae_264)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_266 = local_t2p_l2304_d2981250c3_257
                                value_267 = _Cell(value_266)
                                _stmt_stack[-1].append(value_267)
                                value_268 = local_t2p_l2305_2b7feb29ae_264
                                value_269 = _Cell(value_268)
                                _stmt_stack[-1].append(value_269)
                                value_270 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_267, value_269)
                                _stmt_stack[-1].append(value_270)
                                local_t2p_l2306_b959f12cc5_270 = value_270
                                _roots.scopes[-1].append(local_t2p_l2306_b959f12cc5_270)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_272 = local_t2p_l2306_b959f12cc5_270
                            value_273 = _Cell(value_272)
                            _stmt_stack[-1].append(value_273)
                            value_274 = local_t2p_l2304_d2981250c3_257
                            value_275 = _Cell(value_274)
                            _stmt_stack[-1].append(value_275)
                            value_276 = local_t2p_l2305_2b7feb29ae_264
                            value_277 = _Cell(value_276)
                            _stmt_stack[-1].append(value_277)
                            with _roots.heap.scope_context:
                                try:
                                    value_278 = local_t2p_l2283_2dbf54724d_5.get()
                                    value_279 = _Cell(value_278)
                                    value_280 = local_t2p_l2284_7efd6eda57_6.get()
                                    value_281 = _Cell(value_280)
                                    value_282 = _Vector([value_279, value_281], 2)
                                    local_t2p_l2307_84702502d9_282 = _roots.bind(_Cell(value_282))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_284 = _roots.keep(local_t2p_l2307_84702502d9_282)
                                value_285 = value_284
                            value_286 = _Cell(value_285)
                            _stmt_stack[-1].append(value_286)
                            value_287 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_273, value_275, value_277, value_286)
                            _stmt_stack[-1].append(value_287)
                            value_288 = value_287
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_289 = local_t2p_l2285_cb2d10ff71_10
                                value_290 = _Cell(value_289)
                                _stmt_stack[-1].append(value_290)
                                value_291 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_290)
                                _stmt_stack[-1].append(value_291)
                                value_292 = _Cell(value_291)
                                _stmt_stack[-1].append(value_292)
                                value_293 = _Cell("assigned_")
                                _stmt_stack[-1].append(value_293)
                                value_294 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_292, value_293)
                                _stmt_stack[-1].append(value_294)
                                local_t2p_l2308_5d6e7580c6_294 = value_294
                                _roots.scopes[-1].append(local_t2p_l2308_5d6e7580c6_294)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_296 = local_t2p_l2308_5d6e7580c6_294
                                value_297 = _Cell(value_296)
                                _stmt_stack[-1].append(value_297)
                                value_298 = "set"
                                value_299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_298,))
                                _stmt_stack[-1].append(value_299)
                                value_300 = _Cell(value_299)
                                _stmt_stack[-1].append(value_300)
                                value_301 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_297, value_300)
                                _stmt_stack[-1].append(value_301)
                                local_t2p_l2309_38f76ef0db_301 = value_301
                                _roots.scopes[-1].append(local_t2p_l2309_38f76ef0db_301)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_303 = local_t2p_l2308_5d6e7580c6_294
                                value_304 = _Cell(value_303)
                                _stmt_stack[-1].append(value_304)
                                value_305 = local_t2p_l2309_38f76ef0db_301
                                value_306 = _Cell(value_305)
                                _stmt_stack[-1].append(value_306)
                                value_307 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_304, value_306)
                                _stmt_stack[-1].append(value_307)
                                local_t2p_l2310_c8dde78b63_307 = value_307
                                _roots.scopes[-1].append(local_t2p_l2310_c8dde78b63_307)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_309 = local_t2p_l2310_c8dde78b63_307
                            value_310 = _Cell(value_309)
                            _stmt_stack[-1].append(value_310)
                            value_311 = local_t2p_l2308_5d6e7580c6_294
                            value_312 = _Cell(value_311)
                            _stmt_stack[-1].append(value_312)
                            value_313 = local_t2p_l2309_38f76ef0db_301
                            value_314 = _Cell(value_313)
                            _stmt_stack[-1].append(value_314)
                            with _roots.heap.scope_context:
                                try:
                                    value_315 = local_t2p_l2283_2dbf54724d_5.get()
                                    value_316 = _Cell(value_315)
                                    value_317 = True
                                    value_318 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_317,))
                                    value_319 = _Cell(value_318)
                                    value_320 = _Vector([value_316, value_319], 2)
                                    local_t2p_l2311_e24e86dba7_320 = _roots.bind(_Cell(value_320))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_322 = _roots.keep(local_t2p_l2311_e24e86dba7_320)
                                value_323 = value_322
                            value_324 = _Cell(value_323)
                            _stmt_stack[-1].append(value_324)
                            value_325 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_310, value_312, value_314, value_324)
                            _stmt_stack[-1].append(value_325)
                            value_326 = value_325
                    except (_Return, _Thrown) as _stmt_error:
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
                value_327 = local_t2p_l2281_1e151c0f9a_3.get()
                _roots.operands[0].append(value_327)
                return value_327
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_328)
                return value_328
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_21c7e53ec1 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_21c7e53ec1(state, local_t2p_l2318_98d28950ba_0, local_t2p_l2319_1924a1e5c4_1, local_t2p_l2320_6cf7db83e5_2, local_t2p_l2321_3677a5889c_3, local_t2p_l2322_7ee6a8643f_4, local_t2p_l2323_73a0d0e405_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_21c7e53ec1"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_21c7e53ec1, unit_014911dcc996, unit_232313f05355, unit_76991e6ba1af, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_21c7e53ec1:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_21c7e53ec1 = True
    with state._heap.frame(state, (local_t2p_l2318_98d28950ba_0, local_t2p_l2319_1924a1e5c4_1, local_t2p_l2320_6cf7db83e5_2, local_t2p_l2321_3677a5889c_3, local_t2p_l2322_7ee6a8643f_4, local_t2p_l2323_73a0d0e405_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("state")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l2324_3ca9a449fc_9 = value_9
                _roots.scopes[-1].append(local_t2p_l2324_3ca9a449fc_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_11 = local_t2p_l2321_3677a5889c_3.get()
                        local_t2p_l2325_789cbcde28_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l2325_789cbcde28_11)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l2325_789cbcde28_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "has"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l2326_9b686c294e_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l2326_9b686c294e_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l2325_789cbcde28_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l2326_9b686c294e_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l2327_98267f3242_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l2327_98267f3242_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l2327_98267f3242_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l2325_789cbcde28_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l2326_9b686c294e_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = local_t2p_l2323_73a0d0e405_5.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_33], 1)
                            local_t2p_l2328_da0195a850_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l2328_da0195a850_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_41)
                value_43 = not (value_42)
                value_44 = value_43
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_44,))
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_46)
                if value_47:
                    try:
                        value_48 = False
                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_48,))
                        _roots.operands[0].append(value_49)
                        return value_49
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
                value_50 = local_t2p_l2324_3ca9a449fc_9
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l2321_3677a5889c_3.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell("DRAFT_STATE")
                _stmt_stack[-1].append(value_56)
                value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_55, value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_53, value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_51, value_60)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = local_t2p_l2320_6cf7db83e5_2.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_68 = local_t2p_l2324_3ca9a449fc_9
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = _roots.keep(_Vector([value_71], 1))
                        local_t2p_l2329_8e6d2ee034_72 = _roots.bind(_Cell(value_72))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_74 = _roots.keep(local_t2p_l2329_8e6d2ee034_72)
                    value_75 = value_74
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell("assertUnrevoked")
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(True)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_65, value_67, value_76, value_77, value_78)
                _stmt_stack[-1].append(value_79)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_80 = local_t2p_l2319_1924a1e5c4_1.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_86 = local_t2p_l2324_3ca9a449fc_9
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = _roots.keep(_Vector([value_89], 1))
                        local_t2p_l2330_255b5c6196_90 = _roots.bind(_Cell(value_90))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_92 = _roots.keep(local_t2p_l2330_255b5c6196_90)
                    value_93 = value_92
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell("prepareMapCopy")
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(True)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_83, value_85, value_94, value_95, value_96)
                _stmt_stack[-1].append(value_97)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_98 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:16767")
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell("markChanged")
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(1.0)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell("")
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(True)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(True)
                _stmt_stack[-1].append(value_103)
                def value_104():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_104()
                    return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d), (state, ))
                value_105 = _roots.keep(value_104())
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_98, value_99, value_100, value_101, value_102, value_103, value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_111 = local_t2p_l2324_3ca9a449fc_9
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = _roots.keep(_Vector([value_114], 1))
                        local_t2p_l2331_76127f7e43_115 = _roots.bind(_Cell(value_115))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_117 = _roots.keep(local_t2p_l2331_76127f7e43_115)
                    value_118 = value_117
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell("markChanged")
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(True)
                _stmt_stack[-1].append(value_121)
                value_122 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_108, value_110, value_119, value_120, value_121)
                _stmt_stack[-1].append(value_122)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_123 = local_t2p_l2324_3ca9a449fc_9
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell("base_")
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_126, value_127)
                        _stmt_stack[-1].append(value_128)
                        local_t2p_l2332_e339670bfa_128 = value_128
                        _roots.scopes[-1].append(local_t2p_l2332_e339670bfa_128)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_130 = local_t2p_l2332_e339670bfa_128
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = "has"
                        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_131, value_134)
                        _stmt_stack[-1].append(value_135)
                        local_t2p_l2333_92c1e304d8_135 = value_135
                        _roots.scopes[-1].append(local_t2p_l2333_92c1e304d8_135)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_137 = local_t2p_l2332_e339670bfa_128
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = local_t2p_l2333_92c1e304d8_135
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_138, value_140)
                        _stmt_stack[-1].append(value_141)
                        local_t2p_l2334_7c5c646add_141 = value_141
                        _roots.scopes[-1].append(local_t2p_l2334_7c5c646add_141)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_143 = local_t2p_l2334_7c5c646add_141
                    value_144 = _Cell(value_143)
                    _stmt_stack[-1].append(value_144)
                    value_145 = local_t2p_l2332_e339670bfa_128
                    value_146 = _Cell(value_145)
                    _stmt_stack[-1].append(value_146)
                    value_147 = local_t2p_l2333_92c1e304d8_135
                    value_148 = _Cell(value_147)
                    _stmt_stack[-1].append(value_148)
                    with _roots.heap.scope_context:
                        try:
                            value_149 = local_t2p_l2323_73a0d0e405_5.get()
                            value_150 = _Cell(value_149)
                            value_151 = _Vector([value_150], 1)
                            local_t2p_l2335_208d976d6f_151 = _roots.bind(_Cell(value_151))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_153 = _roots.keep(local_t2p_l2335_208d976d6f_151)
                        value_154 = value_153
                    value_155 = _Cell(value_154)
                    _stmt_stack[-1].append(value_155)
                    value_156 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_144, value_146, value_148, value_155)
                    _stmt_stack[-1].append(value_156)
                    value_157 = value_156
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_158)
                if value_159:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_160 = local_t2p_l2324_3ca9a449fc_9
                                value_161 = _Cell(value_160)
                                _stmt_stack[-1].append(value_161)
                                value_162 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_161)
                                _stmt_stack[-1].append(value_162)
                                value_163 = _Cell(value_162)
                                _stmt_stack[-1].append(value_163)
                                value_164 = _Cell("assigned_")
                                _stmt_stack[-1].append(value_164)
                                value_165 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_163, value_164)
                                _stmt_stack[-1].append(value_165)
                                local_t2p_l2336_749f3353a0_165 = value_165
                                _roots.scopes[-1].append(local_t2p_l2336_749f3353a0_165)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_167 = local_t2p_l2336_749f3353a0_165
                                value_168 = _Cell(value_167)
                                _stmt_stack[-1].append(value_168)
                                value_169 = "set"
                                value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_169,))
                                _stmt_stack[-1].append(value_170)
                                value_171 = _Cell(value_170)
                                _stmt_stack[-1].append(value_171)
                                value_172 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_168, value_171)
                                _stmt_stack[-1].append(value_172)
                                local_t2p_l2337_9ad04fbb3f_172 = value_172
                                _roots.scopes[-1].append(local_t2p_l2337_9ad04fbb3f_172)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_174 = local_t2p_l2336_749f3353a0_165
                                value_175 = _Cell(value_174)
                                _stmt_stack[-1].append(value_175)
                                value_176 = local_t2p_l2337_9ad04fbb3f_172
                                value_177 = _Cell(value_176)
                                _stmt_stack[-1].append(value_177)
                                value_178 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_175, value_177)
                                _stmt_stack[-1].append(value_178)
                                local_t2p_l2338_8fc45c7d22_178 = value_178
                                _roots.scopes[-1].append(local_t2p_l2338_8fc45c7d22_178)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_180 = local_t2p_l2338_8fc45c7d22_178
                            value_181 = _Cell(value_180)
                            _stmt_stack[-1].append(value_181)
                            value_182 = local_t2p_l2336_749f3353a0_165
                            value_183 = _Cell(value_182)
                            _stmt_stack[-1].append(value_183)
                            value_184 = local_t2p_l2337_9ad04fbb3f_172
                            value_185 = _Cell(value_184)
                            _stmt_stack[-1].append(value_185)
                            with _roots.heap.scope_context:
                                try:
                                    value_186 = local_t2p_l2323_73a0d0e405_5.get()
                                    value_187 = _Cell(value_186)
                                    value_188 = False
                                    value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_188,))
                                    value_190 = _Cell(value_189)
                                    value_191 = _Vector([value_187, value_190], 2)
                                    local_t2p_l2339_171167be62_191 = _roots.bind(_Cell(value_191))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_193 = _roots.keep(local_t2p_l2339_171167be62_191)
                                value_194 = value_193
                            value_195 = _Cell(value_194)
                            _stmt_stack[-1].append(value_195)
                            value_196 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_181, value_183, value_185, value_195)
                            _stmt_stack[-1].append(value_196)
                            value_197 = value_196
                    except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_198 = local_t2p_l2324_3ca9a449fc_9
                                value_199 = _Cell(value_198)
                                _stmt_stack[-1].append(value_199)
                                value_200 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_199)
                                _stmt_stack[-1].append(value_200)
                                value_201 = _Cell(value_200)
                                _stmt_stack[-1].append(value_201)
                                value_202 = _Cell("assigned_")
                                _stmt_stack[-1].append(value_202)
                                value_203 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_201, value_202)
                                _stmt_stack[-1].append(value_203)
                                local_t2p_l2340_8fa05b7b78_203 = value_203
                                _roots.scopes[-1].append(local_t2p_l2340_8fa05b7b78_203)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_205 = local_t2p_l2340_8fa05b7b78_203
                                value_206 = _Cell(value_205)
                                _stmt_stack[-1].append(value_206)
                                value_207 = "delete"
                                value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_207,))
                                _stmt_stack[-1].append(value_208)
                                value_209 = _Cell(value_208)
                                _stmt_stack[-1].append(value_209)
                                value_210 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_206, value_209)
                                _stmt_stack[-1].append(value_210)
                                local_t2p_l2341_083491e715_210 = value_210
                                _roots.scopes[-1].append(local_t2p_l2341_083491e715_210)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_212 = local_t2p_l2340_8fa05b7b78_203
                                value_213 = _Cell(value_212)
                                _stmt_stack[-1].append(value_213)
                                value_214 = local_t2p_l2341_083491e715_210
                                value_215 = _Cell(value_214)
                                _stmt_stack[-1].append(value_215)
                                value_216 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_213, value_215)
                                _stmt_stack[-1].append(value_216)
                                local_t2p_l2342_2f737e7ace_216 = value_216
                                _roots.scopes[-1].append(local_t2p_l2342_2f737e7ace_216)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_218 = local_t2p_l2342_2f737e7ace_216
                            value_219 = _Cell(value_218)
                            _stmt_stack[-1].append(value_219)
                            value_220 = local_t2p_l2340_8fa05b7b78_203
                            value_221 = _Cell(value_220)
                            _stmt_stack[-1].append(value_221)
                            value_222 = local_t2p_l2341_083491e715_210
                            value_223 = _Cell(value_222)
                            _stmt_stack[-1].append(value_223)
                            with _roots.heap.scope_context:
                                try:
                                    value_224 = local_t2p_l2323_73a0d0e405_5.get()
                                    value_225 = _Cell(value_224)
                                    value_226 = _Vector([value_225], 1)
                                    local_t2p_l2343_dd5209a7e6_226 = _roots.bind(_Cell(value_226))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_228 = _roots.keep(local_t2p_l2343_dd5209a7e6_226)
                                value_229 = value_228
                            value_230 = _Cell(value_229)
                            _stmt_stack[-1].append(value_230)
                            value_231 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_219, value_221, value_223, value_230)
                            _stmt_stack[-1].append(value_231)
                            value_232 = value_231
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_233 = local_t2p_l2324_3ca9a449fc_9
                        value_234 = _Cell(value_233)
                        _stmt_stack[-1].append(value_234)
                        value_235 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_234)
                        _stmt_stack[-1].append(value_235)
                        value_236 = _Cell(value_235)
                        _stmt_stack[-1].append(value_236)
                        value_237 = _Cell("copy_")
                        _stmt_stack[-1].append(value_237)
                        value_238 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_236, value_237)
                        _stmt_stack[-1].append(value_238)
                        local_t2p_l2344_70d877a1d5_238 = value_238
                        _roots.scopes[-1].append(local_t2p_l2344_70d877a1d5_238)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_240 = local_t2p_l2344_70d877a1d5_238
                        value_241 = _Cell(value_240)
                        _stmt_stack[-1].append(value_241)
                        value_242 = "delete"
                        value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_242,))
                        _stmt_stack[-1].append(value_243)
                        value_244 = _Cell(value_243)
                        _stmt_stack[-1].append(value_244)
                        value_245 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_241, value_244)
                        _stmt_stack[-1].append(value_245)
                        local_t2p_l2345_cd29fafb41_245 = value_245
                        _roots.scopes[-1].append(local_t2p_l2345_cd29fafb41_245)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_247 = local_t2p_l2344_70d877a1d5_238
                        value_248 = _Cell(value_247)
                        _stmt_stack[-1].append(value_248)
                        value_249 = local_t2p_l2345_cd29fafb41_245
                        value_250 = _Cell(value_249)
                        _stmt_stack[-1].append(value_250)
                        value_251 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_248, value_250)
                        _stmt_stack[-1].append(value_251)
                        local_t2p_l2346_a1a331084c_251 = value_251
                        _roots.scopes[-1].append(local_t2p_l2346_a1a331084c_251)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_253 = local_t2p_l2346_a1a331084c_251
                    value_254 = _Cell(value_253)
                    _stmt_stack[-1].append(value_254)
                    value_255 = local_t2p_l2344_70d877a1d5_238
                    value_256 = _Cell(value_255)
                    _stmt_stack[-1].append(value_256)
                    value_257 = local_t2p_l2345_cd29fafb41_245
                    value_258 = _Cell(value_257)
                    _stmt_stack[-1].append(value_258)
                    with _roots.heap.scope_context:
                        try:
                            value_259 = local_t2p_l2323_73a0d0e405_5.get()
                            value_260 = _Cell(value_259)
                            value_261 = _Vector([value_260], 1)
                            local_t2p_l2347_7bbaf5969e_261 = _roots.bind(_Cell(value_261))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_263 = _roots.keep(local_t2p_l2347_7bbaf5969e_261)
                        value_264 = value_263
                    value_265 = _Cell(value_264)
                    _stmt_stack[-1].append(value_265)
                    value_266 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_254, value_256, value_258, value_265)
                    _stmt_stack[-1].append(value_266)
                    value_267 = value_266
            except (_Return, _Thrown) as _stmt_error:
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
                value_268 = True
                value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_268,))
                _roots.operands[0].append(value_269)
                return value_269
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_270 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_270)
                return value_270
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_12ae4e4259 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_12ae4e4259(state, local_t2p_l2817_95189fc10e_0, local_t2p_l2818_1ece93c328_1, local_t2p_l2819_d2f4277c5f_2, local_t2p_l2820_10ff7550bc_3, local_t2p_l2821_4a8e970189_4, local_t2p_l2822_87e959a3f5_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_12ae4e4259"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_12ae4e4259, unit_f240a93cc29d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_12ae4e4259:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_12ae4e4259 = True
    with state._heap.frame(state, (local_t2p_l2817_95189fc10e_0, local_t2p_l2818_1ece93c328_1, local_t2p_l2819_d2f4277c5f_2, local_t2p_l2820_10ff7550bc_3, local_t2p_l2821_4a8e970189_4, local_t2p_l2822_87e959a3f5_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2817_95189fc10e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2818_1ece93c328_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2819_d2f4277c5f_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2821_4a8e970189_4.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2820_10ff7550bc_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_726f3c6b68(state, value_8, value_10, value_12, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_fd28155abf = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_fd28155abf(state, local_t2p_l2832_bc805943a5_0, local_t2p_l2833_48273588a6_1, local_t2p_l2834_9e271826bf_2, local_t2p_l2835_b54cb63013_3, local_t2p_l2836_8b350e58bf_4, local_t2p_l2837_08f82a80b7_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_fd28155abf"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_fd28155abf, unit_36bf0d881db7
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_fd28155abf:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_fd28155abf = True
    with state._heap.frame(state, (local_t2p_l2832_bc805943a5_0, local_t2p_l2833_48273588a6_1, local_t2p_l2834_9e271826bf_2, local_t2p_l2835_b54cb63013_3, local_t2p_l2836_8b350e58bf_4, local_t2p_l2837_08f82a80b7_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2832_bc805943a5_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2833_48273588a6_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2834_9e271826bf_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2836_8b350e58bf_4.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2835_b54cb63013_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_a453a23934(state, value_8, value_10, value_12, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1d21a06ba6 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_1d21a06ba6(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_1d21a06ba6"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1d21a06ba6, unit_014911dcc996
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1d21a06ba6:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1d21a06ba6 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_77ff974cddf37ce0f2_325694c031.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_500a398755 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_500a398755(state, local_t2p_l2898_8ce9f2b924_0, local_t2p_l2899_da4f491e27_1, local_t2p_l2900_6ede755032_2, local_t2p_l2901_d47f5c823d_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_500a398755"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_500a398755, unit_c5fed1039dd5, unit_de913ad79b15
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_500a398755:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_500a398755 = True
    with state._heap.frame(state, (local_t2p_l2898_8ce9f2b924_0, local_t2p_l2899_da4f491e27_1, local_t2p_l2900_6ede755032_2, local_t2p_l2901_d47f5c823d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2899_da4f491e27_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2901_d47f5c823d_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2898_8ce9f2b924_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2901_d47f5c823d_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_395ee14df7(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e52c62c386 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_e52c62c386(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_e52c62c386"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e52c62c386, unit_014911dcc996
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e52c62c386:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e52c62c386 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_77ff974cddf37ce0f2_c8d09766e0.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3a09e55de4 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_3a09e55de4(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_3a09e55de4"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3a09e55de4, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3a09e55de4:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3a09e55de4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("errors")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, value_1)
                _stmt_stack[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9546bc745f = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_9546bc745f(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_9546bc745f"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9546bc745f, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9546bc745f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9546bc745f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("immer")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, value_1)
                _stmt_stack[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3fad0efda8 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_3fad0efda8(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_3fad0efda8"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3fad0efda8, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3fad0efda8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3fad0efda8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("applyPatches")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, value_1)
                _stmt_stack[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5e8d2914bf = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_5e8d2914bf(state) -> None:
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_5e8d2914bf"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5e8d2914bf, unit_de913ad79b15
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5e8d2914bf:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5e8d2914bf = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_b9e846101e(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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
