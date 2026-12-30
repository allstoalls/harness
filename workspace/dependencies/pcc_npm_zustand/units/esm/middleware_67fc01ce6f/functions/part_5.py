# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zustand._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zustand import _values as _storage
_linked_fn____npm_cache_packages_087394cbb9aede56c3_b66791301c = False
def fn____npm_cache_packages_087394cbb9aede56c3_b66791301c(state, local_t2p_l280_ccb2842d97_0, local_t2p_l281_864fd093f5_1, local_t2p_l282_eccd916f33_2, local_t2p_l283_a60f7df81f_3, local_t2p_l284_dfa7d30a39_4, local_t2p_l285_2425caa580_5, local_t2p_l286_8dc26dbca8_6):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_b66791301c"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_b66791301c, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_b66791301c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_b66791301c = True
    with state._heap.frame(state, (local_t2p_l280_ccb2842d97_0, local_t2p_l281_864fd093f5_1, local_t2p_l282_eccd916f33_2, local_t2p_l283_a60f7df81f_3, local_t2p_l284_dfa7d30a39_4, local_t2p_l285_2425caa580_5, local_t2p_l286_8dc26dbca8_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l281_864fd093f5_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = 0.0
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_12,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_14)
                    value_15 = value_14
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_11, value_16)
                value_18 = value_17
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_20)
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l282_eccd916f33_2.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        with _roots.heap.scope_context:
                            try:
                                value_28 = local_t2p_l286_8dc26dbca8_6.get()
                                value_29 = _Cell(value_28)
                                value_30 = _Vector([value_29], 1)
                                local_t2p_l287_01dde00aec_30 = _roots.bind(_Cell(value_30))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_32 = _roots.keep(local_t2p_l287_01dde00aec_30)
                            value_33 = value_32
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell("setStateFromDevtools")
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(True)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_25, value_27, value_34, value_35, value_36)
                        _stmt_stack[-1].append(value_37)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_38)
                        return value_38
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
                        value_39 = _Cell("JSON")
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(True)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_39, value_40)
                        _stmt_stack[-1].append(value_41)
                        local_t2p_l288_8122bdc4d3_41 = value_41
                        _roots.scopes[-1].append(local_t2p_l288_8122bdc4d3_41)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_43 = local_t2p_l288_8122bdc4d3_41
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = "stringify"
                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_44, value_47)
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l289_4cb4af9464_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l289_4cb4af9464_48)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l288_8122bdc4d3_41
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l289_4cb4af9464_48
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_51, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l290_3751000242_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l290_3751000242_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_56 = local_t2p_l290_3751000242_54
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = local_t2p_l288_8122bdc4d3_41
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = local_t2p_l289_4cb4af9464_48
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_62 = local_t2p_l280_ccb2842d97_0.get()
                                    local_t2p_l291_5809a249c8_62 = value_62
                                    _roots.scopes[-1].append(local_t2p_l291_5809a249c8_62)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_64 = local_t2p_l291_5809a249c8_62
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = "getState"
                                    value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_65, value_68)
                                    _stmt_stack[-1].append(value_69)
                                    local_t2p_l292_88a9b18506_69 = value_69
                                    _roots.scopes[-1].append(local_t2p_l292_88a9b18506_69)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_71 = local_t2p_l291_5809a249c8_62
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = local_t2p_l292_88a9b18506_69
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_72, value_74)
                                    _stmt_stack[-1].append(value_75)
                                    local_t2p_l293_f687b2b006_75 = value_75
                                    _roots.scopes[-1].append(local_t2p_l293_f687b2b006_75)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_77 = local_t2p_l293_f687b2b006_75
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = local_t2p_l291_5809a249c8_62
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = local_t2p_l292_88a9b18506_69
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                with _roots.heap.scope_context:
                                    try:
                                        value_83 = _Vector([], 0)
                                        local_t2p_l294_45012bf809_83 = _roots.bind(_Cell(value_83))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_85 = _roots.keep(local_t2p_l294_45012bf809_83)
                                    value_86 = value_85
                                value_87 = _Cell(value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_78, value_80, value_82, value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = value_88
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _roots.keep(_Vector([value_90], 1))
                            local_t2p_l295_2000fa4f39_91 = _roots.bind(_Cell(value_91))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_93 = _roots.keep(local_t2p_l295_2000fa4f39_91)
                        value_94 = value_93
                    value_95 = _Cell(value_94)
                    _stmt_stack[-1].append(value_95)
                    value_96 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_57, value_59, value_61, value_95)
                    _stmt_stack[-1].append(value_96)
                    value_97 = value_96
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_99 = _Cell("JSON")
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(True)
                        _stmt_stack[-1].append(value_100)
                        value_101 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_99, value_100)
                        _stmt_stack[-1].append(value_101)
                        local_t2p_l296_e9b6d1fa5b_101 = value_101
                        _roots.scopes[-1].append(local_t2p_l296_e9b6d1fa5b_101)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_103 = local_t2p_l296_e9b6d1fa5b_101
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = "stringify"
                        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_104, value_107)
                        _stmt_stack[-1].append(value_108)
                        local_t2p_l297_2848b409cc_108 = value_108
                        _roots.scopes[-1].append(local_t2p_l297_2848b409cc_108)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_110 = local_t2p_l296_e9b6d1fa5b_101
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l297_2848b409cc_108
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_111, value_113)
                        _stmt_stack[-1].append(value_114)
                        local_t2p_l298_485020c907_114 = value_114
                        _roots.scopes[-1].append(local_t2p_l298_485020c907_114)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_116 = local_t2p_l298_485020c907_114
                    value_117 = _Cell(value_116)
                    _stmt_stack[-1].append(value_117)
                    value_118 = local_t2p_l296_e9b6d1fa5b_101
                    value_119 = _Cell(value_118)
                    _stmt_stack[-1].append(value_119)
                    value_120 = local_t2p_l297_2848b409cc_108
                    value_121 = _Cell(value_120)
                    _stmt_stack[-1].append(value_121)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_122 = local_t2p_l286_8dc26dbca8_6.get()
                            _stmt_stack[-1].append(value_122)
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = local_t2p_l281_864fd093f5_1.get()
                            _stmt_stack[-1].append(value_124)
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_125)
                            _stmt_stack[-1].append(value_126)
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_123, value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = _roots.keep(_Vector([value_129], 1))
                            local_t2p_l299_75376850f1_130 = _roots.bind(_Cell(value_130))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_132 = _roots.keep(local_t2p_l299_75376850f1_130)
                        value_133 = value_132
                    value_134 = _Cell(value_133)
                    _stmt_stack[-1].append(value_134)
                    value_135 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_117, value_119, value_121, value_134)
                    _stmt_stack[-1].append(value_135)
                    value_136 = value_135
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_98, value_137)
                value_139 = not (value_138)
                value_140 = value_139
                value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_140,))
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_142)
                if value_143:
                    _stmt_stack.append([])
                    try:
                        value_144 = local_t2p_l282_eccd916f33_2.get()
                        _stmt_stack[-1].append(value_144)
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_150 = local_t2p_l286_8dc26dbca8_6.get()
                                _stmt_stack[-1].append(value_150)
                                value_151 = _Cell(value_150)
                                _stmt_stack[-1].append(value_151)
                                value_152 = local_t2p_l281_864fd093f5_1.get()
                                _stmt_stack[-1].append(value_152)
                                value_153 = _Cell(value_152)
                                _stmt_stack[-1].append(value_153)
                                value_154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_153)
                                _stmt_stack[-1].append(value_154)
                                value_155 = _Cell(value_154)
                                _stmt_stack[-1].append(value_155)
                                value_156 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_151, value_155)
                                _stmt_stack[-1].append(value_156)
                                value_157 = _Cell(value_156)
                                _stmt_stack[-1].append(value_157)
                                value_158 = _roots.keep(_Vector([value_157], 1))
                                local_t2p_l300_5837fcac6d_158 = _roots.bind(_Cell(value_158))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_160 = _roots.keep(local_t2p_l300_5837fcac6d_158)
                            value_161 = value_160
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = _Cell("setStateFromDevtools")
                        _stmt_stack[-1].append(value_163)
                        value_164 = _Cell(True)
                        _stmt_stack[-1].append(value_164)
                        value_165 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_147, value_149, value_162, value_163, value_164)
                        _stmt_stack[-1].append(value_165)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_166)
                return value_166
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_343b4361b5 = False
def fn____npm_cache_packages_087394cbb9aede56c3_343b4361b5(state, local_t2p_l332_2e8e5cea2c_0, local_t2p_l333_c4a0bbdee7_1, local_t2p_l334_b526001ead_2, local_t2p_l335_a902c26e78_3, local_t2p_l336_38fbb941ca_4, local_t2p_l337_e2a8cb9c5b_5, local_t2p_l338_73e917c1d2_6, local_t2p_l339_697156627f_7, local_t2p_l340_8671252379_8):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_343b4361b5"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_343b4361b5, unit_5e223c5a54fc, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_343b4361b5:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_c as unit_5e223c5a54fc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_343b4361b5 = True
    with state._heap.frame(state, (local_t2p_l332_2e8e5cea2c_0, local_t2p_l333_c4a0bbdee7_1, local_t2p_l334_b526001ead_2, local_t2p_l335_a902c26e78_3, local_t2p_l336_38fbb941ca_4, local_t2p_l337_e2a8cb9c5b_5, local_t2p_l338_73e917c1d2_6, local_t2p_l339_697156627f_7, local_t2p_l340_8671252379_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l332_2e8e5cea2c_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l333_c4a0bbdee7_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l334_b526001ead_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l335_a902c26e78_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l336_38fbb941ca_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l340_8671252379_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l337_e2a8cb9c5b_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l338_73e917c1d2_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l340_8671252379_8.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(0.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_5e223c5a54fc.fn____npm_cache_packages_087394cbb9aede56c3_fb9a63c89a(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_30)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_6b09ae9026 = False
def fn____npm_cache_packages_087394cbb9aede56c3_6b09ae9026(state, local_t2p_l703_80f3c30de0_0, local_t2p_l704_98633b8250_1, local_t2p_l705_e7f5534963_2, local_t2p_l706_09657225a7_3, local_t2p_l707_808941561b_4, local_t2p_l708_5e30f2c0b4_5):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_6b09ae9026"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_6b09ae9026, unit_b3812b289ee3, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_6b09ae9026:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_8 as unit_b3812b289ee3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_6b09ae9026 = True
    with state._heap.frame(state, (local_t2p_l703_80f3c30de0_0, local_t2p_l704_98633b8250_1, local_t2p_l705_e7f5534963_2, local_t2p_l706_09657225a7_3, local_t2p_l707_808941561b_4, local_t2p_l708_5e30f2c0b4_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l703_80f3c30de0_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l704_98633b8250_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l708_5e30f2c0b4_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l705_e7f5534963_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l706_09657225a7_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l708_5e30f2c0b4_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_b3812b289ee3.fn____npm_cache_packages_087394cbb9aede56c3_02df9bf473(state, value_8, value_10, value_12, value_14, value_16, value_21)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_cf47bb85fa = False
def fn____npm_cache_packages_087394cbb9aede56c3_cf47bb85fa(state, local_t2p_l775_706758f197_0, local_t2p_l776_8a3d472d54_1, local_t2p_l777_73013fae5a_2, local_t2p_l778_53aa33fb10_3, local_t2p_l779_c8c1da2317_4, local_t2p_l780_fbfd6948bc_5):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_cf47bb85fa"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_cf47bb85fa, unit_232313f05355, unit_cd8f1bf3f4c0, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_cf47bb85fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_cf47bb85fa = True
    with state._heap.frame(state, (local_t2p_l775_706758f197_0, local_t2p_l776_8a3d472d54_1, local_t2p_l777_73013fae5a_2, local_t2p_l778_53aa33fb10_3, local_t2p_l779_c8c1da2317_4, local_t2p_l780_fbfd6948bc_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = state.global____npm_cache_packages_087394cbb9aede56c3_b1a88d6664.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("toThenable")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    try:
                        value_14 = local_t2p_l780_fbfd6948bc_5.get()
                        value_15 = _Cell(value_14)
                        value_16 = _Vector([value_15], 1)
                        local_t2p_l781_c47e86511d_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l781_c47e86511d_16)
                    value_19 = value_18
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("toThenable")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(True)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_11, value_13, value_20, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                with _roots.heap.scope_context:
                    try:
                        value_27 = local_t2p_l775_706758f197_0.get()
                        value_28 = _Cell(value_27)
                        value_29 = _Vector([value_28], 1)
                        local_t2p_l782_9fb05ece17_29 = _roots.bind(_Cell(value_29))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = _roots.keep(local_t2p_l782_9fb05ece17_29)
                    value_32 = value_31
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("toThenable(...)")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(True)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_24, value_26, value_33, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                _roots.operands[0].append(value_36)
                return value_36
            except (_Return, _Thrown) as _stmt_error:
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
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_37)
                return value_37
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_9986e9c2e7 = False
def fn____npm_cache_packages_087394cbb9aede56c3_9986e9c2e7(state, local_t2p_l788_cc7389185a_0, local_t2p_l789_b9b5eeef75_1, local_t2p_l790_c854a6275b_2, local_t2p_l791_77a3dcc44d_3, local_t2p_l792_e80decd9ae_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_9986e9c2e7"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_9986e9c2e7, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5e1635a7b8e7, unit_958813c7e5b7, unit_963d89728c4c, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_9986e9c2e7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_6 as unit_5e1635a7b8e7
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_e as unit_958813c7e5b7
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_9 as unit_963d89728c4c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_9986e9c2e7 = True
    with state._heap.frame(state, (local_t2p_l788_cc7389185a_0, local_t2p_l789_b9b5eeef75_1, local_t2p_l790_c854a6275b_2, local_t2p_l791_77a3dcc44d_3, local_t2p_l792_e80decd9ae_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_8 = _Cell("result")
                                _stmt_stack[-1].append(value_8)
                                value_9 = _Cell(False)
                                _stmt_stack[-1].append(value_9)
                                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                                _stmt_stack[-1].append(value_10)
                                local_t2p_l793_344a959441_10 = value_10
                                _roots.scopes[-1].append(local_t2p_l793_344a959441_10)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_12 = local_t2p_l793_344a959441_10
                                value_13 = _Cell(value_12)
                                _stmt_stack[-1].append(value_13)
                                value_14 = local_t2p_l788_cc7389185a_0.get()
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                with _roots.heap.scope_context:
                                    try:
                                        value_18 = local_t2p_l792_e80decd9ae_4.get()
                                        value_19 = _Cell(value_18)
                                        value_20 = _Vector([value_19], 1)
                                        local_t2p_l794_27b0d47a26_20 = _roots.bind(_Cell(value_20))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_22 = _roots.keep(local_t2p_l794_27b0d47a26_20)
                                    value_23 = value_22
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell("fn")
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(True)
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_15, value_17, value_24, value_25, value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_28)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_30 = local_t2p_l793_344a959441_10
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell("Promise")
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(True)
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_34, value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_33, value_37)
                                value_39 = value_38
                                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_39,))
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_41)
                                if value_42:
                                    _stmt_stack.append([])
                                    try:
                                        value_43 = local_t2p_l793_344a959441_10
                                        value_44 = _Cell(value_43)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44)
                                        _stmt_stack[-1].append(value_45)
                                        raise _Return(value_45)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_46 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_46)
                                        local_t2p_l795_04ea3e215e_46 = value_46
                                        _roots.scopes[-1].append(local_t2p_l795_04ea3e215e_46)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_48 = local_t2p_l795_04ea3e215e_46
                                        value_49 = _Cell(value_48)
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = _Cell("then")
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = _Cell("then")
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = _Cell("")
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _Cell(False)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _Cell(True)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = local_t2p_l793_344a959441_10
                                        value_57 = _Cell(value_56)
                                        _stmt_stack[-1].append(value_57)
                                        def value_58(capture0):
                                            def invoke(argument1, argument2, argument3, argument4):
                                                return unit_963d89728c4c.fn____npm_cache_packages_087394cbb9aede56c3_ed2f07b776(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                            def clone():
                                                value_59 = capture0.get()
                                                value_60 = _Cell(value_59)
                                                return value_58(value_60)
                                            return _Function(unit_963d89728c4c.fn____npm_cache_packages_087394cbb9aede56c3_ed2f07b776, invoke, clone, state._function_code(unit_963d89728c4c.fn____npm_cache_packages_087394cbb9aede56c3_ed2f07b776), (state, capture0,))
                                        value_61 = _roots.keep(value_58(value_57))
                                        value_62 = _Cell(value_61)
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_51, value_52, value_53, value_54, value_55, value_62)
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = _Cell(value_63)
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_49, value_50, value_64)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_66 = local_t2p_l795_04ea3e215e_46
                                        value_67 = _Cell(value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = _Cell("catch")
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = _Cell("catch")
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = _Cell("")
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = _Cell(False)
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = _Cell(True)
                                        _stmt_stack[-1].append(value_73)
                                        def value_74():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_6990893641(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_74()
                                            return _Function(unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_6990893641, invoke, clone, state._function_code(unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_6990893641), (state, ))
                                        value_75 = _roots.keep(value_74())
                                        value_76 = _Cell(value_75)
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_69, value_70, value_71, value_72, value_73, value_76)
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = _Cell(value_77)
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_67, value_68, value_78)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_80 = local_t2p_l795_04ea3e215e_46
                                    value_81 = value_80
                                raise _Return(value_81)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except _Thrown as value_7:
                        if value_7.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l796_5bc983b448_81 = _roots.bind(_Cell(value_7.value))
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_83 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_83)
                                            local_t2p_l797_4bfa0013d6_83 = value_83
                                            _roots.scopes[-1].append(local_t2p_l797_4bfa0013d6_83)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_85 = local_t2p_l797_4bfa0013d6_83
                                            value_86 = _Cell(value_85)
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = _Cell("then")
                                            _stmt_stack[-1].append(value_87)
                                            value_88 = _Cell("then")
                                            _stmt_stack[-1].append(value_88)
                                            value_89 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_89)
                                            value_90 = _Cell("")
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = _Cell(False)
                                            _stmt_stack[-1].append(value_91)
                                            value_92 = _Cell(True)
                                            _stmt_stack[-1].append(value_92)
                                            def value_93():
                                                def invoke(argument0, argument1, argument2, argument3):
                                                    return unit_963d89728c4c.fn____npm_cache_packages_087394cbb9aede56c3_931eab996f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                def clone():
                                                    return value_93()
                                                return _Function(unit_963d89728c4c.fn____npm_cache_packages_087394cbb9aede56c3_931eab996f, invoke, clone, state._function_code(unit_963d89728c4c.fn____npm_cache_packages_087394cbb9aede56c3_931eab996f), (state, ))
                                            value_94 = _roots.keep(value_93())
                                            value_95 = _Cell(value_94)
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_88, value_89, value_90, value_91, value_92, value_95)
                                            _stmt_stack[-1].append(value_96)
                                            value_97 = _Cell(value_96)
                                            _stmt_stack[-1].append(value_97)
                                            value_98 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_86, value_87, value_97)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_99 = local_t2p_l797_4bfa0013d6_83
                                            value_100 = _Cell(value_99)
                                            _stmt_stack[-1].append(value_100)
                                            value_101 = _Cell("catch")
                                            _stmt_stack[-1].append(value_101)
                                            value_102 = _Cell("catch")
                                            _stmt_stack[-1].append(value_102)
                                            value_103 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_103)
                                            value_104 = _Cell("")
                                            _stmt_stack[-1].append(value_104)
                                            value_105 = _Cell(False)
                                            _stmt_stack[-1].append(value_105)
                                            value_106 = _Cell(True)
                                            _stmt_stack[-1].append(value_106)
                                            value_107 = local_t2p_l796_5bc983b448_81.get()
                                            _stmt_stack[-1].append(value_107)
                                            value_108 = _Cell(value_107)
                                            _stmt_stack[-1].append(value_108)
                                            def value_109(capture0):
                                                def invoke(argument1, argument2, argument3, argument4):
                                                    return unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_15ead0d67a(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                def clone():
                                                    value_110 = capture0.get()
                                                    value_111 = _storage._copy_e18b50ad06c684(value_110, True)
                                                    value_112 = _Cell(value_111)
                                                    return value_109(value_112)
                                                return _Function(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_15ead0d67a, invoke, clone, state._function_code(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_15ead0d67a), (state, capture0,))
                                            value_113 = _roots.keep(value_109(value_108))
                                            value_114 = _Cell(value_113)
                                            _stmt_stack[-1].append(value_114)
                                            value_115 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_102, value_103, value_104, value_105, value_106, value_114)
                                            _stmt_stack[-1].append(value_115)
                                            value_116 = _Cell(value_115)
                                            _stmt_stack[-1].append(value_116)
                                            value_117 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_100, value_101, value_116)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_118 = local_t2p_l797_4bfa0013d6_83
                                        value_119 = value_118
                                    raise _Return(value_119)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_7:
                    value_6 = value_7
                if not isinstance(value_6, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_6):
                            pass
                    except BaseException as value_7:
                        value_6 = value_7
                if value_6 is not None:
                    raise value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_120)
                raise _Return(value_120)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_f6db976e99 = False
