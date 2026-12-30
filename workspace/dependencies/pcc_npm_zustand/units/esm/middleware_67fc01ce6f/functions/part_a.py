# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zustand._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zustand import _values as _storage
_linked_fn____npm_cache_packages_087394cbb9aede56c3_34ac1c58b6 = False
def fn____npm_cache_packages_087394cbb9aede56c3_34ac1c58b6(state, local_t2p_l110_ea352cdc7a_0, local_t2p_l111_90fcc95819_1, local_t2p_l112_d2555c70f0_2, local_t2p_l113_2af19f2002_3):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_34ac1c58b6"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_34ac1c58b6, unit_071eec8ac670, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cd8f1bf3f4c0, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_34ac1c58b6:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_3 as unit_071eec8ac670
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_34ac1c58b6 = True
    with state._heap.frame(state, (local_t2p_l110_ea352cdc7a_0, local_t2p_l111_90fcc95819_1, local_t2p_l112_d2555c70f0_2, local_t2p_l113_2af19f2002_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("api")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l114_c1b047f1d0_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l114_c1b047f1d0_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_11 = state.global____npm_cache_packages_087394cbb9aede56c3_4d473bbe2d.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("trackedConnections")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l115_7d3eede67d_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l115_7d3eede67d_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l115_7d3eede67d_14
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = "get"
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_17, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l116_1b5eaeac14_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l116_1b5eaeac14_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l115_7d3eede67d_14
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l116_1b5eaeac14_21
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_24, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l117_eddef7ff3e_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l117_eddef7ff3e_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = local_t2p_l117_eddef7ff3e_27
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l115_7d3eede67d_14
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l116_1b5eaeac14_21
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    with _roots.heap.scope_context:
                        try:
                            value_35 = local_t2p_l113_2af19f2002_3.get()
                            value_36 = _Cell(value_35)
                            value_37 = _Vector([value_36], 1)
                            local_t2p_l118_0f6ac37989_37 = _roots.bind(_Cell(value_37))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_39 = _roots.keep(local_t2p_l118_0f6ac37989_37)
                        value_40 = value_39
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_30, value_32, value_34, value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = value_42
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l114_c1b047f1d0_7.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_49)
                value_51 = not (value_50)
                value_52 = value_51
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_52,))
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_54)
                if value_55:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_56 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_56)
                                local_t2p_l119_ee62bc8e3f_56 = value_56
                                _roots.scopes[-1].append(local_t2p_l119_ee62bc8e3f_56)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_58 = local_t2p_l119_ee62bc8e3f_56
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
                        value_60 = _Cell("Object")
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(True)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_60, value_61)
                        _stmt_stack[-1].append(value_62)
                        local_t2p_l120_83e9545801_62 = value_62
                        _roots.scopes[-1].append(local_t2p_l120_83e9545801_62)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_64 = local_t2p_l120_83e9545801_62
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = "fromEntries"
                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_65, value_68)
                        _stmt_stack[-1].append(value_69)
                        local_t2p_l121_e79894b9e9_69 = value_69
                        _roots.scopes[-1].append(local_t2p_l121_e79894b9e9_69)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_71 = local_t2p_l120_83e9545801_62
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = local_t2p_l121_e79894b9e9_69
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_72, value_74)
                        _stmt_stack[-1].append(value_75)
                        local_t2p_l122_6062ad4e09_75 = value_75
                        _roots.scopes[-1].append(local_t2p_l122_6062ad4e09_75)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_77 = local_t2p_l122_6062ad4e09_75
                    value_78 = _Cell(value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = local_t2p_l120_83e9545801_62
                    value_80 = _Cell(value_79)
                    _stmt_stack[-1].append(value_80)
                    value_81 = local_t2p_l121_e79894b9e9_69
                    value_82 = _Cell(value_81)
                    _stmt_stack[-1].append(value_82)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_83 = _Cell("Object")
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = _Cell(True)
                                            _stmt_stack[-1].append(value_84)
                                            value_85 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_83, value_84)
                                            _stmt_stack[-1].append(value_85)
                                            local_t2p_l123_b768544202_85 = value_85
                                            _roots.scopes[-1].append(local_t2p_l123_b768544202_85)
                                        with _roots.heap.statement_context:
                                            value_87 = local_t2p_l123_b768544202_85
                                            value_88 = _Cell(value_87)
                                            _stmt_stack[-1].append(value_88)
                                            value_89 = "entries"
                                            value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = _Cell(value_90)
                                            _stmt_stack[-1].append(value_91)
                                            value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_88, value_91)
                                            _stmt_stack[-1].append(value_92)
                                            local_t2p_l124_90f030d837_92 = value_92
                                            _roots.scopes[-1].append(local_t2p_l124_90f030d837_92)
                                        with _roots.heap.statement_context:
                                            value_94 = local_t2p_l123_b768544202_85
                                            value_95 = _Cell(value_94)
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = local_t2p_l124_90f030d837_92
                                            value_97 = _Cell(value_96)
                                            _stmt_stack[-1].append(value_97)
                                            value_98 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_95, value_97)
                                            _stmt_stack[-1].append(value_98)
                                            local_t2p_l125_dfc203f750_98 = value_98
                                            _roots.scopes[-1].append(local_t2p_l125_dfc203f750_98)
                                        value_100 = local_t2p_l125_dfc203f750_98
                                        value_101 = _Cell(value_100)
                                        _stmt_stack[-1].append(value_101)
                                        value_102 = local_t2p_l123_b768544202_85
                                        value_103 = _Cell(value_102)
                                        _stmt_stack[-1].append(value_103)
                                        value_104 = local_t2p_l124_90f030d837_92
                                        value_105 = _Cell(value_104)
                                        _stmt_stack[-1].append(value_105)
                                        def value_106():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_107 = local_t2p_l114_c1b047f1d0_7.get()
                                                    _stmt_stack[-1].append(value_107)
                                                    value_108 = _Cell(value_107)
                                                    _stmt_stack[-1].append(value_108)
                                                    value_109 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_108)
                                                    _stmt_stack[-1].append(value_109)
                                                    value_110 = _Cell(value_109)
                                                    _stmt_stack[-1].append(value_110)
                                                    value_111 = _Cell("stores")
                                                    _stmt_stack[-1].append(value_111)
                                                    value_112 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_110, value_111)
                                                    _stmt_stack[-1].append(value_112)
                                                    value_113 = _Cell(value_112)
                                                    _stmt_stack[-1].append(value_113)
                                                    value_114 = _roots.keep(_Vector([value_113], 1))
                                                    local_t2p_l126_a538c967b7_114 = _roots.bind(_Cell(value_114))
                                                value_116 = _roots.keep(local_t2p_l126_a538c967b7_114)
                                                value_117 = value_116
                                            return value_117
                                        value_118 = _roots.keep(value_106())
                                        value_119 = _Cell(value_118)
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_101, value_103, value_105, value_119)
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = value_120
                                    local_t2p_l127_ca7e0756c7_121 = value_121
                                    _roots.scopes[-1].append(local_t2p_l127_ca7e0756c7_121)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_123 = local_t2p_l127_ca7e0756c7_121
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = "map"
                                    value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_125,))
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_124, value_127)
                                    _stmt_stack[-1].append(value_128)
                                    local_t2p_l128_3a025aedb1_128 = value_128
                                    _roots.scopes[-1].append(local_t2p_l128_3a025aedb1_128)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_130 = local_t2p_l127_ca7e0756c7_121
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = local_t2p_l128_3a025aedb1_128
                                    value_133 = _Cell(value_132)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_131, value_133)
                                    _stmt_stack[-1].append(value_134)
                                    local_t2p_l129_56603719a4_134 = value_134
                                    _roots.scopes[-1].append(local_t2p_l129_56603719a4_134)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_136 = local_t2p_l129_56603719a4_134
                                value_137 = _Cell(value_136)
                                _stmt_stack[-1].append(value_137)
                                value_138 = local_t2p_l127_ca7e0756c7_121
                                value_139 = _Cell(value_138)
                                _stmt_stack[-1].append(value_139)
                                value_140 = local_t2p_l128_3a025aedb1_128
                                value_141 = _Cell(value_140)
                                _stmt_stack[-1].append(value_141)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_142 = _Cell("")
                                        _stmt_stack[-1].append(value_142)
                                        value_143 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_143)
                                        value_144 = _Cell("")
                                        _stmt_stack[-1].append(value_144)
                                        value_145 = _Cell(False)
                                        _stmt_stack[-1].append(value_145)
                                        value_146 = _Cell(True)
                                        _stmt_stack[-1].append(value_146)
                                        def value_147():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return unit_071eec8ac670.fn____npm_cache_packages_087394cbb9aede56c3_d189d94577(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_147()
                                            return _Function(unit_071eec8ac670.fn____npm_cache_packages_087394cbb9aede56c3_d189d94577, invoke, clone, state._function_code(unit_071eec8ac670.fn____npm_cache_packages_087394cbb9aede56c3_d189d94577), (state, ))
                                        value_148 = _roots.keep(value_147())
                                        value_149 = _Cell(value_148)
                                        _stmt_stack[-1].append(value_149)
                                        value_150 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_142, value_143, value_144, value_145, value_146, value_149)
                                        _stmt_stack[-1].append(value_150)
                                        value_151 = _Cell(value_150)
                                        _stmt_stack[-1].append(value_151)
                                        value_152 = _roots.keep(_Vector([value_151], 1))
                                        local_t2p_l130_57da4bd172_152 = _roots.bind(_Cell(value_152))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_154 = _roots.keep(local_t2p_l130_57da4bd172_152)
                                    value_155 = value_154
                                value_156 = _Cell(value_155)
                                _stmt_stack[-1].append(value_156)
                                value_157 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_137, value_139, value_141, value_156)
                                _stmt_stack[-1].append(value_157)
                                value_158 = value_157
                            value_159 = _Cell(value_158)
                            _stmt_stack[-1].append(value_159)
                            value_160 = _roots.keep(_Vector([value_159], 1))
                            local_t2p_l131_8161343142_160 = _roots.bind(_Cell(value_160))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_162 = _roots.keep(local_t2p_l131_8161343142_160)
                        value_163 = value_162
                    value_164 = _Cell(value_163)
                    _stmt_stack[-1].append(value_164)
                    value_165 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_78, value_80, value_82, value_164)
                    _stmt_stack[-1].append(value_165)
                    value_166 = value_165
                _roots.operands[0].append(value_166)
                return value_166
            except (_Return, _Thrown) as _stmt_error:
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
                value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_167)
                return value_167
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_6591610c01 = False
def fn____npm_cache_packages_087394cbb9aede56c3_6591610c01(state, local_t2p_l341_e05c5baa67_0, local_t2p_l342_b343c6b969_1, local_t2p_l343_a5205c3b57_2, local_t2p_l344_14dfc5db96_3, local_t2p_l345_3f7dd99a61_4, local_t2p_l346_6915abd1f2_5, local_t2p_l347_8684e3be51_6):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_6591610c01"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_6591610c01, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_6591610c01:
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
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_6591610c01 = True
    with state._heap.frame(state, (local_t2p_l341_e05c5baa67_0, local_t2p_l342_b343c6b969_1, local_t2p_l343_a5205c3b57_2, local_t2p_l344_14dfc5db96_3, local_t2p_l345_3f7dd99a61_4, local_t2p_l346_6915abd1f2_5, local_t2p_l347_8684e3be51_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_8 = local_t2p_l347_8684e3be51_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("type")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "__setState"
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_12, value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_19)
                if value_20:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_21 = _Cell("stateFromDevtools")
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(False)
                            _stmt_stack[-1].append(value_22)
                            value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                            _stmt_stack[-1].append(value_23)
                            local_t2p_l348_5ae7dcd2e8_23 = value_23
                            _roots.scopes[-1].append(local_t2p_l348_5ae7dcd2e8_23)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_25 = local_t2p_l342_b343c6b969_1.get()
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            with _roots.heap.scope_context:
                                try:
                                    value_29 = 0.0
                                    value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_29,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_31)
                                value_32 = value_31
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_28, value_33)
                            value_35 = value_34
                            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_37)
                            if value_38:
                                _stmt_stack.append([])
                                try:
                                    value_39 = local_t2p_l343_a5205c3b57_2.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_45 = local_t2p_l347_8684e3be51_6.get()
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = _Cell(value_45)
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = _Cell("state")
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_46, value_47)
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = _Cell(value_48)
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = _roots.keep(_Vector([value_49], 1))
                                            local_t2p_l349_5e2d6d5316_50 = _roots.bind(_Cell(value_50))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_52 = _roots.keep(local_t2p_l349_5e2d6d5316_50)
                                        value_53 = value_52
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell("setStateFromDevtools")
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _Cell(True)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_42, value_44, value_54, value_55, value_56)
                                    _stmt_stack[-1].append(value_57)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _roots.operands[0].append(value_58)
                                    return value_58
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
                                    value_59 = _Cell("Object")
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(True)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_59, value_60)
                                    _stmt_stack[-1].append(value_61)
                                    local_t2p_l350_8dda48208b_61 = value_61
                                    _roots.scopes[-1].append(local_t2p_l350_8dda48208b_61)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_63 = local_t2p_l350_8dda48208b_61
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = "keys"
                                    value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_64, value_67)
                                    _stmt_stack[-1].append(value_68)
                                    local_t2p_l351_b2d5fd1391_68 = value_68
                                    _roots.scopes[-1].append(local_t2p_l351_b2d5fd1391_68)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_70 = local_t2p_l350_8dda48208b_61
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = local_t2p_l351_b2d5fd1391_68
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_71, value_73)
                                    _stmt_stack[-1].append(value_74)
                                    local_t2p_l352_a99d0414e6_74 = value_74
                                    _roots.scopes[-1].append(local_t2p_l352_a99d0414e6_74)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_76 = local_t2p_l352_a99d0414e6_74
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = local_t2p_l350_8dda48208b_61
                                value_79 = _Cell(value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = local_t2p_l351_b2d5fd1391_68
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_82 = local_t2p_l347_8684e3be51_6.get()
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = _Cell(value_82)
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = _Cell("state")
                                        _stmt_stack[-1].append(value_84)
                                        value_85 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_83, value_84)
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = _Cell(value_85)
                                        _stmt_stack[-1].append(value_86)
                                        value_87 = _roots.keep(_Vector([value_86], 1))
                                        local_t2p_l353_e7ab0aad91_87 = _roots.bind(_Cell(value_87))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_89 = _roots.keep(local_t2p_l353_e7ab0aad91_87)
                                    value_90 = value_89
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_77, value_79, value_81, value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = value_92
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = _Cell("length")
                            _stmt_stack[-1].append(value_95)
                            value_96 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_94, value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = 1.0
                            value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_98,))
                            _stmt_stack[-1].append(value_99)
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_97, value_100)
                            value_102 = not (value_101)
                            value_103 = value_102
                            value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_103,))
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_105)
                            if value_106:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_107 = _Cell("console")
                                            _stmt_stack[-1].append(value_107)
                                            value_108 = _Cell(True)
                                            _stmt_stack[-1].append(value_108)
                                            value_109 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_107, value_108)
                                            _stmt_stack[-1].append(value_109)
                                            local_t2p_l354_3cc7795cc5_109 = value_109
                                            _roots.scopes[-1].append(local_t2p_l354_3cc7795cc5_109)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_111 = local_t2p_l354_3cc7795cc5_109
                                            value_112 = _Cell(value_111)
                                            _stmt_stack[-1].append(value_112)
                                            value_113 = "error"
                                            value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_113,))
                                            _stmt_stack[-1].append(value_114)
                                            value_115 = _Cell(value_114)
                                            _stmt_stack[-1].append(value_115)
                                            value_116 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_112, value_115)
                                            _stmt_stack[-1].append(value_116)
                                            local_t2p_l355_f589554cb5_116 = value_116
                                            _roots.scopes[-1].append(local_t2p_l355_f589554cb5_116)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_118 = local_t2p_l354_3cc7795cc5_109
                                            value_119 = _Cell(value_118)
                                            _stmt_stack[-1].append(value_119)
                                            value_120 = local_t2p_l355_f589554cb5_116
                                            value_121 = _Cell(value_120)
                                            _stmt_stack[-1].append(value_121)
                                            value_122 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_119, value_121)
                                            _stmt_stack[-1].append(value_122)
                                            local_t2p_l356_bd67c8ae33_122 = value_122
                                            _roots.scopes[-1].append(local_t2p_l356_bd67c8ae33_122)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_124 = local_t2p_l356_bd67c8ae33_122
                                        value_125 = _Cell(value_124)
                                        _stmt_stack[-1].append(value_125)
                                        value_126 = local_t2p_l354_3cc7795cc5_109
                                        value_127 = _Cell(value_126)
                                        _stmt_stack[-1].append(value_127)
                                        value_128 = local_t2p_l355_f589554cb5_116
                                        value_129 = _Cell(value_128)
                                        _stmt_stack[-1].append(value_129)
                                        def value_130():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_131 = "\n                    [zustand devtools middleware] Unsupported __setState action format. \n                    When using 'store' option in devtools(), the 'state' should have only one key, which is a value of 'store' that was passed in devtools(),\n                    and value of this only key should be a state object. Example: { \"type\": \"__setState\", \"state\": { \"abc123Store\": { \"foo\": \"bar\" } } }\n                    "
                                                    value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_131,))
                                                    value_133 = _Cell(value_132)
                                                    value_134 = _Vector([value_133], 1)
                                                    local_t2p_l357_942e417ea2_134 = _roots.bind(_Cell(value_134))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_136 = _roots.keep(local_t2p_l357_942e417ea2_134)
                                                value_137 = value_136
                                            return value_137
                                        value_138 = _roots.keep(value_130())
                                        value_139 = _Cell(value_138)
                                        _stmt_stack[-1].append(value_139)
                                        value_140 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_125, value_127, value_129, value_139)
                                        _stmt_stack[-1].append(value_140)
                                        value_141 = value_140
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_142 = local_t2p_l348_5ae7dcd2e8_23
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = local_t2p_l347_8684e3be51_6.get()
                            _stmt_stack[-1].append(value_144)
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = _Cell("state")
                            _stmt_stack[-1].append(value_146)
                            value_147 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_145, value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = _Cell(value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = local_t2p_l342_b343c6b969_1.get()
                            _stmt_stack[-1].append(value_149)
                            value_150 = _Cell(value_149)
                            _stmt_stack[-1].append(value_150)
                            value_151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_150)
                            _stmt_stack[-1].append(value_151)
                            value_152 = _Cell(value_151)
                            _stmt_stack[-1].append(value_152)
                            value_153 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_148, value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = _Cell(value_153)
                            _stmt_stack[-1].append(value_154)
                            value_155 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_143, value_154)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_156 = local_t2p_l348_5ae7dcd2e8_23
                                    value_157 = _Cell(value_156)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_157)
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = _Cell(value_158)
                                    _stmt_stack[-1].append(value_159)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_160 = 0.0
                                            value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_160,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_162)
                                        value_163 = value_162
                                    value_164 = _Cell(value_163)
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_159, value_164)
                                    value_166 = value_165
                                    value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_166,))
                                    _stmt_stack[-1].append(value_167)
                                    local_t2p_l358_0a0b7adb78_167 = value_167
                                    _roots.scopes[-1].append(local_t2p_l358_0a0b7adb78_167)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_169 = local_t2p_l358_0a0b7adb78_167
                                value_170 = _Cell(value_169)
                                _stmt_stack[-1].append(value_170)
                                value_171 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_170)
                                if value_171:
                                    value_173 = local_t2p_l358_0a0b7adb78_167
                                    value_172 = value_173
                                else:
                                    value_174 = local_t2p_l348_5ae7dcd2e8_23
                                    value_175 = _Cell(value_174)
                                    _stmt_stack[-1].append(value_175)
                                    value_176 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_175)
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = _Cell(value_176)
                                    _stmt_stack[-1].append(value_177)
                                    value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = _Cell(value_178)
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_177, value_179)
                                    value_181 = value_180
                                    value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_181,))
                                    _stmt_stack[-1].append(value_182)
                                    value_172 = value_182
                                value_183 = _roots.keep(value_172)
                            value_184 = _Cell(value_183)
                            _stmt_stack[-1].append(value_184)
                            value_185 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_184)
                            if value_185:
                                try:
                                    value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _roots.operands[0].append(value_186)
                                    return value_186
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
                                    value_187 = _Cell("JSON")
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = _Cell(True)
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_187, value_188)
                                    _stmt_stack[-1].append(value_189)
                                    local_t2p_l359_4d42653e51_189 = value_189
                                    _roots.scopes[-1].append(local_t2p_l359_4d42653e51_189)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_191 = local_t2p_l359_4d42653e51_189
                                    value_192 = _Cell(value_191)
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = "stringify"
                                    value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_193,))
                                    _stmt_stack[-1].append(value_194)
                                    value_195 = _Cell(value_194)
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_192, value_195)
                                    _stmt_stack[-1].append(value_196)
                                    local_t2p_l360_0fb3d2e78f_196 = value_196
                                    _roots.scopes[-1].append(local_t2p_l360_0fb3d2e78f_196)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_198 = local_t2p_l359_4d42653e51_189
                                    value_199 = _Cell(value_198)
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = local_t2p_l360_0fb3d2e78f_196
                                    value_201 = _Cell(value_200)
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_199, value_201)
                                    _stmt_stack[-1].append(value_202)
                                    local_t2p_l361_5f6d7b4964_202 = value_202
                                    _roots.scopes[-1].append(local_t2p_l361_5f6d7b4964_202)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_204 = local_t2p_l361_5f6d7b4964_202
                                value_205 = _Cell(value_204)
                                _stmt_stack[-1].append(value_205)
                                value_206 = local_t2p_l359_4d42653e51_189
                                value_207 = _Cell(value_206)
                                _stmt_stack[-1].append(value_207)
                                value_208 = local_t2p_l360_0fb3d2e78f_196
                                value_209 = _Cell(value_208)
                                _stmt_stack[-1].append(value_209)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_210():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_211 = local_t2p_l341_e05c5baa67_0.get()
                                                    local_t2p_l362_879b73cb89_211 = value_211
                                                    _roots.scopes[-1].append(local_t2p_l362_879b73cb89_211)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_213 = local_t2p_l362_879b73cb89_211
                                                    value_214 = _Cell(value_213)
                                                    _stmt_stack[-1].append(value_214)
                                                    value_215 = "getState"
                                                    value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
                                                    _stmt_stack[-1].append(value_216)
                                                    value_217 = _Cell(value_216)
                                                    _stmt_stack[-1].append(value_217)
                                                    value_218 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_214, value_217)
                                                    _stmt_stack[-1].append(value_218)
                                                    local_t2p_l363_609a962c3d_218 = value_218
                                                    _roots.scopes[-1].append(local_t2p_l363_609a962c3d_218)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_220 = local_t2p_l362_879b73cb89_211
                                                    value_221 = _Cell(value_220)
                                                    _stmt_stack[-1].append(value_221)
                                                    value_222 = local_t2p_l363_609a962c3d_218
                                                    value_223 = _Cell(value_222)
                                                    _stmt_stack[-1].append(value_223)
                                                    value_224 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_221, value_223)
                                                    _stmt_stack[-1].append(value_224)
                                                    local_t2p_l364_986e6144f4_224 = value_224
                                                    _roots.scopes[-1].append(local_t2p_l364_986e6144f4_224)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_226 = local_t2p_l364_986e6144f4_224
                                                value_227 = _Cell(value_226)
                                                _stmt_stack[-1].append(value_227)
                                                value_228 = local_t2p_l362_879b73cb89_211
                                                value_229 = _Cell(value_228)
                                                _stmt_stack[-1].append(value_229)
                                                value_230 = local_t2p_l363_609a962c3d_218
                                                value_231 = _Cell(value_230)
                                                _stmt_stack[-1].append(value_231)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_232 = _Vector([], 0)
                                                        local_t2p_l365_dc11485d25_232 = _roots.bind(_Cell(value_232))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_234 = _roots.keep(local_t2p_l365_dc11485d25_232)
                                                    value_235 = value_234
                                                value_236 = _Cell(value_235)
                                                _stmt_stack[-1].append(value_236)
                                                value_237 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_227, value_229, value_231, value_236)
                                                _stmt_stack[-1].append(value_237)
                                                value_238 = value_237
                                            return value_238
                                        value_239 = _roots.keep(value_210())
                                        value_240 = _Cell(value_239)
                                        _stmt_stack[-1].append(value_240)
                                        value_241 = _roots.keep(_Vector([value_240], 1))
                                        local_t2p_l366_a68c10f84e_241 = _roots.bind(_Cell(value_241))
                                    value_243 = _roots.keep(local_t2p_l366_a68c10f84e_241)
                                    value_244 = value_243
                                value_245 = _Cell(value_244)
                                _stmt_stack[-1].append(value_245)
                                value_246 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_205, value_207, value_209, value_245)
                                _stmt_stack[-1].append(value_246)
                                value_247 = value_246
                            value_248 = _Cell(value_247)
                            _stmt_stack[-1].append(value_248)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_249 = _Cell("JSON")
                                    _stmt_stack[-1].append(value_249)
                                    value_250 = _Cell(True)
                                    _stmt_stack[-1].append(value_250)
                                    value_251 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_249, value_250)
                                    _stmt_stack[-1].append(value_251)
                                    local_t2p_l367_14d9630820_251 = value_251
                                    _roots.scopes[-1].append(local_t2p_l367_14d9630820_251)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_253 = local_t2p_l367_14d9630820_251
                                    value_254 = _Cell(value_253)
                                    _stmt_stack[-1].append(value_254)
                                    value_255 = "stringify"
                                    value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_255,))
                                    _stmt_stack[-1].append(value_256)
                                    value_257 = _Cell(value_256)
                                    _stmt_stack[-1].append(value_257)
                                    value_258 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_254, value_257)
                                    _stmt_stack[-1].append(value_258)
                                    local_t2p_l368_362cc58a57_258 = value_258
                                    _roots.scopes[-1].append(local_t2p_l368_362cc58a57_258)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_260 = local_t2p_l367_14d9630820_251
                                    value_261 = _Cell(value_260)
                                    _stmt_stack[-1].append(value_261)
                                    value_262 = local_t2p_l368_362cc58a57_258
                                    value_263 = _Cell(value_262)
                                    _stmt_stack[-1].append(value_263)
                                    value_264 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_261, value_263)
                                    _stmt_stack[-1].append(value_264)
                                    local_t2p_l369_94f30f14f9_264 = value_264
                                    _roots.scopes[-1].append(local_t2p_l369_94f30f14f9_264)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_266 = local_t2p_l369_94f30f14f9_264
                                value_267 = _Cell(value_266)
                                _stmt_stack[-1].append(value_267)
                                value_268 = local_t2p_l367_14d9630820_251
                                value_269 = _Cell(value_268)
                                _stmt_stack[-1].append(value_269)
                                value_270 = local_t2p_l368_362cc58a57_258
                                value_271 = _Cell(value_270)
                                _stmt_stack[-1].append(value_271)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_272 = local_t2p_l348_5ae7dcd2e8_23
                                        value_273 = _Cell(value_272)
                                        _stmt_stack[-1].append(value_273)
                                        value_274 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_273)
                                        _stmt_stack[-1].append(value_274)
                                        value_275 = _Cell(value_274)
                                        _stmt_stack[-1].append(value_275)
                                        value_276 = _roots.keep(_Vector([value_275], 1))
                                        local_t2p_l370_2b87c65c33_276 = _roots.bind(_Cell(value_276))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_278 = _roots.keep(local_t2p_l370_2b87c65c33_276)
                                    value_279 = value_278
                                value_280 = _Cell(value_279)
                                _stmt_stack[-1].append(value_280)
                                value_281 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_267, value_269, value_271, value_280)
                                _stmt_stack[-1].append(value_281)
                                value_282 = value_281
                            value_283 = _Cell(value_282)
                            _stmt_stack[-1].append(value_283)
                            value_284 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_248, value_283)
                            value_285 = not (value_284)
                            value_286 = value_285
                            value_287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_286,))
                            _stmt_stack[-1].append(value_287)
                            value_288 = _Cell(value_287)
                            _stmt_stack[-1].append(value_288)
                            value_289 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_288)
                            if value_289:
                                _stmt_stack.append([])
                                try:
                                    value_290 = local_t2p_l343_a5205c3b57_2.get()
                                    _stmt_stack[-1].append(value_290)
                                    value_291 = _Cell(value_290)
                                    _stmt_stack[-1].append(value_291)
                                    value_292 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_291)
                                    _stmt_stack[-1].append(value_292)
                                    value_293 = _Cell(value_292)
                                    _stmt_stack[-1].append(value_293)
                                    value_294 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_294)
                                    value_295 = _Cell(value_294)
                                    _stmt_stack[-1].append(value_295)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_296 = local_t2p_l348_5ae7dcd2e8_23
                                            value_297 = _Cell(value_296)
                                            _stmt_stack[-1].append(value_297)
                                            value_298 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_297)
                                            _stmt_stack[-1].append(value_298)
                                            value_299 = _Cell(value_298)
                                            _stmt_stack[-1].append(value_299)
                                            value_300 = _roots.keep(_Vector([value_299], 1))
                                            local_t2p_l371_6ecd3c440e_300 = _roots.bind(_Cell(value_300))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_302 = _roots.keep(local_t2p_l371_6ecd3c440e_300)
                                        value_303 = value_302
                                    value_304 = _Cell(value_303)
                                    _stmt_stack[-1].append(value_304)
                                    value_305 = _Cell("setStateFromDevtools")
                                    _stmt_stack[-1].append(value_305)
                                    value_306 = _Cell(True)
                                    _stmt_stack[-1].append(value_306)
                                    value_307 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_293, value_295, value_304, value_305, value_306)
                                    _stmt_stack[-1].append(value_307)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_308 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _roots.operands[0].append(value_308)
                            return value_308
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_309 = local_t2p_l341_e05c5baa67_0.get()
                _stmt_stack[-1].append(value_309)
                value_310 = _Cell(value_309)
                _stmt_stack[-1].append(value_310)
                value_311 = _Cell("dispatchFromDevtools")
                _stmt_stack[-1].append(value_311)
                value_312 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_310, value_311)
                _stmt_stack[-1].append(value_312)
                value_313 = _Cell(value_312)
                _stmt_stack[-1].append(value_313)
                value_314 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_313)
                value_315 = not (value_314)
                value_316 = value_315
                value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_316,))
                _stmt_stack[-1].append(value_317)
                value_318 = _Cell(value_317)
                _stmt_stack[-1].append(value_318)
                value_319 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_318)
                if value_319:
                    try:
                        value_320 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_320)
                        return value_320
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
                value_321 = local_t2p_l341_e05c5baa67_0.get()
                _stmt_stack[-1].append(value_321)
                value_322 = _Cell(value_321)
                _stmt_stack[-1].append(value_322)
                value_323 = _Cell("dispatch")
                _stmt_stack[-1].append(value_323)
                value_324 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_322, value_323)
                _stmt_stack[-1].append(value_324)
                value_325 = _Cell(value_324)
                _stmt_stack[-1].append(value_325)
                value_326 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_325)
                value_327 = value_326
                value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_327,))
                _stmt_stack[-1].append(value_328)
                value_329 = _Cell(value_328)
                _stmt_stack[-1].append(value_329)
                value_330 = "function"
                value_331 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_330,))
                _stmt_stack[-1].append(value_331)
                value_332 = _Cell(value_331)
                _stmt_stack[-1].append(value_332)
                value_333 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_329, value_332)
                value_334 = not (value_333)
                value_335 = value_334
                value_336 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_335,))
                _stmt_stack[-1].append(value_336)
                value_337 = _Cell(value_336)
                _stmt_stack[-1].append(value_337)
                value_338 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_337)
                if value_338:
                    try:
                        value_339 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_339)
                        return value_339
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
                    try:
                        value_340 = local_t2p_l341_e05c5baa67_0.get()
                        local_t2p_l372_e9c71ca793_340 = value_340
                        _roots.scopes[-1].append(local_t2p_l372_e9c71ca793_340)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_342 = local_t2p_l372_e9c71ca793_340
                        value_343 = _Cell(value_342)
                        _stmt_stack[-1].append(value_343)
                        value_344 = "dispatch"
                        value_345 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_344,))
                        _stmt_stack[-1].append(value_345)
                        value_346 = _Cell(value_345)
                        _stmt_stack[-1].append(value_346)
                        value_347 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_343, value_346)
                        _stmt_stack[-1].append(value_347)
                        local_t2p_l373_fd1ef3ff75_347 = value_347
                        _roots.scopes[-1].append(local_t2p_l373_fd1ef3ff75_347)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_349 = local_t2p_l372_e9c71ca793_340
                        value_350 = _Cell(value_349)
                        _stmt_stack[-1].append(value_350)
                        value_351 = local_t2p_l373_fd1ef3ff75_347
                        value_352 = _Cell(value_351)
                        _stmt_stack[-1].append(value_352)
                        value_353 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_350, value_352)
                        _stmt_stack[-1].append(value_353)
                        local_t2p_l374_9ec5c4477e_353 = value_353
                        _roots.scopes[-1].append(local_t2p_l374_9ec5c4477e_353)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_355 = local_t2p_l374_9ec5c4477e_353
                    value_356 = _Cell(value_355)
                    _stmt_stack[-1].append(value_356)
                    value_357 = local_t2p_l372_e9c71ca793_340
                    value_358 = _Cell(value_357)
                    _stmt_stack[-1].append(value_358)
                    value_359 = local_t2p_l373_fd1ef3ff75_347
                    value_360 = _Cell(value_359)
                    _stmt_stack[-1].append(value_360)
                    with _roots.heap.scope_context:
                        try:
                            value_361 = local_t2p_l347_8684e3be51_6.get()
                            value_362 = _Cell(value_361)
                            value_363 = _Vector([value_362], 1)
                            local_t2p_l375_d66d67585e_363 = _roots.bind(_Cell(value_363))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_365 = _roots.keep(local_t2p_l375_d66d67585e_363)
                        value_366 = value_365
                    value_367 = _Cell(value_366)
                    _stmt_stack[-1].append(value_367)
                    value_368 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_356, value_358, value_360, value_367)
                    _stmt_stack[-1].append(value_368)
                    value_369 = value_368
            except (_Return, _Thrown) as _stmt_error:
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
                value_370 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_370)
                return value_370
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_41d6d26d6d = False
def fn____npm_cache_packages_087394cbb9aede56c3_41d6d26d6d(state, local_t2p_l1018_14cb2ba68c_0, local_t2p_l1019_ac9ed1027f_1, local_t2p_l1020_1030a3f7bd_2, local_t2p_l1021_4bcb4f8976_3, local_t2p_l1022_a0269abee9_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_41d6d26d6d"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_41d6d26d6d, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_41d6d26d6d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_41d6d26d6d = True
    with state._heap.frame(state, (local_t2p_l1018_14cb2ba68c_0, local_t2p_l1019_ac9ed1027f_1, local_t2p_l1020_1030a3f7bd_2, local_t2p_l1021_4bcb4f8976_3, local_t2p_l1022_a0269abee9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1022_a0269abee9_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l1018_14cb2ba68c_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _roots.keep(_Vector([value_13], 1))
                        local_t2p_l1023_c295018892_14 = _roots.bind(_Cell(value_14))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l1023_c295018892_14)
                    value_17 = value_16
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("cb")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(True)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_7, value_9, value_18, value_19, value_20)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_24a3f4979e = False
def fn____npm_cache_packages_087394cbb9aede56c3_24a3f4979e(state, local_t2p_l1024_b77f686448_0, local_t2p_l1025_d9659c70bd_1, local_t2p_l1026_e9986fd524_2, local_t2p_l1027_13f322c0dc_3, local_t2p_l1028_479a90378c_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_24a3f4979e"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_24a3f4979e, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_24a3f4979e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_24a3f4979e = True
    with state._heap.frame(state, (local_t2p_l1024_b77f686448_0, local_t2p_l1025_d9659c70bd_1, local_t2p_l1026_e9986fd524_2, local_t2p_l1027_13f322c0dc_3, local_t2p_l1028_479a90378c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1024_b77f686448_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1028_479a90378c_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1025_d9659c70bd_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1026_e9986fd524_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1028_479a90378c_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn____npm_cache_packages_087394cbb9aede56c3_41d6d26d6d(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_d227d62f27 = False
def fn____npm_cache_packages_087394cbb9aede56c3_d227d62f27(state, local_t2p_l1114_b0fac9944d_0, local_t2p_l1115_dbd1b89ee8_1, local_t2p_l1116_2736728410_2, local_t2p_l1117_af23be2dfd_3, local_t2p_l1118_aebb9bd0d5_4, local_t2p_l1119_a7f4635d43_5, local_t2p_l1120_c39107b961_6, local_t2p_l1121_bb05cbfa67_7, local_t2p_l1122_b3c1f89f72_8, local_t2p_l1123_ac5b5e871f_9, local_t2p_l1124_23445257a5_10, local_t2p_l1125_d5b13939e9_11, local_t2p_l1126_0bb08889cf_12, local_t2p_l1127_4f25995696_13):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_d227d62f27"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_d227d62f27, unit_88a0b801dd28
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_d227d62f27:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_7 as unit_88a0b801dd28
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_d227d62f27 = True
    with state._heap.frame(state, (local_t2p_l1114_b0fac9944d_0, local_t2p_l1115_dbd1b89ee8_1, local_t2p_l1116_2736728410_2, local_t2p_l1117_af23be2dfd_3, local_t2p_l1118_aebb9bd0d5_4, local_t2p_l1119_a7f4635d43_5, local_t2p_l1120_c39107b961_6, local_t2p_l1121_bb05cbfa67_7, local_t2p_l1122_b3c1f89f72_8, local_t2p_l1123_ac5b5e871f_9, local_t2p_l1124_23445257a5_10, local_t2p_l1125_d5b13939e9_11, local_t2p_l1126_0bb08889cf_12, local_t2p_l1127_4f25995696_13,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1114_b0fac9944d_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1115_dbd1b89ee8_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1116_2736728410_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1117_af23be2dfd_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l1118_aebb9bd0d5_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l1119_a7f4635d43_5.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l1120_c39107b961_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l1121_bb05cbfa67_7.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l1122_b3c1f89f72_8.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l1123_ac5b5e871f_9.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l1127_4f25995696_13.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l1124_23445257a5_10.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l1125_d5b13939e9_11.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_849bb53b9c(state, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40)
                _stmt_stack[-1].append(value_41)
                _roots.operands[0].append(value_41)
                return value_41
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_e226254f61 = False
def fn____npm_cache_packages_087394cbb9aede56c3_e226254f61(state, local_t2p_l1589_cb5f17c588_0, local_t2p_l1590_bf43ab69f7_1, local_t2p_l1591_6a01b3a610_2, local_t2p_l1592_e56ce52d78_3, local_t2p_l1593_28a1848bf9_4, local_t2p_l1594_3dcc330c67_5, local_t2p_l1595_1da9b876fe_6, local_t2p_l1596_c4e2ed7e59_7, local_t2p_l1597_81ec187a82_8, local_t2p_l1598_3960fbc2a8_9, local_t2p_l1599_184872641d_10, local_t2p_l1600_5e2900c696_11, local_t2p_l1601_90253dd017_12, local_t2p_l1602_96c3d7e989_13):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_e226254f61"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_e226254f61, unit_b3812b289ee3
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_e226254f61:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_8 as unit_b3812b289ee3
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_e226254f61 = True
    with state._heap.frame(state, (local_t2p_l1589_cb5f17c588_0, local_t2p_l1590_bf43ab69f7_1, local_t2p_l1591_6a01b3a610_2, local_t2p_l1592_e56ce52d78_3, local_t2p_l1593_28a1848bf9_4, local_t2p_l1594_3dcc330c67_5, local_t2p_l1595_1da9b876fe_6, local_t2p_l1596_c4e2ed7e59_7, local_t2p_l1597_81ec187a82_8, local_t2p_l1598_3960fbc2a8_9, local_t2p_l1599_184872641d_10, local_t2p_l1600_5e2900c696_11, local_t2p_l1601_90253dd017_12, local_t2p_l1602_96c3d7e989_13,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1589_cb5f17c588_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1590_bf43ab69f7_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1591_6a01b3a610_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1592_e56ce52d78_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l1593_28a1848bf9_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l1594_3dcc330c67_5.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l1595_1da9b876fe_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l1596_c4e2ed7e59_7.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l1597_81ec187a82_8.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l1598_3960fbc2a8_9.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l1602_96c3d7e989_13.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l1599_184872641d_10.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l1600_5e2900c696_11.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_b3812b289ee3.fn____npm_cache_packages_087394cbb9aede56c3_dcc1083bda(state, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40)
                _stmt_stack[-1].append(value_41)
                _roots.operands[0].append(value_41)
                return value_41
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_d1a4ce569f = False
def fn____npm_cache_packages_087394cbb9aede56c3_d1a4ce569f(state, local_t2p_l1612_1332455529_0, local_t2p_l1613_74a1aac59d_1, local_t2p_l1614_dc3e676bc8_2, local_t2p_l1615_5019fb7d16_3, local_t2p_l1616_53e1bde191_4, local_t2p_l1617_f1611a09e7_5):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_d1a4ce569f"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_d1a4ce569f, unit_2f2b66fd17c0, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_d1a4ce569f:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_b as unit_2f2b66fd17c0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_d1a4ce569f = True
    with state._heap.frame(state, (local_t2p_l1612_1332455529_0, local_t2p_l1613_74a1aac59d_1, local_t2p_l1614_dc3e676bc8_2, local_t2p_l1615_5019fb7d16_3, local_t2p_l1616_53e1bde191_4, local_t2p_l1617_f1611a09e7_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1612_1332455529_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1613_74a1aac59d_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1617_f1611a09e7_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1614_dc3e676bc8_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1615_5019fb7d16_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1617_f1611a09e7_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_2f2b66fd17c0.fn____npm_cache_packages_087394cbb9aede56c3_137b03b71c(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_a2ff056010 = False
def fn____npm_cache_packages_087394cbb9aede56c3_a2ff056010(state, local_t2p_l1685_791d5f4095_0, local_t2p_l1686_fc54688f4c_1, local_t2p_l1687_333aa36c35_2, local_t2p_l1688_0a5879c86c_3, local_t2p_l1689_c3f853fbdd_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_a2ff056010"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_a2ff056010, unit_8b118f05f99e, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_a2ff056010:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_5 as unit_8b118f05f99e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_a2ff056010 = True
    with state._heap.frame(state, (local_t2p_l1685_791d5f4095_0, local_t2p_l1686_fc54688f4c_1, local_t2p_l1687_333aa36c35_2, local_t2p_l1688_0a5879c86c_3, local_t2p_l1689_c3f853fbdd_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1685_791d5f4095_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1689_c3f853fbdd_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1686_fc54688f4c_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1687_333aa36c35_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1689_c3f853fbdd_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_8b118f05f99e.fn____npm_cache_packages_087394cbb9aede56c3_1f147e9ad5(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_d725444271 = False
def fn____npm_cache_packages_087394cbb9aede56c3_d725444271(state, local_t2p_l1719_f3dbdfe22f_0, local_t2p_l1720_a205effc23_1, local_t2p_l1721_2091e83c55_2, local_t2p_l1722_6f7e1af8a8_3, local_t2p_l1723_8c3b309948_4, local_t2p_l1724_6f8d172757_5, local_t2p_l1725_8f6917fb6b_6, local_t2p_l1726_00abcf0e1f_7):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_d725444271"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_d725444271, unit_176a4f69985d, unit_232313f05355, unit_2abf66c5db29, unit_2f2b66fd17c0, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5e1635a7b8e7, unit_5e223c5a54fc, unit_66cd12e18018, unit_7b3fe7ddb961, unit_88a0b801dd28, unit_8bbb157562b1, unit_963d89728c4c, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b37e5fdd30c9, unit_b3812b289ee3, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_d725444271:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_1 as unit_176a4f69985d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_4 as unit_2abf66c5db29
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_b as unit_2f2b66fd17c0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_6 as unit_5e1635a7b8e7
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_c as unit_5e223c5a54fc
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_2 as unit_66cd12e18018
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_7 as unit_88a0b801dd28
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_9 as unit_963d89728c4c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_f as unit_b37e5fdd30c9
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_8 as unit_b3812b289ee3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_d725444271 = True
    with state._heap.frame(state, (local_t2p_l1719_f3dbdfe22f_0, local_t2p_l1720_a205effc23_1, local_t2p_l1721_2091e83c55_2, local_t2p_l1722_6f7e1af8a8_3, local_t2p_l1723_8c3b309948_4, local_t2p_l1724_6f8d172757_5, local_t2p_l1725_8f6917fb6b_6, local_t2p_l1726_00abcf0e1f_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("options")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1727_5c9ab8bba3_11 = value_11
                _roots.scopes[-1].append(local_t2p_l1727_5c9ab8bba3_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("hasHydrated")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l1728_bc9a76fea5_15 = value_15
                _roots.scopes[-1].append(local_t2p_l1728_bc9a76fea5_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = _Cell("hydrationListeners")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l1729_d5fb8267a7_19 = value_19
                _roots.scopes[-1].append(local_t2p_l1729_d5fb8267a7_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = _Cell("finishHydrationListeners")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l1730_05bb28ad5a_23 = value_23
                _roots.scopes[-1].append(local_t2p_l1730_05bb28ad5a_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = _Cell("storage")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                local_t2p_l1731_c24e0893ea_27 = value_27
                _roots.scopes[-1].append(local_t2p_l1731_c24e0893ea_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = _Cell("setItem")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(False)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l1732_87c7f8248c_31 = value_31
                _roots.scopes[-1].append(local_t2p_l1732_87c7f8248c_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = _Cell("savedSetState")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(False)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                local_t2p_l1733_9f592727ef_35 = value_35
                _roots.scopes[-1].append(local_t2p_l1733_9f592727ef_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = _Cell("configResult")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(False)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l1734_7752b93034_39 = value_39
                _roots.scopes[-1].append(local_t2p_l1734_7752b93034_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = _Cell("stateFromStorage")
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(True)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_41, value_42)
                _stmt_stack[-1].append(value_43)
                local_t2p_l1735_548abfbf50_43 = value_43
                _roots.scopes[-1].append(local_t2p_l1735_548abfbf50_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = _Cell("hydrate")
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(False)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_45, value_46)
                _stmt_stack[-1].append(value_47)
                local_t2p_l1736_d5257b47c1_47 = value_47
                _roots.scopes[-1].append(local_t2p_l1736_d5257b47c1_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l1727_5c9ab8bba3_11
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_51 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_51)
                        local_t2p_l1737_c8d83a8490_51 = value_51
                        _roots.scopes[-1].append(local_t2p_l1737_c8d83a8490_51)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_53 = local_t2p_l1737_c8d83a8490_51
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell("storage")
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell("___npm_cache_packages_087394cbb9aede56c3ea8e8b24b7e59698e4ce11d7481957f01f7ea8f75d52c21f785e52fd4679ab49260ac9d1a93d541c54197213450c3ccc6d0b2e7ac1d697_package_esm_middleware_mjs:9176")
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell("createJSONStorage")
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(2.0)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell("")
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(True)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(True)
                        _stmt_stack[-1].append(value_61)
                        def value_62():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_b3812b289ee3.fn____npm_cache_packages_087394cbb9aede56c3_b9fa6d5da4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_62()
                            return _Function(unit_b3812b289ee3.fn____npm_cache_packages_087394cbb9aede56c3_b9fa6d5da4, invoke, clone, state._function_code(unit_b3812b289ee3.fn____npm_cache_packages_087394cbb9aede56c3_b9fa6d5da4), (state, ))
                        value_63 = _roots.keep(value_62())
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_56, value_57, value_58, value_59, value_60, value_61, value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_69 = _Cell("")
                                _stmt_stack[-1].append(value_69)
                                value_70 = _Cell(0.0)
                                _stmt_stack[-1].append(value_70)
                                value_71 = _Cell("")
                                _stmt_stack[-1].append(value_71)
                                value_72 = _Cell(False)
                                _stmt_stack[-1].append(value_72)
                                value_73 = _Cell(True)
                                _stmt_stack[-1].append(value_73)
                                def value_74():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_2abf66c5db29.fn____npm_cache_packages_087394cbb9aede56c3_0de0af61b4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_74()
                                    return _Function(unit_2abf66c5db29.fn____npm_cache_packages_087394cbb9aede56c3_0de0af61b4, invoke, clone, state._function_code(unit_2abf66c5db29.fn____npm_cache_packages_087394cbb9aede56c3_0de0af61b4), (state, ))
                                value_75 = _roots.keep(value_74())
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_69, value_70, value_71, value_72, value_73, value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = _roots.keep(_Vector([value_78], 1))
                                local_t2p_l1738_b927b68822_79 = _roots.bind(_Cell(value_79))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_81 = _roots.keep(local_t2p_l1738_b927b68822_79)
                            value_82 = value_81
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell("createJSONStorage")
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(True)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_66, value_68, value_83, value_84, value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_54, value_55, value_87)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_89 = local_t2p_l1737_c8d83a8490_51
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell("partialize")
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell("partialize")
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(1.0)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell("")
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(False)
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(True)
                        _stmt_stack[-1].append(value_96)
                        def value_97():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_5e223c5a54fc.fn____npm_cache_packages_087394cbb9aede56c3_352122946a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_97()
                            return _Function(unit_5e223c5a54fc.fn____npm_cache_packages_087394cbb9aede56c3_352122946a, invoke, clone, state._function_code(unit_5e223c5a54fc.fn____npm_cache_packages_087394cbb9aede56c3_352122946a), (state, ))
                        value_98 = _roots.keep(value_97())
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_92, value_93, value_94, value_95, value_96, value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_90, value_91, value_101)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_103 = local_t2p_l1737_c8d83a8490_51
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell("version")
                        _stmt_stack[-1].append(value_105)
                        value_106 = 0.0
                        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_106,))
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_104, value_105, value_108)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_110 = local_t2p_l1737_c8d83a8490_51
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell("merge")
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell("merge")
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(2.0)
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell("")
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell(False)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(True)
                        _stmt_stack[-1].append(value_117)
                        def value_118():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_37e70da8cf(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_118()
                            return _Function(unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_37e70da8cf, invoke, clone, state._function_code(unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_37e70da8cf), (state, ))
                        value_119 = _roots.keep(value_118())
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_113, value_114, value_115, value_116, value_117, value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_111, value_112, value_122)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_124 = local_t2p_l1737_c8d83a8490_51
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l1720_a205effc23_1.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_125, value_127)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_129 = local_t2p_l1737_c8d83a8490_51
                    value_130 = value_129
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_50, value_131)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_133 = local_t2p_l1728_bc9a76fea5_15
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = False
                value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_135,))
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_134, value_137)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_139 = local_t2p_l1729_d5fb8267a7_19
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell("Set")
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(True)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_141, value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                with _roots.heap.scope_context:
                    try:
                        value_145 = _Vector([], 0)
                        local_t2p_l1739_18e2cbe73b_145 = _roots.bind(_Cell(value_145))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_147 = _roots.keep(local_t2p_l1739_18e2cbe73b_145)
                    value_148 = value_147
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_144, value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_140, value_151)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_153 = local_t2p_l1730_05bb28ad5a_23
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell("Set")
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(True)
                _stmt_stack[-1].append(value_156)
                value_157 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_155, value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                with _roots.heap.scope_context:
                    try:
                        value_159 = _Vector([], 0)
                        local_t2p_l1740_c799d710c8_159 = _roots.bind(_Cell(value_159))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_161 = _roots.keep(local_t2p_l1740_c799d710c8_159)
                    value_162 = value_161
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_158, value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_154, value_165)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_167 = local_t2p_l1731_c24e0893ea_27
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = local_t2p_l1727_5c9ab8bba3_11
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell("storage")
                _stmt_stack[-1].append(value_173)
                value_174 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_172, value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_168, value_175)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_177 = local_t2p_l1731_c24e0893ea_27
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_180)
                value_182 = not (value_181)
                value_183 = value_182
                value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_183,))
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_185)
                if value_186:
                    _stmt_stack.append([])
                    try:
                        value_187 = local_t2p_l1719_f3dbdfe22f_0.get()
                        _stmt_stack[-1].append(value_187)
                        value_188 = _Cell(value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_189)
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_191 = _Cell("")
                                _stmt_stack[-1].append(value_191)
                                value_192 = _Cell(0.0)
                                _stmt_stack[-1].append(value_192)
                                value_193 = _Cell("")
                                _stmt_stack[-1].append(value_193)
                                value_194 = _Cell(False)
                                _stmt_stack[-1].append(value_194)
                                value_195 = _Cell(True)
                                _stmt_stack[-1].append(value_195)
                                value_196 = local_t2p_l1724_6f8d172757_5.get()
                                _stmt_stack[-1].append(value_196)
                                value_197 = _Cell(value_196)
                                _stmt_stack[-1].append(value_197)
                                value_198 = local_t2p_l1727_5c9ab8bba3_11
                                value_199 = _Cell(value_198)
                                _stmt_stack[-1].append(value_199)
                                def value_200(capture0, capture1):
                                    def invoke(argument2, argument3, argument4, argument5):
                                        return unit_963d89728c4c.fn____npm_cache_packages_087394cbb9aede56c3_610f8c26d2(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                    def clone():
                                        value_201 = capture0.get()
                                        value_202 = _storage._copy_e18b50ad06c684(value_201, True)
                                        value_203 = _Cell(value_202)
                                        value_204 = capture1.get()
                                        value_205 = _Cell(value_204)
                                        return value_200(value_203, value_205)
                                    return _Function(unit_963d89728c4c.fn____npm_cache_packages_087394cbb9aede56c3_610f8c26d2, invoke, clone, state._function_code(unit_963d89728c4c.fn____npm_cache_packages_087394cbb9aede56c3_610f8c26d2), (state, capture0, capture1,))
                                value_206 = _roots.keep(value_200(value_197, value_199))
                                value_207 = _Cell(value_206)
                                _stmt_stack[-1].append(value_207)
                                value_208 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_191, value_192, value_193, value_194, value_195, value_207)
                                _stmt_stack[-1].append(value_208)
                                value_209 = _Cell(value_208)
                                _stmt_stack[-1].append(value_209)
                                value_210 = local_t2p_l1725_8f6917fb6b_6.get()
                                _stmt_stack[-1].append(value_210)
                                value_211 = _Cell(value_210)
                                _stmt_stack[-1].append(value_211)
                                value_212 = local_t2p_l1726_00abcf0e1f_7.get()
                                _stmt_stack[-1].append(value_212)
                                value_213 = _Cell(value_212)
                                _stmt_stack[-1].append(value_213)
                                value_214 = _roots.keep(_Vector([value_209, value_211, value_213], 3))
                                local_t2p_l1741_52cb2ec999_214 = _roots.bind(_Cell(value_214))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_216 = _roots.keep(local_t2p_l1741_52cb2ec999_214)
                            value_217 = value_216
                        value_218 = _Cell(value_217)
                        _stmt_stack[-1].append(value_218)
                        value_219 = _Cell("config")
                        _stmt_stack[-1].append(value_219)
                        value_220 = _Cell(True)
                        _stmt_stack[-1].append(value_220)
                        value_221 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_188, value_190, value_218, value_219, value_220)
                        _stmt_stack[-1].append(value_221)
                        _roots.operands[0].append(value_221)
                        return value_221
                    except (_Return, _Thrown) as _stmt_error:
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
                value_222 = local_t2p_l1732_87c7f8248c_31
                value_223 = _Cell(value_222)
                _stmt_stack[-1].append(value_223)
                value_224 = _Cell("setItem")
                _stmt_stack[-1].append(value_224)
                value_225 = _Cell(0.0)
                _stmt_stack[-1].append(value_225)
                value_226 = _Cell("")
                _stmt_stack[-1].append(value_226)
                value_227 = _Cell(False)
                _stmt_stack[-1].append(value_227)
                value_228 = _Cell(True)
                _stmt_stack[-1].append(value_228)
                value_229 = local_t2p_l1725_8f6917fb6b_6.get()
                _stmt_stack[-1].append(value_229)
                value_230 = _Cell(value_229)
                _stmt_stack[-1].append(value_230)
                value_231 = local_t2p_l1727_5c9ab8bba3_11
                value_232 = _Cell(value_231)
                _stmt_stack[-1].append(value_232)
                value_233 = local_t2p_l1731_c24e0893ea_27
                value_234 = _Cell(value_233)
                _stmt_stack[-1].append(value_234)
                def value_235(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_5be9531bd4(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_236 = capture0.get()
                        value_237 = _storage._copy_e18b50ad06c684(value_236, True)
                        value_238 = _Cell(value_237)
                        value_239 = capture1.get()
                        value_240 = _Cell(value_239)
                        value_241 = capture2.get()
                        value_242 = _Cell(value_241)
                        return value_235(value_238, value_240, value_242)
                    return _Function(unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_5be9531bd4, invoke, clone, state._function_code(unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_5be9531bd4), (state, capture0, capture1, capture2,))
                value_243 = _roots.keep(value_235(value_230, value_232, value_234))
                value_244 = _Cell(value_243)
                _stmt_stack[-1].append(value_244)
                value_245 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_224, value_225, value_226, value_227, value_228, value_244)
                _stmt_stack[-1].append(value_245)
                value_246 = _Cell(value_245)
                _stmt_stack[-1].append(value_246)
                value_247 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_223, value_246)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_248 = local_t2p_l1733_9f592727ef_35
                value_249 = _Cell(value_248)
                _stmt_stack[-1].append(value_249)
                value_250 = local_t2p_l1726_00abcf0e1f_7.get()
                _stmt_stack[-1].append(value_250)
                value_251 = _Cell(value_250)
                _stmt_stack[-1].append(value_251)
                value_252 = _Cell("setState")
                _stmt_stack[-1].append(value_252)
                value_253 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_251, value_252)
                _stmt_stack[-1].append(value_253)
                value_254 = _Cell(value_253)
                _stmt_stack[-1].append(value_254)
                value_255 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_249, value_254)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_256 = local_t2p_l1726_00abcf0e1f_7.get()
                        local_t2p_l1742_86d2310fff_256 = value_256
                        _roots.scopes[-1].append(local_t2p_l1742_86d2310fff_256)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_258 = "setState"
                        value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_258,))
                        local_t2p_l1743_be3afb5a83_259 = value_259
                        _roots.scopes[-1].append(local_t2p_l1743_be3afb5a83_259)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_261 = _Cell("")
                            _stmt_stack[-1].append(value_261)
                            value_262 = _Cell(2.0)
                            _stmt_stack[-1].append(value_262)
                            value_263 = _Cell("")
                            _stmt_stack[-1].append(value_263)
                            value_264 = _Cell(False)
                            _stmt_stack[-1].append(value_264)
                            value_265 = _Cell(True)
                            _stmt_stack[-1].append(value_265)
                            value_266 = local_t2p_l1732_87c7f8248c_31
                            value_267 = _Cell(value_266)
                            _stmt_stack[-1].append(value_267)
                            value_268 = local_t2p_l1733_9f592727ef_35
                            value_269 = _Cell(value_268)
                            _stmt_stack[-1].append(value_269)
                            def value_270(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_7229196376(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_271 = capture0.get()
                                    value_272 = _Cell(value_271)
                                    value_273 = capture1.get()
                                    value_274 = _Cell(value_273)
                                    return value_270(value_272, value_274)
                                return _Function(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_7229196376, invoke, clone, state._function_code(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_7229196376), (state, capture0, capture1,))
                            value_275 = _roots.keep(value_270(value_267, value_269))
                            value_276 = _Cell(value_275)
                            _stmt_stack[-1].append(value_276)
                            value_277 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_261, value_262, value_263, value_264, value_265, value_276)
                            _stmt_stack[-1].append(value_277)
                            local_t2p_l1744_8831f91762_277 = value_277
                            _roots.scopes[-1].append(local_t2p_l1744_8831f91762_277)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_279 = local_t2p_l1742_86d2310fff_256
                            value_280 = _Cell(value_279)
                            _stmt_stack[-1].append(value_280)
                            value_281 = local_t2p_l1743_be3afb5a83_259
                            value_282 = _Cell(value_281)
                            _stmt_stack[-1].append(value_282)
                            value_283 = local_t2p_l1744_8831f91762_277
                            value_284 = _Cell(value_283)
                            _stmt_stack[-1].append(value_284)
                            value_285 = _Cell(True)
                            _stmt_stack[-1].append(value_285)
                            value_286 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_280, value_282, value_284, value_285)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_287 = local_t2p_l1744_8831f91762_277
                        value_288 = value_287
                    value_289 = _roots.keep(value_288)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_290 = local_t2p_l1734_7752b93034_39
                value_291 = _Cell(value_290)
                _stmt_stack[-1].append(value_291)
                value_292 = local_t2p_l1719_f3dbdfe22f_0.get()
                _stmt_stack[-1].append(value_292)
                value_293 = _Cell(value_292)
                _stmt_stack[-1].append(value_293)
                value_294 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_294)
                value_295 = _Cell(value_294)
                _stmt_stack[-1].append(value_295)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_296 = _Cell("")
                        _stmt_stack[-1].append(value_296)
                        value_297 = _Cell(0.0)
                        _stmt_stack[-1].append(value_297)
                        value_298 = _Cell("")
                        _stmt_stack[-1].append(value_298)
                        value_299 = _Cell(False)
                        _stmt_stack[-1].append(value_299)
                        value_300 = _Cell(True)
                        _stmt_stack[-1].append(value_300)
                        value_301 = local_t2p_l1724_6f8d172757_5.get()
                        _stmt_stack[-1].append(value_301)
                        value_302 = _Cell(value_301)
                        _stmt_stack[-1].append(value_302)
                        value_303 = local_t2p_l1732_87c7f8248c_31
                        value_304 = _Cell(value_303)
                        _stmt_stack[-1].append(value_304)
                        def value_305(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_34b012ffe3(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_306 = capture0.get()
                                value_307 = _storage._copy_e18b50ad06c684(value_306, True)
                                value_308 = _Cell(value_307)
                                value_309 = capture1.get()
                                value_310 = _Cell(value_309)
                                return value_305(value_308, value_310)
                            return _Function(unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_34b012ffe3, invoke, clone, state._function_code(unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_34b012ffe3), (state, capture0, capture1,))
                        value_311 = _roots.keep(value_305(value_302, value_304))
                        value_312 = _Cell(value_311)
                        _stmt_stack[-1].append(value_312)
                        value_313 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_296, value_297, value_298, value_299, value_300, value_312)
                        _stmt_stack[-1].append(value_313)
                        value_314 = _Cell(value_313)
                        _stmt_stack[-1].append(value_314)
                        value_315 = local_t2p_l1725_8f6917fb6b_6.get()
                        _stmt_stack[-1].append(value_315)
                        value_316 = _Cell(value_315)
                        _stmt_stack[-1].append(value_316)
                        value_317 = local_t2p_l1726_00abcf0e1f_7.get()
                        _stmt_stack[-1].append(value_317)
                        value_318 = _Cell(value_317)
                        _stmt_stack[-1].append(value_318)
                        value_319 = _roots.keep(_Vector([value_314, value_316, value_318], 3))
                        local_t2p_l1745_aac493346b_319 = _roots.bind(_Cell(value_319))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_321 = _roots.keep(local_t2p_l1745_aac493346b_319)
                    value_322 = value_321
                value_323 = _Cell(value_322)
                _stmt_stack[-1].append(value_323)
                value_324 = _Cell("config")
                _stmt_stack[-1].append(value_324)
                value_325 = _Cell(True)
                _stmt_stack[-1].append(value_325)
                value_326 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_293, value_295, value_323, value_324, value_325)
                _stmt_stack[-1].append(value_326)
                value_327 = _Cell(value_326)
                _stmt_stack[-1].append(value_327)
                value_328 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_291, value_327)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_329 = local_t2p_l1726_00abcf0e1f_7.get()
                        local_t2p_l1746_0f8e5d6a4a_329 = value_329
                        _roots.scopes[-1].append(local_t2p_l1746_0f8e5d6a4a_329)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_331 = "getInitialState"
                        value_332 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_331,))
                        local_t2p_l1747_13cc937230_332 = value_332
                        _roots.scopes[-1].append(local_t2p_l1747_13cc937230_332)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_334 = _Cell("")
                            _stmt_stack[-1].append(value_334)
                            value_335 = _Cell(0.0)
                            _stmt_stack[-1].append(value_335)
                            value_336 = _Cell("")
                            _stmt_stack[-1].append(value_336)
                            value_337 = _Cell(False)
                            _stmt_stack[-1].append(value_337)
                            value_338 = _Cell(True)
                            _stmt_stack[-1].append(value_338)
                            value_339 = local_t2p_l1734_7752b93034_39
                            value_340 = _Cell(value_339)
                            _stmt_stack[-1].append(value_340)
                            def value_341(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_2f2b66fd17c0.fn____npm_cache_packages_087394cbb9aede56c3_05201a75f9(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_342 = capture0.get()
                                    value_343 = _Cell(value_342)
                                    return value_341(value_343)
                                return _Function(unit_2f2b66fd17c0.fn____npm_cache_packages_087394cbb9aede56c3_05201a75f9, invoke, clone, state._function_code(unit_2f2b66fd17c0.fn____npm_cache_packages_087394cbb9aede56c3_05201a75f9), (state, capture0,))
                            value_344 = _roots.keep(value_341(value_340))
                            value_345 = _Cell(value_344)
                            _stmt_stack[-1].append(value_345)
                            value_346 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_334, value_335, value_336, value_337, value_338, value_345)
                            _stmt_stack[-1].append(value_346)
                            local_t2p_l1748_bf64237973_346 = value_346
                            _roots.scopes[-1].append(local_t2p_l1748_bf64237973_346)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_348 = local_t2p_l1746_0f8e5d6a4a_329
                            value_349 = _Cell(value_348)
                            _stmt_stack[-1].append(value_349)
                            value_350 = local_t2p_l1747_13cc937230_332
                            value_351 = _Cell(value_350)
                            _stmt_stack[-1].append(value_351)
                            value_352 = local_t2p_l1748_bf64237973_346
                            value_353 = _Cell(value_352)
                            _stmt_stack[-1].append(value_353)
                            value_354 = _Cell(True)
                            _stmt_stack[-1].append(value_354)
                            value_355 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_349, value_351, value_353, value_354)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_356 = local_t2p_l1748_bf64237973_346
                        value_357 = value_356
                    value_358 = _roots.keep(value_357)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_359 = local_t2p_l1735_548abfbf50_43
                value_360 = _Cell(value_359)
                _stmt_stack[-1].append(value_360)
                value_361 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_361)
                value_362 = _Cell(value_361)
                _stmt_stack[-1].append(value_362)
                value_363 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_360, value_362)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_364 = local_t2p_l1736_d5257b47c1_47
                value_365 = _Cell(value_364)
                _stmt_stack[-1].append(value_365)
                value_366 = _Cell("hydrate")
                _stmt_stack[-1].append(value_366)
                value_367 = _Cell(0.0)
                _stmt_stack[-1].append(value_367)
                value_368 = _Cell("")
                _stmt_stack[-1].append(value_368)
                value_369 = _Cell(False)
                _stmt_stack[-1].append(value_369)
                value_370 = _Cell(True)
                _stmt_stack[-1].append(value_370)
                value_371 = local_t2p_l1724_6f8d172757_5.get()
                _stmt_stack[-1].append(value_371)
                value_372 = _Cell(value_371)
                _stmt_stack[-1].append(value_372)
                value_373 = local_t2p_l1725_8f6917fb6b_6.get()
                _stmt_stack[-1].append(value_373)
                value_374 = _Cell(value_373)
                _stmt_stack[-1].append(value_374)
                value_375 = local_t2p_l1727_5c9ab8bba3_11
                value_376 = _Cell(value_375)
                _stmt_stack[-1].append(value_376)
                value_377 = local_t2p_l1728_bc9a76fea5_15
                value_378 = _Cell(value_377)
                _stmt_stack[-1].append(value_378)
                value_379 = local_t2p_l1729_d5fb8267a7_19
                value_380 = _Cell(value_379)
                _stmt_stack[-1].append(value_380)
                value_381 = local_t2p_l1730_05bb28ad5a_23
                value_382 = _Cell(value_381)
                _stmt_stack[-1].append(value_382)
                value_383 = local_t2p_l1731_c24e0893ea_27
                value_384 = _Cell(value_383)
                _stmt_stack[-1].append(value_384)
                value_385 = local_t2p_l1732_87c7f8248c_31
                value_386 = _Cell(value_385)
                _stmt_stack[-1].append(value_386)
                value_387 = local_t2p_l1734_7752b93034_39
                value_388 = _Cell(value_387)
                _stmt_stack[-1].append(value_388)
                value_389 = local_t2p_l1735_548abfbf50_43
                value_390 = _Cell(value_389)
                _stmt_stack[-1].append(value_390)
                def value_391(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9):
                    def invoke(argument10, argument11, argument12, argument13):
                        return fn____npm_cache_packages_087394cbb9aede56c3_e226254f61(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, _Cell(argument10), _Cell(argument11), _Cell(argument12), _Cell(argument13))
                    def clone():
                        value_392 = capture0.get()
                        value_393 = _storage._copy_e18b50ad06c684(value_392, True)
                        value_394 = _Cell(value_393)
                        value_395 = capture1.get()
                        value_396 = _storage._copy_e18b50ad06c684(value_395, True)
                        value_397 = _Cell(value_396)
                        value_398 = capture2.get()
                        value_399 = _Cell(value_398)
                        value_400 = capture3.get()
                        value_401 = _Cell(value_400)
                        value_402 = capture4.get()
                        value_403 = _Cell(value_402)
                        value_404 = capture5.get()
                        value_405 = _Cell(value_404)
                        value_406 = capture6.get()
                        value_407 = _Cell(value_406)
                        value_408 = capture7.get()
                        value_409 = _Cell(value_408)
                        value_410 = capture8.get()
                        value_411 = _Cell(value_410)
                        value_412 = capture9.get()
                        value_413 = _Cell(value_412)
                        return value_391(value_394, value_397, value_399, value_401, value_403, value_405, value_407, value_409, value_411, value_413)
                    return _Function(fn____npm_cache_packages_087394cbb9aede56c3_e226254f61, invoke, clone, state._function_code(fn____npm_cache_packages_087394cbb9aede56c3_e226254f61), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9,))
                value_414 = _roots.keep(value_391(value_372, value_374, value_376, value_378, value_380, value_382, value_384, value_386, value_388, value_390))
                value_415 = _Cell(value_414)
                _stmt_stack[-1].append(value_415)
                value_416 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_366, value_367, value_368, value_369, value_370, value_415)
                _stmt_stack[-1].append(value_416)
                value_417 = _Cell(value_416)
                _stmt_stack[-1].append(value_417)
                value_418 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_365, value_417)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_419 = local_t2p_l1726_00abcf0e1f_7.get()
                        local_t2p_l1749_56fde570e9_419 = value_419
                        _roots.scopes[-1].append(local_t2p_l1749_56fde570e9_419)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_421 = "persist"
                        value_422 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_421,))
                        local_t2p_l1750_e488db930d_422 = value_422
                        _roots.scopes[-1].append(local_t2p_l1750_e488db930d_422)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_424 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_424)
                                    local_t2p_l1751_5e65aafe8c_424 = value_424
                                    _roots.scopes[-1].append(local_t2p_l1751_5e65aafe8c_424)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_426 = local_t2p_l1751_5e65aafe8c_424
                                    value_427 = _Cell(value_426)
                                    _stmt_stack[-1].append(value_427)
                                    value_428 = _Cell("setOptions")
                                    _stmt_stack[-1].append(value_428)
                                    value_429 = _Cell("setOptions")
                                    _stmt_stack[-1].append(value_429)
                                    value_430 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_430)
                                    value_431 = _Cell("")
                                    _stmt_stack[-1].append(value_431)
                                    value_432 = _Cell(False)
                                    _stmt_stack[-1].append(value_432)
                                    value_433 = _Cell(True)
                                    _stmt_stack[-1].append(value_433)
                                    value_434 = local_t2p_l1727_5c9ab8bba3_11
                                    value_435 = _Cell(value_434)
                                    _stmt_stack[-1].append(value_435)
                                    value_436 = local_t2p_l1731_c24e0893ea_27
                                    value_437 = _Cell(value_436)
                                    _stmt_stack[-1].append(value_437)
                                    def value_438(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return fn____npm_cache_packages_087394cbb9aede56c3_d1a4ce569f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_439 = capture0.get()
                                            value_440 = _Cell(value_439)
                                            value_441 = capture1.get()
                                            value_442 = _Cell(value_441)
                                            return value_438(value_440, value_442)
                                        return _Function(fn____npm_cache_packages_087394cbb9aede56c3_d1a4ce569f, invoke, clone, state._function_code(fn____npm_cache_packages_087394cbb9aede56c3_d1a4ce569f), (state, capture0, capture1,))
                                    value_443 = _roots.keep(value_438(value_435, value_437))
                                    value_444 = _Cell(value_443)
                                    _stmt_stack[-1].append(value_444)
                                    value_445 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_429, value_430, value_431, value_432, value_433, value_444)
                                    _stmt_stack[-1].append(value_445)
                                    value_446 = _Cell(value_445)
                                    _stmt_stack[-1].append(value_446)
                                    value_447 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_427, value_428, value_446)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_448 = local_t2p_l1751_5e65aafe8c_424
                                    value_449 = _Cell(value_448)
                                    _stmt_stack[-1].append(value_449)
                                    value_450 = _Cell("clearStorage")
                                    _stmt_stack[-1].append(value_450)
                                    value_451 = _Cell("clearStorage")
                                    _stmt_stack[-1].append(value_451)
                                    value_452 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_452)
                                    value_453 = _Cell("")
                                    _stmt_stack[-1].append(value_453)
                                    value_454 = _Cell(False)
                                    _stmt_stack[-1].append(value_454)
                                    value_455 = _Cell(True)
                                    _stmt_stack[-1].append(value_455)
                                    value_456 = local_t2p_l1727_5c9ab8bba3_11
                                    value_457 = _Cell(value_456)
                                    _stmt_stack[-1].append(value_457)
                                    value_458 = local_t2p_l1731_c24e0893ea_27
                                    value_459 = _Cell(value_458)
                                    _stmt_stack[-1].append(value_459)
                                    def value_460(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_2dc245fc5c(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_461 = capture0.get()
                                            value_462 = _Cell(value_461)
                                            value_463 = capture1.get()
                                            value_464 = _Cell(value_463)
                                            return value_460(value_462, value_464)
                                        return _Function(unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_2dc245fc5c, invoke, clone, state._function_code(unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_2dc245fc5c), (state, capture0, capture1,))
                                    value_465 = _roots.keep(value_460(value_457, value_459))
                                    value_466 = _Cell(value_465)
                                    _stmt_stack[-1].append(value_466)
                                    value_467 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_451, value_452, value_453, value_454, value_455, value_466)
                                    _stmt_stack[-1].append(value_467)
                                    value_468 = _Cell(value_467)
                                    _stmt_stack[-1].append(value_468)
                                    value_469 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_449, value_450, value_468)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_470 = local_t2p_l1751_5e65aafe8c_424
                                    value_471 = _Cell(value_470)
                                    _stmt_stack[-1].append(value_471)
                                    value_472 = _Cell("getOptions")
                                    _stmt_stack[-1].append(value_472)
                                    value_473 = _Cell("getOptions")
                                    _stmt_stack[-1].append(value_473)
                                    value_474 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_474)
                                    value_475 = _Cell("")
                                    _stmt_stack[-1].append(value_475)
                                    value_476 = _Cell(False)
                                    _stmt_stack[-1].append(value_476)
                                    value_477 = _Cell(True)
                                    _stmt_stack[-1].append(value_477)
                                    value_478 = local_t2p_l1727_5c9ab8bba3_11
                                    value_479 = _Cell(value_478)
                                    _stmt_stack[-1].append(value_479)
                                    def value_480(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_f56d9e7d53(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_481 = capture0.get()
                                            value_482 = _Cell(value_481)
                                            return value_480(value_482)
                                        return _Function(unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_f56d9e7d53, invoke, clone, state._function_code(unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_f56d9e7d53), (state, capture0,))
                                    value_483 = _roots.keep(value_480(value_479))
                                    value_484 = _Cell(value_483)
                                    _stmt_stack[-1].append(value_484)
                                    value_485 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_473, value_474, value_475, value_476, value_477, value_484)
                                    _stmt_stack[-1].append(value_485)
                                    value_486 = _Cell(value_485)
                                    _stmt_stack[-1].append(value_486)
                                    value_487 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_471, value_472, value_486)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_488 = local_t2p_l1751_5e65aafe8c_424
                                    value_489 = _Cell(value_488)
                                    _stmt_stack[-1].append(value_489)
                                    value_490 = _Cell("rehydrate")
                                    _stmt_stack[-1].append(value_490)
                                    value_491 = _Cell("rehydrate")
                                    _stmt_stack[-1].append(value_491)
                                    value_492 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_492)
                                    value_493 = _Cell("")
                                    _stmt_stack[-1].append(value_493)
                                    value_494 = _Cell(False)
                                    _stmt_stack[-1].append(value_494)
                                    value_495 = _Cell(True)
                                    _stmt_stack[-1].append(value_495)
                                    value_496 = local_t2p_l1736_d5257b47c1_47
                                    value_497 = _Cell(value_496)
                                    _stmt_stack[-1].append(value_497)
                                    def value_498(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_b4226dd85d(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_499 = capture0.get()
                                            value_500 = _Cell(value_499)
                                            return value_498(value_500)
                                        return _Function(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_b4226dd85d, invoke, clone, state._function_code(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_b4226dd85d), (state, capture0,))
                                    value_501 = _roots.keep(value_498(value_497))
                                    value_502 = _Cell(value_501)
                                    _stmt_stack[-1].append(value_502)
                                    value_503 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_491, value_492, value_493, value_494, value_495, value_502)
                                    _stmt_stack[-1].append(value_503)
                                    value_504 = _Cell(value_503)
                                    _stmt_stack[-1].append(value_504)
                                    value_505 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_489, value_490, value_504)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_506 = local_t2p_l1751_5e65aafe8c_424
                                    value_507 = _Cell(value_506)
                                    _stmt_stack[-1].append(value_507)
                                    value_508 = _Cell("hasHydrated")
                                    _stmt_stack[-1].append(value_508)
                                    value_509 = _Cell("hasHydrated")
                                    _stmt_stack[-1].append(value_509)
                                    value_510 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_510)
                                    value_511 = _Cell("")
                                    _stmt_stack[-1].append(value_511)
                                    value_512 = _Cell(False)
                                    _stmt_stack[-1].append(value_512)
                                    value_513 = _Cell(True)
                                    _stmt_stack[-1].append(value_513)
                                    value_514 = local_t2p_l1728_bc9a76fea5_15
                                    value_515 = _Cell(value_514)
                                    _stmt_stack[-1].append(value_515)
                                    def value_516(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_2baf848749(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_517 = capture0.get()
                                            value_518 = _Cell(value_517)
                                            return value_516(value_518)
                                        return _Function(unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_2baf848749, invoke, clone, state._function_code(unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_2baf848749), (state, capture0,))
                                    value_519 = _roots.keep(value_516(value_515))
                                    value_520 = _Cell(value_519)
                                    _stmt_stack[-1].append(value_520)
                                    value_521 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_509, value_510, value_511, value_512, value_513, value_520)
                                    _stmt_stack[-1].append(value_521)
                                    value_522 = _Cell(value_521)
                                    _stmt_stack[-1].append(value_522)
                                    value_523 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_507, value_508, value_522)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_524 = local_t2p_l1751_5e65aafe8c_424
                                    value_525 = _Cell(value_524)
                                    _stmt_stack[-1].append(value_525)
                                    value_526 = _Cell("onHydrate")
                                    _stmt_stack[-1].append(value_526)
                                    value_527 = _Cell("onHydrate")
                                    _stmt_stack[-1].append(value_527)
                                    value_528 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_528)
                                    value_529 = _Cell("")
                                    _stmt_stack[-1].append(value_529)
                                    value_530 = _Cell(False)
                                    _stmt_stack[-1].append(value_530)
                                    value_531 = _Cell(True)
                                    _stmt_stack[-1].append(value_531)
                                    value_532 = local_t2p_l1729_d5fb8267a7_19
                                    value_533 = _Cell(value_532)
                                    _stmt_stack[-1].append(value_533)
                                    def value_534(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return fn____npm_cache_packages_087394cbb9aede56c3_a2ff056010(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_535 = capture0.get()
                                            value_536 = _Cell(value_535)
                                            return value_534(value_536)
                                        return _Function(fn____npm_cache_packages_087394cbb9aede56c3_a2ff056010, invoke, clone, state._function_code(fn____npm_cache_packages_087394cbb9aede56c3_a2ff056010), (state, capture0,))
                                    value_537 = _roots.keep(value_534(value_533))
                                    value_538 = _Cell(value_537)
                                    _stmt_stack[-1].append(value_538)
                                    value_539 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_527, value_528, value_529, value_530, value_531, value_538)
                                    _stmt_stack[-1].append(value_539)
                                    value_540 = _Cell(value_539)
                                    _stmt_stack[-1].append(value_540)
                                    value_541 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_525, value_526, value_540)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_542 = local_t2p_l1751_5e65aafe8c_424
                                    value_543 = _Cell(value_542)
                                    _stmt_stack[-1].append(value_543)
                                    value_544 = _Cell("onFinishHydration")
                                    _stmt_stack[-1].append(value_544)
                                    value_545 = _Cell("onFinishHydration")
                                    _stmt_stack[-1].append(value_545)
                                    value_546 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_546)
                                    value_547 = _Cell("")
                                    _stmt_stack[-1].append(value_547)
                                    value_548 = _Cell(False)
                                    _stmt_stack[-1].append(value_548)
                                    value_549 = _Cell(True)
                                    _stmt_stack[-1].append(value_549)
                                    value_550 = local_t2p_l1730_05bb28ad5a_23
                                    value_551 = _Cell(value_550)
                                    _stmt_stack[-1].append(value_551)
                                    def value_552(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_85f09b3d01(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_553 = capture0.get()
                                            value_554 = _Cell(value_553)
                                            return value_552(value_554)
                                        return _Function(unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_85f09b3d01, invoke, clone, state._function_code(unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_85f09b3d01), (state, capture0,))
                                    value_555 = _roots.keep(value_552(value_551))
                                    value_556 = _Cell(value_555)
                                    _stmt_stack[-1].append(value_556)
                                    value_557 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_545, value_546, value_547, value_548, value_549, value_556)
                                    _stmt_stack[-1].append(value_557)
                                    value_558 = _Cell(value_557)
                                    _stmt_stack[-1].append(value_558)
                                    value_559 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_543, value_544, value_558)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_560 = local_t2p_l1751_5e65aafe8c_424
                                value_561 = value_560
                            local_t2p_l1752_a379a55461_561 = value_561
                            _roots.scopes[-1].append(local_t2p_l1752_a379a55461_561)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_563 = local_t2p_l1749_56fde570e9_419
                            value_564 = _Cell(value_563)
                            _stmt_stack[-1].append(value_564)
                            value_565 = local_t2p_l1750_e488db930d_422
                            value_566 = _Cell(value_565)
                            _stmt_stack[-1].append(value_566)
                            value_567 = local_t2p_l1752_a379a55461_561
                            value_568 = _Cell(value_567)
                            _stmt_stack[-1].append(value_568)
                            value_569 = _Cell(True)
                            _stmt_stack[-1].append(value_569)
                            value_570 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_564, value_566, value_568, value_569)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_571 = local_t2p_l1752_a379a55461_561
                        value_572 = value_571
                    value_573 = _roots.keep(value_572)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_574 = local_t2p_l1727_5c9ab8bba3_11
                value_575 = _Cell(value_574)
                _stmt_stack[-1].append(value_575)
                value_576 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_575)
                _stmt_stack[-1].append(value_576)
                value_577 = _Cell(value_576)
                _stmt_stack[-1].append(value_577)
                value_578 = _Cell("skipHydration")
                _stmt_stack[-1].append(value_578)
                value_579 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_577, value_578)
                _stmt_stack[-1].append(value_579)
                value_580 = _Cell(value_579)
                _stmt_stack[-1].append(value_580)
                value_581 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_580)
                value_582 = not (value_581)
                value_583 = value_582
                value_584 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_583,))
                _stmt_stack[-1].append(value_584)
                value_585 = _Cell(value_584)
                _stmt_stack[-1].append(value_585)
                value_586 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_585)
                if value_586:
                    _stmt_stack.append([])
                    try:
                        value_587 = local_t2p_l1736_d5257b47c1_47
                        value_588 = _Cell(value_587)
                        _stmt_stack[-1].append(value_588)
                        value_589 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_588)
                        _stmt_stack[-1].append(value_589)
                        value_590 = _Cell(value_589)
                        _stmt_stack[-1].append(value_590)
                        value_591 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_591)
                        value_592 = _Cell(value_591)
                        _stmt_stack[-1].append(value_592)
                        with _roots.heap.scope_context:
                            try:
                                value_593 = _Vector([], 0)
                                local_t2p_l1753_86c471d44f_593 = _roots.bind(_Cell(value_593))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_595 = _roots.keep(local_t2p_l1753_86c471d44f_593)
                            value_596 = value_595
                        value_597 = _Cell(value_596)
                        _stmt_stack[-1].append(value_597)
                        value_598 = _Cell("hydrate")
                        _stmt_stack[-1].append(value_598)
                        value_599 = _Cell(True)
                        _stmt_stack[-1].append(value_599)
                        value_600 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_590, value_592, value_597, value_598, value_599)
                        _stmt_stack[-1].append(value_600)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_601 = local_t2p_l1735_548abfbf50_43
                        value_602 = _Cell(value_601)
                        _stmt_stack[-1].append(value_602)
                        value_603 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_602)
                        _stmt_stack[-1].append(value_603)
                        local_t2p_l1754_c6fa8987d4_603 = value_603
                        _roots.scopes[-1].append(local_t2p_l1754_c6fa8987d4_603)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_605 = local_t2p_l1754_c6fa8987d4_603
                    value_606 = _Cell(value_605)
                    _stmt_stack[-1].append(value_606)
                    value_607 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_606)
                    if value_607:
                        value_609 = local_t2p_l1754_c6fa8987d4_603
                        value_608 = value_609
                    else:
                        value_610 = local_t2p_l1734_7752b93034_39
                        value_611 = _Cell(value_610)
                        _stmt_stack[-1].append(value_611)
                        value_612 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_611)
                        _stmt_stack[-1].append(value_612)
                        value_608 = value_612
                    value_613 = _roots.keep(value_608)
                _roots.operands[0].append(value_613)
                return value_613
            except (_Return, _Thrown) as _stmt_error:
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
                value_614 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_614)
                return value_614
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_113421d860 = False
def fn____npm_cache_packages_087394cbb9aede56c3_113421d860(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_113421d860"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_113421d860, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_113421d860:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_113421d860 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("combine")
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