def fn____npm_cache_packages_087394cbb9aede56c3_f6db976e99(state, local_t2p_l832_11000a4a39_0, local_t2p_l833_1647a4a6e9_1, local_t2p_l834_20f6b72b5c_2, local_t2p_l835_11a38ffe53_3):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_f6db976e99"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_f6db976e99, unit_b37e5fdd30c9, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_f6db976e99:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_f as unit_b37e5fdd30c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_f6db976e99 = True
    with state._heap.frame(state, (local_t2p_l832_11000a4a39_0, local_t2p_l833_1647a4a6e9_1, local_t2p_l834_20f6b72b5c_2, local_t2p_l835_11a38ffe53_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l835_11a38ffe53_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l832_11000a4a39_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l833_1647a4a6e9_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l835_11a38ffe53_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l835_11a38ffe53_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_e280258c59(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_571c360400 = False
def fn____npm_cache_packages_087394cbb9aede56c3_571c360400(state, local_t2p_l969_1e297a988f_0, local_t2p_l970_28eefd140d_1, local_t2p_l971_7d5ffef7e2_2, local_t2p_l972_aad8dd7193_3, local_t2p_l973_88efa1536a_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_571c360400"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_571c360400, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_571c360400:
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
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_571c360400 = True
    with state._heap.frame(state, (local_t2p_l969_1e297a988f_0, local_t2p_l970_28eefd140d_1, local_t2p_l971_7d5ffef7e2_2, local_t2p_l972_aad8dd7193_3, local_t2p_l973_88efa1536a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l973_88efa1536a_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_7)
                if value_8:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_9 = local_t2p_l973_88efa1536a_4.get()
                                _stmt_stack[-1].append(value_9)
                                value_10 = _Cell(value_9)
                                _stmt_stack[-1].append(value_10)
                                value_11 = _Cell("version")
                                _stmt_stack[-1].append(value_11)
                                value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_10, value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = _Cell(value_12)
                                _stmt_stack[-1].append(value_13)
                                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_13)
                                value_15 = value_14
                                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = "number"
                                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_17, value_20)
                                value_22 = value_21
                                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
                                _stmt_stack[-1].append(value_23)
                                local_t2p_l974_6c445a6902_23 = value_23
                                _roots.scopes[-1].append(local_t2p_l974_6c445a6902_23)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_25 = local_t2p_l974_6c445a6902_23
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_26)
                            if value_27:
                                value_29 = local_t2p_l973_88efa1536a_4.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell("version")
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_30, value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = local_t2p_l969_1e297a988f_0.get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell("version")
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_33, value_40)
                                value_42 = not (value_41)
                                value_43 = value_42
                                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
                                _stmt_stack[-1].append(value_44)
                                value_28 = value_44
                            else:
                                value_45 = local_t2p_l974_6c445a6902_23
                                value_28 = value_45
                            value_46 = _roots.keep(value_28)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_47)
                        if value_48:
                            with _roots.heap.statement_context:
                                value_49 = local_t2p_l969_1e297a988f_0.get()
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell("migrate")
                                _stmt_stack[-1].append(value_53)
                                value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_52, value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_55)
                                if value_56:
                                    with _roots.heap.statement_context:
                                        def value_57():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_58 = local_t2p_l969_1e297a988f_0.get()
                                                    _stmt_stack[-1].append(value_58)
                                                    value_59 = _Cell(value_58)
                                                    _stmt_stack[-1].append(value_59)
                                                    value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59)
                                                    _stmt_stack[-1].append(value_60)
                                                    local_t2p_l975_343ca477a0_60 = value_60
                                                    _roots.scopes[-1].append(local_t2p_l975_343ca477a0_60)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_62 = local_t2p_l975_343ca477a0_60
                                                    value_63 = _Cell(value_62)
                                                    _stmt_stack[-1].append(value_63)
                                                    value_64 = "migrate"
                                                    value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                                                    _stmt_stack[-1].append(value_65)
                                                    value_66 = _Cell(value_65)
                                                    _stmt_stack[-1].append(value_66)
                                                    value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_63, value_66)
                                                    _stmt_stack[-1].append(value_67)
                                                    local_t2p_l976_f1addb610b_67 = value_67
                                                    _roots.scopes[-1].append(local_t2p_l976_f1addb610b_67)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_69 = local_t2p_l975_343ca477a0_60
                                                    value_70 = _Cell(value_69)
                                                    _stmt_stack[-1].append(value_70)
                                                    value_71 = local_t2p_l976_f1addb610b_67
                                                    value_72 = _Cell(value_71)
                                                    _stmt_stack[-1].append(value_72)
                                                    value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_70, value_72)
                                                    _stmt_stack[-1].append(value_73)
                                                    local_t2p_l977_5ddcbbd744_73 = value_73
                                                    _roots.scopes[-1].append(local_t2p_l977_5ddcbbd744_73)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_75 = local_t2p_l977_5ddcbbd744_73
                                                value_76 = _Cell(value_75)
                                                _stmt_stack[-1].append(value_76)
                                                value_77 = local_t2p_l975_343ca477a0_60
                                                value_78 = _Cell(value_77)
                                                _stmt_stack[-1].append(value_78)
                                                value_79 = local_t2p_l976_f1addb610b_67
                                                value_80 = _Cell(value_79)
                                                _stmt_stack[-1].append(value_80)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_81 = local_t2p_l973_88efa1536a_4.get()
                                                        _stmt_stack[-1].append(value_81)
                                                        value_82 = _Cell(value_81)
                                                        _stmt_stack[-1].append(value_82)
                                                        value_83 = _Cell("state")
                                                        _stmt_stack[-1].append(value_83)
                                                        value_84 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_82, value_83)
                                                        _stmt_stack[-1].append(value_84)
                                                        value_85 = _Cell(value_84)
                                                        _stmt_stack[-1].append(value_85)
                                                        value_86 = local_t2p_l973_88efa1536a_4.get()
                                                        _stmt_stack[-1].append(value_86)
                                                        value_87 = _Cell(value_86)
                                                        _stmt_stack[-1].append(value_87)
                                                        value_88 = _Cell("version")
                                                        _stmt_stack[-1].append(value_88)
                                                        value_89 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_87, value_88)
                                                        _stmt_stack[-1].append(value_89)
                                                        value_90 = _Cell(value_89)
                                                        _stmt_stack[-1].append(value_90)
                                                        value_91 = _roots.keep(_Vector([value_85, value_90], 2))
                                                        local_t2p_l978_83591d0c96_91 = _roots.bind(_Cell(value_91))
                                                    value_93 = _roots.keep(local_t2p_l978_83591d0c96_91)
                                                    value_94 = value_93
                                                value_95 = _Cell(value_94)
                                                _stmt_stack[-1].append(value_95)
                                                value_96 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_76, value_78, value_80, value_95)
                                                _stmt_stack[-1].append(value_96)
                                                value_97 = value_96
                                            return value_97
                                        value_98 = _roots.keep(value_57())
                                        _roots.operands[0].append(value_98)
                                        return value_98
                                else:
                                    pass
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_99 = _Cell("console")
                                        _stmt_stack[-1].append(value_99)
                                        value_100 = _Cell(True)
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_99, value_100)
                                        _stmt_stack[-1].append(value_101)
                                        local_t2p_l979_34bd622c05_101 = value_101
                                        _roots.scopes[-1].append(local_t2p_l979_34bd622c05_101)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_103 = local_t2p_l979_34bd622c05_101
                                        value_104 = _Cell(value_103)
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = "error"
                                        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = _Cell(value_106)
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_104, value_107)
                                        _stmt_stack[-1].append(value_108)
                                        local_t2p_l980_a8ab78fe8b_108 = value_108
                                        _roots.scopes[-1].append(local_t2p_l980_a8ab78fe8b_108)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_110 = local_t2p_l979_34bd622c05_101
                                        value_111 = _Cell(value_110)
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = local_t2p_l980_a8ab78fe8b_108
                                        value_113 = _Cell(value_112)
                                        _stmt_stack[-1].append(value_113)
                                        value_114 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_111, value_113)
                                        _stmt_stack[-1].append(value_114)
                                        local_t2p_l981_fdcc19d9fb_114 = value_114
                                        _roots.scopes[-1].append(local_t2p_l981_fdcc19d9fb_114)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_116 = local_t2p_l981_fdcc19d9fb_114
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = local_t2p_l979_34bd622c05_101
                                    value_119 = _Cell(value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = local_t2p_l980_a8ab78fe8b_108
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_122 = "State loaded from storage couldn't be migrated since no migrate function was provided"
                                            value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_122,))
                                            value_124 = _Cell(value_123)
                                            value_125 = _Vector([value_124], 1)
                                            local_t2p_l982_9f3ce3e41f_125 = _roots.bind(_Cell(value_125))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_127 = _roots.keep(local_t2p_l982_9f3ce3e41f_125)
                                        value_128 = value_127
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_117, value_119, value_121, value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = value_130
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_132 = local_t2p_l973_88efa1536a_4.get()
                                _stmt_stack[-1].append(value_132)
                                value_133 = _Cell(value_132)
                                _stmt_stack[-1].append(value_133)
                                value_134 = _Cell("state")
                                _stmt_stack[-1].append(value_134)
                                value_135 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_133, value_134)
                                _stmt_stack[-1].append(value_135)
                                _roots.operands[0].append(value_135)
                                return value_135
                            except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_136)
                return value_136
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_83fc432630 = False
def fn____npm_cache_packages_087394cbb9aede56c3_83fc432630(state, local_t2p_l1502_4282b984c5_0, local_t2p_l1503_c15165fe78_1, local_t2p_l1504_5bcf5dec1c_2, local_t2p_l1505_d5ef840ef8_3, local_t2p_l1506_64be332e84_4, local_t2p_l1507_9728d5a870_5, local_t2p_l1508_b6b480bde9_6, local_t2p_l1509_b53483743d_7):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_83fc432630"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_83fc432630, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_5e1635a7b8e7, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_83fc432630:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_6 as unit_5e1635a7b8e7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_83fc432630 = True
    with state._heap.frame(state, (local_t2p_l1502_4282b984c5_0, local_t2p_l1503_c15165fe78_1, local_t2p_l1504_5bcf5dec1c_2, local_t2p_l1505_d5ef840ef8_3, local_t2p_l1506_64be332e84_4, local_t2p_l1507_9728d5a870_5, local_t2p_l1508_b6b480bde9_6, local_t2p_l1509_b53483743d_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1506_64be332e84_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_12, value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_18)
                if value_19:
                    with _roots.heap.scope_context:
                        try:
                            value_21 = 0.0
                            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_21,))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_23)
                        value_24 = value_23
                    value_20 = value_24
                else:
                    value_25 = local_t2p_l1506_64be332e84_4.get()
                    _stmt_stack[-1].append(value_25)
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l1505_d5ef840ef8_3.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            with _roots.heap.scope_context:
                                try:
                                    value_35 = 0.0
                                    value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_35,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_37)
                                value_38 = value_37
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _roots.keep(_Vector([value_34, value_39], 2))
                            local_t2p_l1510_6138a3bfe8_40 = _roots.bind(_Cell(value_40))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_42 = _roots.keep(local_t2p_l1510_6138a3bfe8_40)
                        value_43 = value_42
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = _Cell("postRehydrationCallback")
                    _stmt_stack[-1].append(value_45)
                    value_46 = _Cell(True)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_28, value_30, value_44, value_45, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_20 = value_47
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_48 = local_t2p_l1502_4282b984c5_0.get()
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            with _roots.heap.scope_context:
                                try:
                                    value_52 = _Vector([], 0)
                                    local_t2p_l1511_ccf4a2c3c8_52 = _roots.bind(_Cell(value_52))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_54 = _roots.keep(local_t2p_l1511_ccf4a2c3c8_52)
                                value_55 = value_54
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell("get")
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(True)
                            _stmt_stack[-1].append(value_58)
                            value_59 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_49, value_51, value_56, value_57, value_58)
                            _stmt_stack[-1].append(value_59)
                            local_t2p_l1512_9bdb08a4b7_59 = value_59
                            _roots.scopes[-1].append(local_t2p_l1512_9bdb08a4b7_59)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_61 = local_t2p_l1505_d5ef840ef8_3.get()
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = local_t2p_l1512_9bdb08a4b7_59
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_62, value_64)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_66 = local_t2p_l1512_9bdb08a4b7_59
                        value_67 = value_66
                    value_68 = _roots.keep(value_67)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    with _roots.heap.scope_context:
                        try:
                            value_69 = True
                            value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_69,))
                            local_t2p_l1513_dfad8940a9_70 = value_70
                            _roots.scopes[-1].append(local_t2p_l1513_dfad8940a9_70)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_72 = local_t2p_l1503_c15165fe78_1.get()
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = local_t2p_l1513_dfad8940a9_70
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_73, value_75)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_77 = local_t2p_l1513_dfad8940a9_70
                        value_78 = value_77
                    value_79 = _roots.keep(value_78)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_80 = local_t2p_l1504_5bcf5dec1c_2.get()
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_81)
                        _stmt_stack[-1].append(value_82)
                        local_t2p_l1514_fb6db232c5_82 = value_82
                        _roots.scopes[-1].append(local_t2p_l1514_fb6db232c5_82)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_84 = local_t2p_l1514_fb6db232c5_82
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = "forEach"
                        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_85, value_88)
                        _stmt_stack[-1].append(value_89)
                        local_t2p_l1515_03dadc0f6a_89 = value_89
                        _roots.scopes[-1].append(local_t2p_l1515_03dadc0f6a_89)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_91 = local_t2p_l1514_fb6db232c5_82
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = local_t2p_l1515_03dadc0f6a_89
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_92, value_94)
                        _stmt_stack[-1].append(value_95)
                        local_t2p_l1516_06f61a9aa2_95 = value_95
                        _roots.scopes[-1].append(local_t2p_l1516_06f61a9aa2_95)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_97 = local_t2p_l1516_06f61a9aa2_95
                    value_98 = _Cell(value_97)
                    _stmt_stack[-1].append(value_98)
                    value_99 = local_t2p_l1514_fb6db232c5_82
                    value_100 = _Cell(value_99)
                    _stmt_stack[-1].append(value_100)
                    value_101 = local_t2p_l1515_03dadc0f6a_89
                    value_102 = _Cell(value_101)
                    _stmt_stack[-1].append(value_102)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_103 = _Cell("")
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell(1.0)
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell("")
                            _stmt_stack[-1].append(value_105)
                            value_106 = _Cell(False)
                            _stmt_stack[-1].append(value_106)
                            value_107 = _Cell(True)
                            _stmt_stack[-1].append(value_107)
                            value_108 = local_t2p_l1505_d5ef840ef8_3.get()
                            _stmt_stack[-1].append(value_108)
                            value_109 = _Cell(value_108)
                            _stmt_stack[-1].append(value_109)
                            def value_110(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_4fe8696004(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_111 = capture0.get()
                                    value_112 = _Cell(value_111)
                                    return value_110(value_112)
                                return _Function(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_4fe8696004, invoke, clone, state._function_code(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_4fe8696004), (state, capture0,))
                            value_113 = _roots.keep(value_110(value_109))
                            value_114 = _Cell(value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_103, value_104, value_105, value_106, value_107, value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _roots.keep(_Vector([value_116], 1))
                            local_t2p_l1517_e1e7112b94_117 = _roots.bind(_Cell(value_117))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_119 = _roots.keep(local_t2p_l1517_e1e7112b94_117)
                        value_120 = value_119
                    value_121 = _Cell(value_120)
                    _stmt_stack[-1].append(value_121)
                    value_122 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_98, value_100, value_102, value_121)
                    _stmt_stack[-1].append(value_122)
                    value_123 = value_122
            except (_Return, _Thrown) as _stmt_error:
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
                value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_124)
                return value_124
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_cefad59809 = False
def fn____npm_cache_packages_087394cbb9aede56c3_cefad59809(state, local_t2p_l1533_4e7cc570f9_0, local_t2p_l1534_2f0126af09_1, local_t2p_l1535_5856fc5108_2, local_t2p_l1536_d8bb7059b9_3, local_t2p_l1537_806582c30e_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_cefad59809"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_cefad59809, unit_88a0b801dd28, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_cefad59809:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_7 as unit_88a0b801dd28
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_cefad59809 = True
    with state._heap.frame(state, (local_t2p_l1533_4e7cc570f9_0, local_t2p_l1534_2f0126af09_1, local_t2p_l1535_5856fc5108_2, local_t2p_l1536_d8bb7059b9_3, local_t2p_l1537_806582c30e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1533_4e7cc570f9_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1537_806582c30e_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1534_2f0126af09_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1535_5856fc5108_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1537_806582c30e_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_0aedc94989(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_c43a25cc38 = False
def fn____npm_cache_packages_087394cbb9aede56c3_c43a25cc38(state, local_t2p_l1642_fac0e2f49c_0, local_t2p_l1643_d4ad2a95d2_1, local_t2p_l1644_911c238d9f_2, local_t2p_l1645_351ce8d156_3):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_c43a25cc38"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_c43a25cc38, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_c43a25cc38:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_c43a25cc38 = True
    with state._heap.frame(state, (local_t2p_l1642_fac0e2f49c_0, local_t2p_l1643_d4ad2a95d2_1, local_t2p_l1644_911c238d9f_2, local_t2p_l1645_351ce8d156_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1642_fac0e2f49c_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    try:
                        value_11 = _Vector([], 0)
                        local_t2p_l1646_078e8ba391_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l1646_078e8ba391_11)
                    value_14 = value_13
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("hydrate")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_8, value_10, value_15, value_16, value_17)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_76b58f1ec5 = False
def fn____npm_cache_packages_087394cbb9aede56c3_76b58f1ec5(state, local_t2p_l1661_52dbb4c987_0, local_t2p_l1662_2eeae88397_1, local_t2p_l1663_6fcafa651f_2, local_t2p_l1664_c9faccc141_3, local_t2p_l1665_b144d6a97b_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_76b58f1ec5"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_76b58f1ec5, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_76b58f1ec5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_76b58f1ec5 = True
    with state._heap.frame(state, (local_t2p_l1661_52dbb4c987_0, local_t2p_l1662_2eeae88397_1, local_t2p_l1663_6fcafa651f_2, local_t2p_l1664_c9faccc141_3, local_t2p_l1665_b144d6a97b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1661_52dbb4c987_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l1666_30135c028e_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l1666_30135c028e_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l1666_30135c028e_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "delete"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l1667_c06ade3d60_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l1667_c06ade3d60_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l1666_30135c028e_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l1667_c06ade3d60_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l1668_37c393edcf_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l1668_37c393edcf_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l1668_37c393edcf_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l1666_30135c028e_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l1667_c06ade3d60_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        try:
                            value_29 = local_t2p_l1662_2eeae88397_1.get()
                            value_30 = _Cell(value_29)
                            value_31 = _Vector([value_30], 1)
                            local_t2p_l1669_9d7e7266e5_31 = _roots.bind(_Cell(value_31))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_33 = _roots.keep(local_t2p_l1669_9d7e7266e5_31)
                        value_34 = value_33
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = value_36
            except (_Return, _Thrown) as _stmt_error:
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
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_38)
                return value_38
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_1f147e9ad5 = False
def fn____npm_cache_packages_087394cbb9aede56c3_1f147e9ad5(state, local_t2p_l1676_cd24b91367_0, local_t2p_l1677_ab66f141b7_1, local_t2p_l1678_c6eacc41ab_2, local_t2p_l1679_46fe852cfd_3, local_t2p_l1680_abe991f14e_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_1f147e9ad5"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_1f147e9ad5, unit_4d89f1d7a209, unit_66cd12e18018, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_1f147e9ad5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_2 as unit_66cd12e18018
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_1f147e9ad5 = True
    with state._heap.frame(state, (local_t2p_l1676_cd24b91367_0, local_t2p_l1677_ab66f141b7_1, local_t2p_l1678_c6eacc41ab_2, local_t2p_l1679_46fe852cfd_3, local_t2p_l1680_abe991f14e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1676_cd24b91367_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l1681_d4ba3146b3_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l1681_d4ba3146b3_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l1681_d4ba3146b3_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "add"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l1682_9317f877b3_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l1682_9317f877b3_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l1681_d4ba3146b3_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l1682_9317f877b3_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l1683_417405a233_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l1683_417405a233_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l1683_417405a233_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l1681_d4ba3146b3_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l1682_9317f877b3_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        try:
                            value_29 = local_t2p_l1680_abe991f14e_4.get()
                            value_30 = _Cell(value_29)
                            value_31 = _Vector([value_30], 1)
                            local_t2p_l1684_164d789558_31 = _roots.bind(_Cell(value_31))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_33 = _roots.keep(local_t2p_l1684_164d789558_31)
                        value_34 = value_33
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = value_36
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = _Cell("")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(0.0)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("")
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(False)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(True)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l1676_cd24b91367_0.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l1680_abe991f14e_4.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                def value_47(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_27b5ec20bb(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_48 = capture0.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture1.get()
                        value_51 = _storage._copy_e18b50ad06c684(value_50, True)
                        value_52 = _Cell(value_51)
                        return value_47(value_49, value_52)
                    return _Function(unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_27b5ec20bb, invoke, clone, state._function_code(unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_27b5ec20bb), (state, capture0, capture1,))
                value_53 = _roots.keep(value_47(value_44, value_46))
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_38, value_39, value_40, value_41, value_42, value_54)
                _stmt_stack[-1].append(value_55)
                _roots.operands[0].append(value_55)
                return value_55
            except (_Return, _Thrown) as _stmt_error:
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
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_56)
                return value_56
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_656f0f6e7f = False
def fn____npm_cache_packages_087394cbb9aede56c3_656f0f6e7f(state, local_t2p_l1699_9ba02651eb_0, local_t2p_l1700_2c73da1af7_1, local_t2p_l1701_d334225e2d_2, local_t2p_l1702_81478edeba_3, local_t2p_l1703_c1481a5fc4_4, local_t2p_l1704_1b585e45bc_5):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_656f0f6e7f"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_656f0f6e7f, unit_958813c7e5b7
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_656f0f6e7f:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_e as unit_958813c7e5b7
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_656f0f6e7f = True
    with state._heap.frame(state, (local_t2p_l1699_9ba02651eb_0, local_t2p_l1700_2c73da1af7_1, local_t2p_l1701_d334225e2d_2, local_t2p_l1702_81478edeba_3, local_t2p_l1703_c1481a5fc4_4, local_t2p_l1704_1b585e45bc_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1699_9ba02651eb_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1700_2c73da1af7_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1704_1b585e45bc_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1701_d334225e2d_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1702_81478edeba_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_3374652f24(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_170a23ea12 = False
def fn____npm_cache_packages_087394cbb9aede56c3_170a23ea12(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_170a23ea12"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_170a23ea12, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_170a23ea12:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_170a23ea12 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("subscribeWithSelectorImpl")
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
